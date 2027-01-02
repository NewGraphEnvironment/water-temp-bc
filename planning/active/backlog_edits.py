#!/usr/bin/env python3
"""The backlog pass of 2027-01-02 (#44) as an edit: python3 backlog_edits.py <path to backlog.md>

This is the repo's first pass, so there is no file to edit: it writes the whole file into an empty
one. A file that already holds anything, this script's own output included, is refused: nothing is
written and the exit is 1. The stand-in umbrella number (#90001) is replaced once the umbrella is filed.
"""
import sys

TEXT = """# Water-temp-bc backlog: move order

**Verified:** 2027-01-02 against 8 open issues · **Produced by:** a read of every open issue body (`gh issue list --state open`) and its
comments · each premise read against `origin/main` at d49fe95 · #39's station read in all eight monthly snapshots and in `canonical/` · #5's
database opened and compared with `canonical/Parameter=5/` · #42's branch read: it edits the historic fold, `scripts/compact.R`, `CLAUDE.md`, the README and
`research/historic-archive.md`, and holds the check #45 asks for · the research check (two files flagged: `historic-archive.md` by age, which batch 3 verifies again, and
`eccc-realtime-access.md` as undated, filed as an issue by this pass) · open issues and pull requests across the organisation on this archive: none changes its address
or its layout · #44

How to use this file: `/backlog-sweep` writes it. Take the first move in **Moves** that is not
ticked and not **waiting**; `/planning-init <umbrella>` plans it, one phase per batch, one PR.
A move that waits only on other moves is `open`, with them in `waits on`; `**waiting**` is for
a blocker outside this file (the owner, another repo, a PR, a count).
When the plan finds that a batch, or one of its members, is more than one PR's work, it carries the first piece and files each other piece as its own issue, naming the move it was split from, and places it nowhere in this file. The split may be recorded by number only in a `**Verified:**` paragraph, a pass's own prose, the move's state cell, its batch's carry line or an `## Order` table's `gate` cell, which the sweep reads as provenance: the next `/backlog-sweep` reads the issue as unplaced, and folds it into a move other than the one it was split from. A plan that drops an existing member takes its number out of its batch's members table or `Members` sentence and its `## Order` row, notes the drop on the batch's carry line and takes its row out of the umbrella's members table, then checks that the sweep would read it as unplaced; a whole batch, or its last member, takes the exact first line `- [ ] Not yet in a move` instead, its members kept.
A move added by hand, outside a pass, takes a Moves row and a `### <n>. ` batch section for each of its batches, whose first line is its carry line (`- [ ] Carried by move <m>, #<umbrella>`), then a `**Touches:**` line: a `### Batch <n>:` heading is read by none of the tools.
A rule here that has every move add to one document (`.md`, `.qmd`, `.Rmd`) gives each open move its own `## Move <m>` section in that file first, on the default branch, with a last section that is no move's (`## Everything else`): moves that each create the file, or add at its end, conflict on every merge. A script or a table takes no sections, and stays a clash.
`/gh-pr-merge` step 9c ticks the move on merge, and opens a move `**waiting** on PR #N` (this
repo's PR, and no other condition) when that PR merges; `/compact-prep` names the next, skipping a
move whose `waits on` names a move not yet ticked. A plan that defers one of its batches sets that
section's first line to `- [ ] Not yet in a move`: the tick leaves it open and says so, and `next`
names it once the move is done, for the next pass to place. A `NONE` for
the next move that names batch sections means those batches have no move yet, and a
plain `NONE` is not the end either while an open issue is named nowhere here (`/compact-prep`
counts them): run `/backlog-sweep` again, the backlog is not finished.

## Moves

| move | umbrella | batches | state | lane | waits on | model |
|---|---|---|---|---|---|---|
| - [ ] 1 | #90001 | 1, 2: the script that can wipe the bucket, the README's sticker and its note on revised flows (3 issues) | open: start here | A | — | sonnet |
| - [ ] 2 | #5 | 3: the daily water temperatures in ECCC's 1994 to 2016 database (1 issue) | open | A | — | opus |
| - [ ] 3 | #45 | 4: the monthly merge refuses a half-replaced parameter (1 issue) | **waiting** on #42 | B | — | opus |

No tracks.

## Order

| # | tracking | batch | issues | gate | headless | why here |
|---|---|---|---:|---|---|---|
| 1 | #90001 | the script that can wipe the bucket: #32 | 1 | — | likely | one run from a fresh clone deletes the whole store, so it goes first |
| 2 | #90001 | the README's sticker and its note on revised flows: #16, #39 | 2 | — | likely | both edit `README.Rmd`, so the README and the published page are rendered once |
| 3 | #5 | the daily water temperatures in ECCC's 1994 to 2016 database: #5 | 1 | the owner's: where daily values are stored, or whether they are | — | the largest stretch of water temperature in the bucket that the archive does not serve |
| 4 | #45 | the monthly merge refuses a half-replaced parameter: #45 | 1 | — | likely | it reuses the check #42's branch adds, so it follows that branch |

### 1. The script that can wipe the bucket

- [ ] Carried by move 1, #90001

**Touches:** `scripts/sync-data.R`, `scripts/extract_stations.R`, `scripts/extract-eccc.R`, `scripts/sqlite_to_parquet.R`,
`scripts/update-temp-realtime.R`, `scripts/historic-fold.R`, `data/readme.md`, `CLAUDE.md`

`scripts/sync-data.R` still mirrors the local `data/` to the bucket with `--delete`. A fresh clone's `data/` holds two tracked files. The rest is
only in the bucket: `canonical/` and its meta file, `realtime/`, `historic/`, `stations_realtime.parquet`, and all of `eccc/` but the station
list. One run from a clone would delete them. Retire the script, or keep it without `--delete` and on named paths only; the plan picks.

Little is left for it to send. `scripts/extract_stations.R`, which makes `stations_realtime.parquet`, needs a local database that no clone has, and stops at
its line 19 even with it (it reads `t`, which nothing defines). The batch says so in a comment there and in `CLAUDE.md`; a repair is an issue of its own. The mirror is also described in the comments of `scripts/extract-eccc.R`,
`scripts/sqlite_to_parquet.R`, `scripts/update-temp-realtime.R` and `scripts/historic-fold.R`, in `data/readme.md`, and in `CLAUDE.md`'s lines on
the bucket, on `sync-data.R` and on `data/`. They change with it. Nothing in the bucket is changed by this batch. #42's branch edits `CLAUDE.md` and
`scripts/historic-fold.R` too and is further on, so it goes first where both are ready. Members: #32.

**Done when:** `sync-data.R` is gone, or runs without `--delete` on named paths only. The deletes left in the bucket are the monthly
snapshot's own folder, one parameter of `canonical/` at a time (`scripts/compact.R`, `scripts/historic-fold.R`) and the fold's lock file. Nothing
outside `planning/archive/` still calls `data/` a mirror of the bucket.

### 2. The README's sticker and its note on revised flows

- [ ] Carried by move 1, #90001

**Touches:** `README.Rmd`, `README.md`, `index.html`, a new `research/eccc-revisions.md`, `research/README.md`, `CLAUDE.md`, a new
`data-raw/logs/eccc_revisions/revisions_count.R`

The README gains the hex sticker in its header; `man/figures/logo.png` is committed and nothing in `README.Rmd` shows it.

The cause of the changed flows at 08EE013 is settled: ECCC revised them. Read on 2027-01-02, the five snapshots from 2026-05-14 to
2026-10-01 give the same monthly means (6.564, 7.746 and 14.998 m³/s for December 2025 to February 2026), and the snapshot of 2026-11-01
is the first with the lower ones (0.685, 0.647, 0.684). The snapshot of 2026-12-02 moves most months slightly again, and March 2026
from 0.97 to 1.32. November 2025 and March 2026 first changed in that same November snapshot, which the issue did not check. `canonical/` holds the newest value, as it
is built to. What is left is to say so where a reader meets it: the README says that corrections replace provisional readings and that
`realtime/` keeps the earlier ones, and not that a flow can change more than tenfold, months after it was first archived. Count, for daily flow
(Parameter 6), how many stations and days the snapshots of 2026-10-01 and 2026-11-01 both hold with different values, and how many changed by more
than half, so that the note gives a size. Copy the two snapshots locally first: read over the network, the count did not finish in 110 seconds. Members: #16, #39.

`README.md` and the published page are rendered from `README.Rmd`. The page reads a local file that no clone has, so render it with
`update_query = TRUE`. #42's branch edits `README.Rmd` too, and renders both again after it
publishes: whichever lands second renders from `main`.

**Done when:** the sticker shows in `README.md` and on the published page, and the README and a research note say that a stored provisional
value can be replaced, by how much it has been, and where the earlier one is kept. The note gives the cause at 08EE013 and those counts.

### 3. The daily water temperatures in ECCC's 1994 to 2016 database

- [ ] Carried by move 2, #5

**Touches:** `scripts/extract-eccc.R`, a new `scripts/eccc-daily.R`, a new `scripts/eccc-daily-test.R`, `scripts/query-helpers.R`,
`scripts/query.R`, `README.Rmd`, `README.md`, `index.html`, `research/historic-archive.md`, `research/README.md`, `CLAUDE.md`

The database (`data/eccc/WaterTemperature_1994to2016.mdb` in the bucket) was opened on 2027-01-02. For BC it holds one row a day, with the
minimum, mean and maximum and the number of readings behind them, and no sub-daily reading: its one table of those covers five stations,
all in Atlantic Canada. So it cannot be merged into `canonical/Parameter=5/`, which holds sensor readings, and a reader that asks for 20 hours a day would
drop every row.

It holds 186,010 BC days at 125 gauges, 1996 to 2016. Each day passed the screening rules of the report that came
with it, and readings below 0 °C and days that failed were left out, so winter days are fewer and lean warm. The database also holds one
comment a station on its quality, some split by year or season: 66 of the 125 are plainly ok, and most of the rest are to be checked or doubtful. `canonical/` has no reading on
93,524 of those BC days, at 77 gauges; 69,683 fall in 2002 to 2010, and the eight gauges the issue names are all among them. From 2011 to 2016 both hold 88,844
full days, and their means differ by a median of about 0.1 °C each year when the day is taken at UTC-8. Which day the database uses is not stated, so
the batch settles that first. The same comparison answers the issue's first question: the later file dumps hold sub-daily readings, and the
database holds daily figures that overlap them, mostly from 2011. The database also holds spot readings, which are left out unless the plan finds a use. #42's branch
edits the README, `scripts/query.R` and `research/historic-archive.md` too and is further on, so it goes first where both are ready. Members: #5.

**Gate:** the owner's, since it shapes stored data. (a) Recommended: a daily table of its own beside `canonical/`, with its own reader and each
station's comment in it, so that nobody takes a daily mean for a sensor reading; (b) write down what the database holds and store nothing, which leaves the 93,524 days out; (c)
write it down as in (b), and ask ECCC for the sub-daily readings behind it, a request the owner sends and an issue of its own carries.

Under (a) the batch has its own upload script, and the table is uploaded and checked before the pull request merges: it goes to a new prefix that nothing
reads yet, so the merge can close the issue. (b) alone answers what the issue first asked.

**Done when:** `research/historic-archive.md` says what the database holds, how its day is defined (or which offsets were tried and why none
settles it), what the screening left out, how its stations are rated and how far it repeats the other files, and carries a new verified date. Under (a) the table is also in the bucket and its reader returns it; under (c) the
request is drafted in its own issue.

### 4. The monthly merge refuses a half-replaced parameter

- [ ] Carried by move 3, #45

**Touches:** `scripts/compact.R`, `scripts/compact-functions.R`, `scripts/compact-test.R`, `scripts/historic-functions.R`,
a new `scripts/historic-fold-test.R` (new to `main`: #42's branch adds it), `CLAUDE.md`

`scripts/compact.R` uploads each parameter with `--delete` and writes the meta last. A run that dies during an upload leaves that parameter part
old and part new, and the next run merges onto the mix. The only check that can notice lost readings compares that parameter's row count with
the last recorded, so a mix that lost some gauges can pass. The fix stops before the merge unless the downloaded parameter holds exactly the rows the meta counts, with no key twice.
`check_partition_whole()`, on #42's branch in `scripts/historic-functions.R`, does that, and its message is written for the fold, so it needs one for
the monthly run.

The check alone would also refuse a parameter replaced whole before the run died, which today recovers by itself. So the run also records each
parameter it finishes, or keeps what it merged from, and the next run goes on from there; the plan picks. Two things bear on it: the script
stops when the live meta differs from the one it first read, so a run that updates the meta part-way must read it again; and the monthly runner's work
directory does not outlive the job. A parameter new to the store has no count in the meta and must still pass, and a rebuild with no meta is left as
it is. The script's header, which promises that the next run heals itself, changes to match. #42's `scripts/historic-fold-test.R` runs the real
`scripts/compact.R` against a stand-in for the bucket and matches the check's message, so the tests go there and a reworded message changes it. Members: #45.

**Done when:** `scripts/compact.R` refuses a half-replaced parameter before it merges, its message says how to restore it, and a test shows a mix that
passes today's check being refused. A run that died between two parameters can be run again with no repair by hand, and a test shows that too.

## Singles

- #42: held by branch `42-water-temperature-days-missing-from-dece`, and closed by hand once the store is published (model: —)
- #43: nothing to build until ECCC answers; the owner decides whether to send the request the issue drafts (model: —)
"""


def main():
    if len(sys.argv) != 2:
        print("usage: backlog_edits.py <path to backlog.md>")
        return 2
    path = sys.argv[1]
    with open(path, encoding="utf-8") as f:
        if f.read().strip():
            print(f"REFUSE: {path} is not empty: main has a backlog now, or this pass is already in it")
            return 1
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    print("WROTE: 3 moves, 4 batches")
    return 0


sys.exit(main())
