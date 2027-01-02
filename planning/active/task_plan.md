# Task: Backlog sweep 2027-01-02 (#44)

**If we do it:** this repo's `planning/backlog.md` places every open issue in a move again, so the next move can be started. **If we never do:** the issues filed since the last sweep stay in no move, and nothing starts them.

A backlog sweep, run as planned work, and this repo's first: there is no `planning/backlog.md` yet. Its plan session read the issues and parks the report below as its plan. The build writes the file, files one umbrella, and opens one pull request that closes this issue.

Sweep: 3 moves, 4 batches, 0 closures, 8/8 placed

## Decided at the gate

No pane gate: parked for the coordinator's plan gate (2027-01-02). The placement is the sweep's own, by its rules. What a move needs from the owner is asked at that move's own plan gate.

- **The file is written although the repo is small.** The sweep's own note says a repo with about six open issues needs a ranked list and not this file. The issue asks for the file, and the coordinator reads the next move from it, so it is written, and kept to three moves.
- **#42 takes no batch.** Another session holds it, on a branch that has not merged. It is a single naming that branch.
- **#43 is a single, not a waiting move.** Nothing can be built until ECCC answers a request only the owner can send.
- **#5 is a move of its own, with itself as the umbrella.** It is the only one that shapes stored data, so its plan has a gate the others do not need.
- **#45 is a move of its own that waits on #42.** It was filed while this report was being written. Its fix uses a check that exists only on #42's branch, so folding it into move 1 would make move 1 wait too.
- **Batch 3 verifies `research/historic-archive.md` again**, in place of an issue for it, since it edits that file.
- **#39 is placed, not closed.** Its cause is now settled, and its second question, what the documentation should say, is still open.

## The report

### Proposed closures

None. Each ask of the six issues no branch holds was read against `origin/main`, and each still has one open.

| issue | ask | verdict on `origin/main` |
|---|---|---|
| #32 | retire the sync script, or drop `--delete` and limit it | open: the script still mirrors `data/` with `--delete` |
| #32 | update the layout list's line | open: the line warns of the danger and still describes the mirror |
| #16 | add the sticker to the README header | open: the logo is committed, and `README.Rmd` does not show it |
| #39 | which cause: a revision by ECCC, or how our files are combined | settled 2027-01-02: a revision by ECCC (`findings.md`) |
| #39 | whether the documentation should say values can be replaced | open: the README says so of corrections in general, not how large a change can be |
| #5 | read the database, and say what it repeats | open: opened for this pass, and nothing in the repo says what it holds |
| #45 | refuse a half-replaced parameter, with a test | open: `scripts/compact.R` merges whatever it downloads |
| #43 | decide whether to ask ECCC, ask, fold what comes | open: the owner's decision first |

### The moves and their batches

