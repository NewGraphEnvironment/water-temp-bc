# Task: Water temperature days missing from December 2022 to August 2024 at up to 104 gauges (#42)

From December 2022 to August 2024, `canonical/Parameter=5/` lacks water temperature days at 58 to 104 federal gauges each month that the Pacific Salmon Foundation's (PSF) copy of the same Environment Canada (ECCC) readings has. Find the missing readings, put them back, and check the other parameters for the same gap.

**Found while planning:** the readings are already in our bucket. ECCC's bulk dump for 2022-11-30 to 2024-10-25 (263 stations) sits in `data/eccc/WaterTemperature_BCstations_20221130_20241025zip 2/`, uploaded 2025-05-23, and no script ever read it. Until now that period came only from web pulls, and the January 2024 pull asked for 129 stations. Adding the dump fills 48,710 of the 48,736 days PSF has and we lack in the window (99.95 %). Measurements: `findings.md`.

## Decided at the gate

All decided by the planning session on 2027-01-02, as mechanism; nobody approved the plan in this pane. It waits for the coordinator's plan gate.

- **Fold the dump through the existing path, not a new one.** It becomes a fifth file in `HISTORIC_FILES`, normalized and merged by `historic-fold.R`. That script is proven on production, is a dry run by default, and re-folding the other four files is a dedup no-op. A parameter-restricted mode would be new code around the meta write, for a run that takes about 7 minutes.
- **Same rules as the first fold.** `harvested_at` is the file's own max `Date` (2024-10-25 13:10 UTC), which puts it between the 2024-01 and 2025-05 files. Rows whose key and value match an older file are excluded, so those rows keep their `Grade` and `Approval`. The 2025-05 file's own exclusion list stays as it is: adding the new file to it would change nothing in the live store but make a bootstrap rebuild pick different rows at 47,884 keys.
- **One known value change.** The newest-wins rule replaces 327 readings at 08EE020 (2022-11-30 onward) with ECCC's later values, 3.1 to 3.4 °C lower. No other shared key differs. The later values look right (0.1 to 0.3 °C in December, as in 2019 and 2020), and the older ones have read about 3 °C high since November 2021. So the archive will show a false drop at 2022-11-30 at this gauge. The year before it is ECCC's record as sent: it is not altered here, and the research note warns readers.
- **The smaller dump (2022-12-16 to 2023-08-04) is used only for a station the later dump does not hold.** That is one station, 08HD032 (5,503 readings, all plausible, following on from what `canonical/` holds to 2022-12-13 and filling a stretch that is otherwise empty). At the other 14 stations its extra rows are readings ECCC had dropped by October 2024, mostly the 99999 sentinel, so they stay out.
- **Out-of-range values and sentinels are kept,** as everywhere else in `canonical/`. Readers filter them.
- **The PSF copy is a yardstick only.** No PSF value enters the store or this repo. Counts, and the gauge and date of a day still missing, are written down. The comparison is done (`findings.md`), so the build does not need the PSF copy.
- **Level and discharge (46, 47) have a related hole that cannot be filled from what we hold,** so it is measured, written down and filed as its own issue. Writing to ECCC is the owner's to do.
- **The pull request says "Relates to #42".** The days are back only once the store is published, which happens after the merge. This holds over the resume block's general line asking for a closing keyword; the first fold's pull request did the same.

## Phase 1: Build the raw file from the ECCC dumps

- [ ] Tests first, in `scripts/historic-test.R`: small CSV fixtures in the ECCC layout (six header lines, CRLF line endings, `-08:00` and `-07:00` offsets, an empty `Symbol`, one file with no readings, a last line with no newline). Assert UTC wall clock, an empty `Symbol` stored as NULL, the row count against each file's own `NumPoints`, a stop on a mismatch, a stop on a parameter other than 5, and that a station in the later dump takes nothing from the earlier one
- [ ] Add `eccc_dump_to_parquet()` to `scripts/historic-functions.R`: reads the CSVs, writes one parquet with the 2022 dump's columns and a naked UTC `Date`, so `historic_normalize()` takes it unchanged. Start from `eccc_csv_extract()` in `scripts/functions.R`, which already skips the header and converts the offset; write a second reader only if its speed or its package needs rule it out, and say which
- [ ] Add `scripts/extract-eccc-2024.R`: syncs the two S3 folders to the gitignored `work/` directory, builds `realtime_raw_eccc_20241025.parquet` in the fold's raw directory, and prints rows, stations and span. Quote the paths given to `aws`: the later folder's name has a space, and the fold's `aws()` helper passes arguments unquoted. It uploads only with its own variable, `ECCC_DUMP_PUBLISH=1`, never the fold's. An identical object already there passes, so a retry works; a different one stops the run
- [ ] Run it. Expect 4,023,637 rows (4,018,134 + 5,503), 263 stations with readings (262 + 08HD032), max `Date` 2024-10-25 13:10 UTC

## Phase 2: Fold it, dry run

