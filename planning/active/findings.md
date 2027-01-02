# Findings — Backlog sweep 2027-01-02 (#44)

## Issue context

**If we do it:** this repo's `planning/backlog.md` places every open issue in a move again, so the next move can be started. **If we never do:** the issues filed since the last sweep stay in no move, and nothing starts them.

A backlog sweep, run as planned work (`/backlog-sweep`, "At scale the sweep is planned work"). Its plan session runs the sweep's steps 0 to 4 and parks the report as its plan. The plan carries the set of open issues it read, frozen, and its draft of the file, and the build reads the claims, the pull requests and main again at the go and before each review round. The report goes to the owner, whose yes is the go. The build then writes `planning/backlog.md`, files the umbrella issues, comments each agreed closure's reason, and opens one pull request that closes this issue and the agreed closures when it merges. A no closes this issue, with the owner's words as its comment, and the next sweep reads them.

Start it with `/planning-init <this issue> park review`.


## Measured for the report (2027-01-02)

Read anonymously from the public bucket, with duckdb.

### #39: the flows at 08EE013 were revised by ECCC

Monthly means of daily flow (Parameter 6, m³/s) at 08EE013, as each snapshot in `realtime/` holds them:

| month | 2026-05-14, 06-01, 07-01, 09-13, 10-01 | 2026-11-01 | 2026-12-02, 2027-01-01 | `canonical/` |
|---|---|---|---|---|
| 2025-11 | 1.751 | 0.864 | 0.893 | 0.893 |
| 2025-12 | 6.564 | 0.685 | 0.698 | 0.698 |
| 2026-01 | 7.746 | 0.647 | 0.647 | 0.647 |
| 2026-02 | 14.998 | 0.684 | 0.635 | 0.635 |
| 2026-03 | 10.751 | 0.968 | 1.318 | 1.318 |

Every month has all its days in every snapshot. The change arrives inside one raw pull, so it is ECCC's revision, and the merge only kept the newest value. `Approval` stays provisional throughout; `Grade` goes from empty to 10 in the December snapshot. How many other stations changed in the same pull was not counted: the one attempt, over the network, ran past its time limit, and batch 2 carries it.

### #5: what the database holds

`data/eccc/WaterTemperature_1994to2016.mdb`, 198 MB, opened with mdb-tools. The report beside it in the bucket (INRS for ECCC, 2017) describes the screening.

| table | rows | what |
|---|---|---|
| daily water temperature | 1,039,886 | station name, date, max, min, mean, number of readings |
| screened sub-daily readings | 196,345 | five stations, in New Brunswick, Nova Scotia and Newfoundland and Labrador; none in BC |
| station locations | 744 | joins the daily table by station name; no BC name has two ids |
| station ratings | 759 in the report | one comment a station, in French, on the quality of its record |
| spot measurements | 333,380 in the report, not counted here | 149,398 in BC by the report, 1900 to 2016 |

BC daily rows: 186,010 at 125 stations, 1996-04-04 to 2016-11-03, no duplicate station and day, 183,396 with 20 or more readings, 5 outside -1 to 35 °C. Two rows, neither in BC, have shifted columns, so parse dates tolerantly.

Against `canonical/Parameter=5/`, readings from -1 to 35 °C, days at UTC-8:

| year | database days | stations | days `canonical/` lacks | stations lacking | full days in both | median difference, °C |
|---|---|---|---|---|---|---|
| 1996, 2001 | 239 | 1, 2 | 239 | 1, 2 | 0 | |
| 2002 | 2,515 | 18 | 2,459 | 17 | 56 | 0.213 |
| 2003 | 4,494 | 22 | 4,251 | 21 | 243 | 0.137 |
| 2004 | 5,563 | 23 | 5,296 | 22 | 265 | 0.093 |
| 2005 | 6,462 | 25 | 6,097 | 24 | 365 | 0.109 |
| 2006 | 8,662 | 37 | 8,304 | 36 | 358 | 0.123 |
| 2007 | 9,461 | 42 | 9,118 | 41 | 341 | 0.109 |
| 2008 | 10,672 | 41 | 10,672 | 41 | 0 | |
| 2009 | 11,695 | 43 | 11,695 | 43 | 0 | |
| 2010 | 11,791 | 47 | 11,791 | 47 | 0 | |
| 2011 | 12,047 | 46 | 2,650 | 14 | 9,122 | 0.075 |
| 2012 | 14,190 | 54 | 2,997 | 18 | 10,864 | 0.076 |
| 2013 | 16,450 | 63 | 3,749 | 18 | 12,363 | 0.080 |
| 2014 | 18,249 | 73 | 3,667 | 16 | 14,217 | 0.089 |
| 2015 | 26,146 | 99 | 4,916 | 21 | 20,861 | 0.100 |
| 2016 | 27,374 | 109 | 5,623 | 26 | 21,417 | 0.108 |

