# Plan review — #44

Blockers raised: 0
Owner forks: 0

Two reviews by fresh readers, 2027-01-02, of the plan against the issues, the code and #42's branch. The second was run because the batches changed: #45 was filed while the first was under way, and became batch 4. Each finding was checked against its source before it was folded.

## First review: 16 findings, all folded

1. **#45 was not placed.** Confirmed: filed after the freeze. Frozen again, and placed as move 3, waiting on #42.
2. **Batch 1's "Done when" could not be met.** Confirmed: three scripts keep a deliberate delete. Reworded to name them, and the umbrella's opening line with it.
3. **Batch 1 missed `scripts/update-temp-realtime.R`** and two lines of `CLAUDE.md`. Folded.
4. **`scripts/extract_stations.R` does not run as written.** Confirmed by running its failing expression. Folded.
5. **The database rates its stations, and the plan did not say so.** Confirmed from the table: 66 of 125 BC stations are plainly ok. Folded into batch 3, its gate and #5's body.
6. **Batch 3's "Done when" did not hold for each option of its gate.** Folded, with when the table is uploaded.
7. **Batch 2 misstated the README, and its render needs a flag.** Confirmed. Folded.
8. **#42's branch does not verify all of `research/historic-archive.md`.** Confirmed with the research check. Batch 3 verifies it.
9. **March 2026 moved twice.** Confirmed in the table. Folded.
10. **No row has month 20.** Confirmed: two rows with shifted columns. Folded.
11. **The order with #42 stood in no issue body.** Folded into the batches and a body edit.
12. **The single for #42 did not name its branch.** Folded.
13. **#5's drafted body lacked its start line and the split sentence.** Folded.
14. **Batch 2's "Done when" left out the cause and the count.** Folded.
15. **Batch 1 may retire the only general upload script.** Batch 3 now brings its own.
16. **More than three prefixes exist only in the bucket.** Folded.

## Second review: 12 findings, all folded

1. **Batch 4 left open what #45 answers.** Confirmed in the issue's body: the run must also record what it finished, or keep what it merged from. Folded with two constraints from the code. The model goes from sonnet to opus.
2. **A wait on the issue opens late,** since #42 is closed by hand after its merge. The build looks for the pull request again before each push.
3. **Batch 4's files were incomplete.** Folded: the test that runs the real script is on #42's branch.
4. **"Its one guard" was wrong.** Reworded.
5. **#45's drafted body lacked its waits line.** Folded, and checked with the backlog parser.
6. **Batch 3 did not name the order with #42.** Folded.
7. **The database's day may not be settled.** "Done when" allows for that.
8. **The screening drops readings below 0 °C.** Confirmed in the report. Folded.
9. **The ratings are comments, some split by year or season.** Confirmed. Folded.
10. **Batch 2's count named no parameter or threshold.** Folded.
11. **`t` is never defined, and the batch did not say what it changes there.** Confirmed. Folded.
12. **Archived plans also call `data/` a mirror.** Folded as an exception.

Both readers found sound: no closures, #42 and #43 as singles, #5 as its own umbrella, every recomputed count, and the public text. Batch 3's gate is the owner's, asked when that move is planned; the sweep itself leaves nothing open.

## Files the plan names

```
scripts/sync-data.R
scripts/extract_stations.R
scripts/extract-eccc.R
scripts/sqlite_to_parquet.R
scripts/update-temp-realtime.R
scripts/historic-fold.R
scripts/historic-functions.R
scripts/compact.R
scripts/compact-functions.R
scripts/compact-test.R
scripts/query-helpers.R
scripts/query.R
data/readme.md
README.Rmd
README.md
index.html
research/README.md
research/historic-archive.md
research/eccc-realtime-access.md
CLAUDE.md
```