- [ ] Tests first: a fifth fixture in `historic-test.R` for precedence. A dump row that equals an older row leaves the older row's metadata; a dump revision beats the 2022 dump; a 2025 row beats the dump; a snapshot beats everything
- [ ] `HISTORIC_FILES`: insert the new file between `20240119` and `20250521`. `EXCLUDE` in `historic-fold.R`: the two older files. Leave the 2025-05 file's entry alone. Update the "four files" comments in `historic-functions.R`, `historic-fold.R`, `historic-fold-check.R`, `historic-test.R` and `query.R`
- [ ] `historic-fold.R`: for each parameter, count rows with `harvested_at >= FIRST_SNAPSHOT` in the canonical partition before the merge and in the result after it, and stop before any upload unless they are equal. The dump predates every snapshot, so a re-fold can neither add nor replace one. `compact_verify()` cannot see such a loss here, because about 1.37 million added rows would hide it. Test it by dropping one snapshot row
- [ ] `historic-fold.R` meta: a re-fold keeps the first fold's `rows_before`, `at_last_merged`, `files` and `folded_at`, and adds a `refolds` entry with the added file, the time, `last_merged`, and the snapshot row counts above
- [ ] `historic-fold-check.R`: a local store is compared with `==` against the counts before the first fold, which fails on a correct store now that monthly runs have added rows. Compare with `==` against the newest `refolds` entry while its `last_merged` is the live one, and with `>=` after that. Update its "records the historic fold" check to match, and prove one lost snapshot row fails it
- [ ] Save the live p5 partition and meta as the "before" copy, then run `Rscript scripts/historic-fold.R` (dry run). Check free disk first: it needs about 10 GB
- [ ] Before against after, p5, key by key. Every old key is present with the same `Value`, `Grade`, `Approval`, `Symbol`, `Qualifier` and `harvested_at`, except the 327 at 08EE020. Exactly 1,365,721 keys are added (18,139,267 to 19,504,988 rows) while the live meta is still the 2027-01-01 one; after a later monthly run, measure the expected number again first
- [ ] The other five parameters: rows after equal rows before
- [ ] `historic-fold-check.R` on the dry-run store passes
- [ ] Station-days per month, before and after, by the day rule in `findings.md`. Expect 50,175 more at 132 stations from December 2022 to August 2024, plus 229 at 08HD032
- [ ] Give each of the 26 days still missing (listed in `findings.md`) its reason: not in the dump, or there but out of range or too few hours
- [ ] `compact-test.R` and `snapshot-test.R` still pass

## Phase 3: The other parameters

- [ ] Count stations and station-days per month for 46, 47 and 6, 2022-06 to 2024-12, and name the gauges present from late 2023 and absent before
- [ ] Parameters 1 (air temperature) and 18 (precipitation): one line each on the same months. Parameter 1 is no longer frozen: snapshots have added 17,671 rows, which the docs do not say
- [ ] Parameter 6 (daily discharge) drops to one station from 2022-12-17 to mid-October 2023. Compare with HYDAT's published daily flows for the same station-days and record the share HYDAT holds
- [ ] File an issue for the level and discharge hole: the counts, the cause, that the bucket holds no ECCC dump of those parameters, and a draft request to ECCC for the owner to send. Send nothing
- [ ] Optional, a side finding: add to #5's body that PSF also holds about 31,000 station-days from 2002 to 2010 at up to 17 gauges that `canonical/` lacks, and that the unread 1994 to 2016 database is the first place to look

## Phase 4: Write it down

- [ ] `research/historic-archive.md`: the fifth file, why the gap existed, what was left out and why, the days still missing, the false step at 08EE020 and its suspect year before, 08HD032's `harvested_at` (later than its real pull of 2023-08-04), parameter 1 growing again, and the level and discharge hole
- [ ] `README.Rmd`: "four files", the bulk dump's water temperature running to October 2024 rather than 2022, and parameter 1 called frozen. Re-render `README.md`. `query.R` and `CLAUDE.md` (layout list, "Known state") to match. Leave the row counts for after the publish
- [ ] Dry-run logs and the before-and-after monthly table in `data-raw/logs/historic_fold/`, with rows in its README
- [ ] #42's body: the cause, the numbers, and what remains

## Owed at the end (reported, done after merge)

- [ ] Publish from `main`, clear of the 1st of the month: upload the new raw file, then run the fold in publish mode. If the fold dies part-way it leaves the lock: delete the lock and run it again. Rollback is the bucket's object versions of the p5 partition and the meta
- [ ] Run the fold check against the live store, and confirm the monthly run passes with a merge-only dispatch
- [ ] Update the row and station counts in `README.Rmd` and `query.R` from the new store, re-render `README.md` and the published page with fresh queries, and commit them
- [ ] Tell the owner that the days are back, so the temperature model work that reads this archive need not fill them from PSF
- [ ] Mark #42 done by hand once the live store passes its check

## Validation

- [ ] Tests pass
- [ ] `/code-check` clean (each commit, or once over the branch with `/code-check branch`)
- [ ] PWF checkboxes match landed work
- [ ] `/planning-archive` on completion

How each change is proved:

- **The reader:** every file's row count equals the `NumPoints` ECCC wrote in it, and values match `canonical/` at zero offset and at no other.
- **The fold:** the before-and-after comparison of p5 key by key, metadata included, independent of the fold's own counts; the other parameters unchanged.
- **The gap:** monthly station-days recounted from the dry-run store, and again from the live store after publishing.
- **Each new guard:** put the defect back once and watch its test fail.