**What the screening left out.** By the report, readings below 0 °C, days whose readings changed too much or too little, and days with under 90 % of their readings. So winter days are fewer and lean warm (the lowest daily mean for BC is 0.01 °C).

**The ratings.** One comment a station, some split by year or season. Of the 125 BC stations, 66 are rated plainly `ok` (80,264 of the 186,010 rows; 28,562 of the 71,315 from 2002 to 2010). Nine are doubtful throughout (5,206 rows) and one is `no good` (391). The rest are mostly "ok, but check" a season or a year. Among the gauges #5 names, 07EA004, 07EA005, 07EB002 and 07EE007 are `ok`; 07EC002 and 07EC004 are to be checked in winter and spring; 07EE010 is to be checked, with much variation between years; 08MH141 is `ok` after 2011 and to be checked before, which is where its missing days are. The report says cleaned sub-daily files were made for the stations (suffix `_RawSeuil`), which a request to ECCC could name.

In all 93,524 days at 77 stations, 69,683 of them from 2002 to 2010. About half the days held by both agree within 0.1 °C. The day boundary the database uses is not stated in the report, and a different boundary is one likely reason for the rest.

Days `canonical/` lacks from 2002 to 2010 at the gauges #5 names: 07EA004 1,916; 07EA005 1,975; 07EB002 2,214; 07EC002 2,182; 07EC004 2,325; 07EE007 1,905; 07EE010 2,512; 08MH141 260.

### Research check

`historic-archive.md` flagged by age (verified 2026-09-30); `eccc-realtime-access.md` flagged as undated.

Reachability samples since the last one in `eccc-realtime-access.md`, from the run logs, for the research issue: scheduled runs of 2026-11-01 17:21, 2026-12-02 09:40 and 2027-01-01 12:02 UTC, and the dispatch of 2026-09-30 17:47, each HTTP 200 from both hosts, slowest connect 0.12 s. The scheduled run of 2026-10-01 17:38 succeeded; its log gave no probe lines when read.

### Other repositories

Searched across the organisation for this archive's name, its query helper and the sync script's name, in code and in open issues and pull requests. The readers take the two `canonical/` partitions, 5 and 6, by path. Nothing open changes this bucket's address or layout.

## Umbrella to file

Title: `Backlog move 1: A safe sync script, the README's sticker, and a note on revised flows`

Opening lines:

> **If we do it:** the sync script can no longer delete the archive, and a reader learns that a provisional flow can change long after it was first stored. **If we never do:** one run of that script from a fresh clone deletes the store, and a result built on flows that ECCC later cut tenfold has nothing to warn its reader.
>
> Move 1 of `planning/backlog.md`. Run `/planning-init <this issue>`: one phase per batch, one pull request.
>
> When the plan finds that a batch, or one of its members, is more than one pull request's work, it carries the first piece and files each other piece as its own issue naming move 1, and places it nowhere in the backlog file: the next sweep does.

Below them, as printed from the draft:

> **Waits on:** no other move.
>
> ## Batch 1: The script that can wipe the bucket
>
> **Why here:** one run from a fresh clone deletes the whole store, so it goes first
>
> **Touches:** `scripts/sync-data.R`, `scripts/extract_stations.R`, `scripts/extract-eccc.R`, `scripts/sqlite_to_parquet.R`,
> `scripts/update-temp-realtime.R`, `scripts/historic-fold.R`, `data/readme.md`, `CLAUDE.md`
>
> `scripts/sync-data.R` still mirrors the local `data/` to the bucket with `--delete`. A fresh clone's `data/` holds two tracked files. The rest is
> only in the bucket: `canonical/` and its meta file, `realtime/`, `historic/`, `stations_realtime.parquet`, and all of `eccc/` but the station
> list. One run from a clone would delete them. Retire the script, or keep it without `--delete` and on named paths only; the plan picks.
>
> Little is left for it to send. `scripts/extract_stations.R`, which makes `stations_realtime.parquet`, needs a local database that no clone has, and stops at
> its line 19 even with it (it reads `t`, which nothing defines). The batch says so in a comment there and in `CLAUDE.md`; a repair is an issue of its own. The mirror is also described in the comments of `scripts/extract-eccc.R`,
> `scripts/sqlite_to_parquet.R`, `scripts/update-temp-realtime.R` and `scripts/historic-fold.R`, in `data/readme.md`, and in `CLAUDE.md`'s lines on
> the bucket, on `sync-data.R` and on `data/`. They change with it. Nothing in the bucket is changed by this batch. #42's branch edits `CLAUDE.md` and
> `scripts/historic-fold.R` too and is further on, so it goes first where both are ready. Members: #32.
>
> **Done when:** `sync-data.R` is gone, or runs without `--delete` on named paths only. The deletes left in the bucket are the monthly
> snapshot's own folder, one parameter of `canonical/` at a time (`scripts/compact.R`, `scripts/historic-fold.R`) and the fold's lock file. Nothing
> outside `planning/archive/` still calls `data/` a mirror of the bucket.
>
> | issue | title |
> |---|---|
> | #32 | sync-data.R --delete would wipe S3 prefixes that exist only on S3 |
>
> ## Batch 2: The README's sticker and its note on revised flows
>
> **Why here:** both edit `README.Rmd`, so the README and the published page are rendered once
>
> **Touches:** `README.Rmd`, `README.md`, `index.html`, a new `research/eccc-revisions.md`, `research/README.md`, `CLAUDE.md`, a new
> `data-raw/logs/eccc_revisions/revisions_count.R`
>
> The README gains the hex sticker in its header; `man/figures/logo.png` is committed and nothing in `README.Rmd` shows it.
>
> The cause of the changed flows at 08EE013 is settled: ECCC revised them. Read on 2027-01-02, the five snapshots from 2026-05-14 to
> 2026-10-01 give the same monthly means (6.564, 7.746 and 14.998 m³/s for December 2025 to February 2026), and the snapshot of 2026-11-01
> is the first with the lower ones (0.685, 0.647, 0.684). The snapshot of 2026-12-02 moves most months slightly again, and March 2026
> from 0.97 to 1.32. November 2025 and March 2026 first changed in that same November snapshot, which the issue did not check. `canonical/` holds the newest value, as it
> is built to. What is left is to say so where a reader meets it: the README says that corrections replace provisional readings and that
> `realtime/` keeps the earlier ones, and not that a flow can change more than tenfold, months after it was first archived. Count, for daily flow
> (Parameter 6), how many stations and days the snapshots of 2026-10-01 and 2026-11-01 both hold with different values, and how many changed by more
> than half, so that the note gives a size. Copy the two snapshots locally first: read over the network, the count did not finish in 110 seconds. Members: #16, #39.
>
> `README.md` and the published page are rendered from `README.Rmd`. The page reads a local file that no clone has, so render it with
> `update_query = TRUE`. #42's branch edits `README.Rmd` too, and renders both again after it
> publishes: whichever lands second renders from `main`.
>
> **Done when:** the sticker shows in `README.md` and on the published page, and the README and a research note say that a stored provisional
> value can be replaced, by how much it has been, and where the earlier one is kept. The note gives the cause at 08EE013 and those counts.
>
> | issue | title |
> |---|---|
> | #16 | Add hex sticker to README |
> | #39 | Provisional daily flows changed after archiving (08EE013, Dec 2025 to Feb 2026) |

## Member bodies to edit

**#5**, above its first line, the rest kept:

