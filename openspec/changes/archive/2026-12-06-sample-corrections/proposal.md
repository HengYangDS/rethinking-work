## Why

The error-rate sample of the frozen candidate (`9485f03`, PDF sha256 `96be1dc5…92e0`, 200 pages) counted three
punctuation errors, and the whole-book command re-run found one printed output that no longer matches the pack: the
code-review-graph count in `context.typ`. The sample's record is
`build/evidence/freeze-candidate-20261205/sample/RESULT.md`; the re-run's is
`build/evidence/freeze-candidate-20261205/commands/rerun-20261205.md`.

## What Changes

- The three counted errors are corrected as `sample/errors.tsv` gives them: the question mark inside the quotes
  (p.120), the appositive in brackets (p.129), and the 顿号 between two clauses (p.164).
- The code-review-graph line printed in `context.typ` gives the pack's real output at this head,
  `23 files, 118 nodes, 361 edges`, verified by running the block today.
- The sample's one uncounted outside-family yes (p.151) changes no text; its reasoning is recorded in `design.md`.
- The edition stays within its ceiling of 200 pages and its layout rules.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. The requirement that the book's prose keeps its decided wording covers these edits.

## Impact

Files under `book/parts/` (`diagnose.typ`, `evaluate.typ`, `talent.typ`, `context.typ`) and `CHANGELOG.md`. The
commands review and the reading of the changed passages are recorded in `publication/acceptance/reviews.toml`
before the archive.
