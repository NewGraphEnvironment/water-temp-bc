# Plan review — #42

Blockers raised: 0
Owner forks: 0

One review by a fresh reader, 2027-01-02, of the plan against the issue, its comments and the code. 15 findings. Each was checked against the data or the code before it was folded or declined.

1. **Acceptance: the fold check's remedy left almost no check.** Confirmed: live p5 has 5,842,566 snapshot rows against 4,996,180 before the first fold, so a large loss would pass. Folded: the fold compares snapshot rows before and after with equality, records them, and the check reads that record.
2. **Gap: the PSF comparison could not be run from these files.** Folded: the 26 days still short are listed in `findings.md`, and the build no longer needs the PSF copy.
3. **Assumption: 08EE020 gets a false step.** Confirmed from the winter means. Folded as a stated consequence and a line in the research note.
4. **Gap: three choices put as the owner's.** Declined as open decisions. 08EE020 follows the newest-wins rule settled with the first fold. 08HD032 is ECCC's own data, plausible, continuous with the record before it, and replaces nothing. Issues in this repo need no asking, and nothing is sent to ECCC. All three are named in the plan.
5. **Gap: the dump folder's name has a space.** Confirmed in the bucket listing. Folded.
6. **Acceptance: the before-and-after check missed metadata and was loosely worded.** Folded: metadata columns and exact counts.
7. **Gap: nothing said to leave the 2025-05 file's exclusion list alone.** Folded, with the reason.
8. **Gap: a re-fold overwrites the first fold's record in the meta.** Confirmed in the code. Folded as a `refolds` entry.
9. **Ordering: row counts and the render come before the publish.** Folded: counts and both renders move to the owed list.
10. **Gap: documentation edits missing from the list.** Confirmed by search. Folded.
11. **Gap: parameters 1 and 18 skipped, and 1 is called frozen.** Confirmed: 17,671 snapshot rows in parameter 1, none in 18. Folded.
12. **Gap: CRLF, empty `Symbol`, and an existing reader.** Confirmed. Folded.
13. **Ordering: retry, shared publish variable, rollback.** Folded.
14. **Scope: two items go past the issue.** The note on #5 is now marked optional. The HYDAT comparison stays: it says whether the parameter 6 hole matters.
15. **Gap: handoff.** Folded: the pull request's wording and the owed item's target. The resume block is written by the park itself.

The reviewer also traced and found sound: the `harvested_at` order, the re-fold as a no-op for the other files, a bootstrap giving the same store, the window between merge and publish, the publish order, and the arithmetic.

## Files the plan names

```
scripts/historic-functions.R
scripts/historic-fold.R
scripts/historic-fold-check.R
scripts/historic-test.R
scripts/functions.R
scripts/extract-eccc.R
scripts/compact.R
scripts/compact-functions.R
scripts/compact-test.R
scripts/snapshot-test.R
scripts/query.R
research/historic-archive.md
README.Rmd
README.md
CLAUDE.md
data-raw/logs/historic_fold/README.md
```