> **If we do it:** the archive can serve daily water temperature on 93,524 more gauge-days, most of them from 2002 to 2010. **If we never do:** those years stay nearly empty at up to 47 gauges a year, though the values sit in our bucket.
>
> Move 2 of `planning/backlog.md`, batch 3, which holds what was measured and the question for the plan gate. Run `/planning-init 5`: one phase, one pull request.
>
> When the plan finds that this is more than one pull request's work, it carries the first piece and files each other piece as its own issue naming move 2, and places it nowhere in the backlog file: the next sweep does.
>
> ## What the database holds (read 2027-01-02)
>
> Daily minimum, mean and maximum only: 186,010 BC days at 125 gauges, 1996 to 2016. Readings below 0 °C and days that failed its screening were left out. It holds a comment on each gauge's quality, and 66 of the 125 are plainly ok. It has no sub-daily reading for BC, so it cannot be merged into `canonical/Parameter=5/`. `canonical/` has no reading on 93,524 of those days, at 77 gauges; 69,683 fall in 2002 to 2010, and every gauge listed below is among them. From 2011 to 2016 both hold most days, and their daily means differ by a median of about 0.1 °C.

**#39**, its last two paragraphs ("The cause was not traced ..." and "To settle: ...") replaced:

> The cause is a revision by ECCC (read 2027-01-02). The five snapshots from 2026-05-14 to 2026-10-01 hold the first values, and the snapshot of 2026-11-01 is the first with the lower ones. The merge kept the newest value, as it is built to. November 2025 (1.75 to 0.86) and March 2026 (10.75 to 0.97, then 1.32) changed in the same snapshot. The first read is kept in wet's tracked bundle `inst/vignette-data/station_daily.rds` (retrieval date in its provenance). Other stations were not compared.
>
> What is left: say in the README and a research note that a stored provisional value can be replaced, by how much, and that the earlier one stays in `realtime/`. Count how many stations and days of daily flow changed in that snapshot, and how many by more than half, for the note.

**#45**, above its first line, the rest kept:

> **Waits on:** #42.
>
> Move 3 of `planning/backlog.md`, batch 4, which says what the plan has to settle. #42's branch holds the check this reuses. Run `/planning-init 45` once that branch has merged: one phase, one pull request.
>
> When the plan finds that this is more than one pull request's work, it carries the first piece and files each other piece as its own issue naming move 3, and places it nowhere in the backlog file: the next sweep does.

**#42**, one line added at its end, the rest kept:

> Order: #45 waits on this, for `check_partition_whole()`. When this issue's pull request opens, move 3's state in `planning/backlog.md` becomes `**waiting** on PR #N`, so that the merge opens it. Moves 1 and 2 of `planning/backlog.md` edit some of the same files (`CLAUDE.md`, the README, `scripts/historic-fold.R`, `scripts/query.R`, `research/historic-archive.md`) and do not wait: whichever merges second brings `main` in.

## Research issue to file

Title: `Re-verify research/eccc-realtime-access.md`

> **If we do it:** the note on reaching ECCC from the monthly run says what is true today, with a date. **If we never do:** the next failed pull is read against samples that stop in September 2026.
>
> The research check flags `research/eccc-realtime-access.md` as undated (362 words, no section for an issue). Its provenance line says when it was measured, and not when it was last verified.
>
> - Give it a `**Verified:**` date, after reading each statement against the workflow, `scripts/snapshot-functions.R` and the installed tidyhydat.
> - Add the samples since 2026-09-13: the dispatch of 2026-09-30 and the scheduled runs of 2026-11-01, 2026-12-02 and 2027-01-01 reached both hosts. The run of 2026-10-01 succeeded, and its probe lines are still to be read.
> - "Tied to that slot" is weaker now: the run of 2027-01-01 started at 12:02 UTC, the slot both failures were in, and both hosts answered.
> - Update its row in `research/README.md`.

## Frozen set

#5
#16
#32
#39
#42
#43
#44
#45

frozen: 2027-01-02T14:57:58Z d49fe9578be154b26be8b075c0b15c6f4817cc3e
since: 2027-01-02T15:05:16Z d49fe9578be154b26be8b075c0b15c6f4817cc3e
state: MOVE-STATE: move 1 (#90001) new, no umbrella yet
state: MOVE-STATE: move 2 (#5) unclaimed
state: MOVE-STATE: move 3 (#45) unclaimed
state: GO-TAKEN: #42 claimed on 42-water-temperature-days-missing-from-dece