- **Move 1, batches 1 and 2 (#32; #16, #39).** Free to start; model sonnet (small, well-specified edits). Batch 1 retires the script that can wipe the bucket, or limits it. Batch 2 puts the sticker in the README and says how far a provisional flow can change, in one render. No gate for the owner.
- **Move 2, batch 3 (#5).** Free to start; model opus (a real design choice, over several files). ECCC's 1994 to 2016 database holds daily water temperature only, so it cannot join the sensor readings in the archive. Gate, the owner's: a daily table of its own (recommended), a written note only, or a note and a request to ECCC.
- **Move 3, batch 4 (#45).** Waits on #42; model opus (the check is already written, but how a run records what it finished is a real choice, on the script that writes the live store). The monthly merge stops when a run died halfway through replacing a parameter, where today it can merge onto the mix and lose readings. A run that died between two parameters still recovers by itself. No gate for the owner.

### Ranked top three

1. **#32**, in move 1: one run of the script from a fresh clone deletes the store. Bucket versions make that recoverable, object by object. It can start now.
2. **#45**, move 3: the loss it describes would be silent. It has not been seen to happen, and it cannot start before #42's code is in. Best done before the monthly run of 1 February.
3. **#5**, move 2: 93,524 gauge-days of BC water temperature sit in the bucket unread, 69,683 of them from 2002 to 2010.

No issue names a failure that has happened again since it was filed.

### What claimed branches already build

#42's branch adds a fifth historic file and edits `CLAUDE.md`, `README.Rmd`, `README.md`, `research/historic-archive.md`, `research/README.md`, `scripts/query.R`, `scripts/historic-fold.R` and `scripts/compact.R`, among others. It settles no part of #5, #16, #32 or #39. It holds the check #45 wants to reuse, not yet called from `scripts/compact.R`. It filed #43 and #45.

### The lanes the pass makes

Moves 1 and 2 clash on `README.Rmd`, `README.md`, `index.html` and `scripts/extract-eccc.R`. Neither needs the other's work, so neither waits: whichever merges second brings main in and renders again. Each edits its own place in the README, so no file takes a section per move. Move 3 shares only `CLAUDE.md` with each of them, which is no clash.

### Orders outside the moves

#42's branch goes first where a move shares its files, since it is well on. It shares `CLAUDE.md`, `scripts/historic-fold.R` and the README with move 1, and the README, `scripts/query.R` and the historic note with move 2. Neither move needs its data. Batches 1, 2 and 3 say so, and #42's body gets the same line (`findings.md`). After its merge it renders the README and the published page once more, from `main`. No pull request is open in this repository (read 2027-01-02).

### Research issues

The check flags two files.

- `research/historic-archive.md`, by age (verified 2026-09-30): no issue. #42's branch dates only what it adds, so batch 3, which edits the file, verifies the rest.
- `research/eccc-realtime-access.md`, undated: one issue, drafted in `findings.md` under "Research issue to file". The next pass places it.

### For the owner to know

- **#43 waits on you.** Its request to ECCC is drafted in the issue and has not been sent.
- **The changed flows at Buck Creek were ECCC's revision.** The archive holds the newer, lower values. Work that used the earlier ones has monthly flows 8 to 24 times too high for December 2025 to March 2026.

### The umbrella to file

One, for move 1. Its title and opening lines are in `findings.md` under "Umbrella to file", with the rest as printed from the draft. #5 and #45 are their own umbrellas, and their bodies are edited as `findings.md` drafts.

### The placed count

The frozen set is 8 open issues: 5 in batches (#32, #16 and #39 in move 1, #5 in move 2, #45 in move 3), 2 singles (#42, #43), and this sweep's own issue, #44, named on the `**Verified:**` line. None was left open in a ticked batch.

public repo: the file and the umbrella bodies will be scanned before writing.

## Phase 1: Write the pass

- [ ] `/backlog-sweep` step 0 again (`NWO`, `VIS`, `T`); write `findings.md`'s `## Frozen set` to the git dir's frozen set every time, replacing whatever file is there, and refuse when that section is missing or empty. The record stays in `findings.md`
- [ ] Read #44 for the go, then `/backlog-sweep` step 5 with `SWEEP_ISSUE=44`: the go's re-read, each line it prints applied. The draft is `planning/active/backlog_edits.py` over an empty file, since `main` has no backlog. Then the coverage check
- [ ] If #42 has closed or its pull request has merged by then, move its single's line to what is true that day, and read batches 1 to 4 against what it changed. Move 3's wait follows it: once #42 has an open pull request, the state cell becomes `**waiting** on PR #N`, with that number and nothing else, so the merge opens the move; once that has merged, `open`. Look again before each push, and change the `**Waits on:**` line in #45's body with it: #42 itself is closed by hand, later than its merge, so a wait left on the issue opens late
- [ ] Step 6: draft the one umbrella body (`findings.md`'s opening lines, then the part printed from the file) after the go stamp, `UMBRELLAS=1`, then the scan over `planning/backlog.md` and the draft

## Phase 2: File and record

- [ ] Step 7: file the umbrella (`--body-file`); write its number in place of `#90001` in the Moves row, the `## Order` rows and the two carry lines; then the tick check on a copy (every path passed explicitly), `lanes`, the model check, and the umbrella body against the file
- [ ] File the research issue `findings.md` drafts
- [ ] Edit the bodies of #5, #39, #42 and #45 as `findings.md` drafts under "Member bodies to edit", each after a fresh read; leave #42 alone if it has closed
- [ ] No closure comments: the report proposes none
- [ ] Step 8 on this branch, never the default branch: commit `planning/backlog.md` ("Backlog pass: 3 moves, 4 batches, 0 closures")
- [ ] `/code-check branch` after the last edit to `planning/backlog.md`: before each round, merge `origin/main` and run step 8's re-read with `MODE=round`, applying each new line before the round reads
- [ ] Step 8's re-read with `MODE=push` before each push

## Phase 3: Close out

- [ ] `/planning-archive`, then `/gh-pr-push`, with the push re-read between them over the archived `findings.md` (`FROZEN=`); the PR body carrying `Closes #44` outside any code span (no other issue closes)

## Validation

- [ ] Tests: none run here, since no code changes (`planning/` only)
- [ ] `/code-check` clean over the branch
- [ ] PWF checkboxes match landed work
- [ ] `/planning-archive` on completion

Verification: the coverage check prints all 8 frozen issues placed; the tick check says every open move ticks cleanly on a copy; `lanes` prints the one clash above and no `UNKNOWN` (on a copy outside the repo, with the repo root named to it); the model check names no word outside the rubric; the scan is clean; `backlog_edits.py` over an empty file gives the draft, and refuses its own output.
