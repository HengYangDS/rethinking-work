## Why

The whole-repository review of 2026-12-17 (`build/evidence/full-audit-20261217/merged-list.md`) made 184 live points
in the paths that `manuscript-spec-fixes` and `layout-book-ruler-fixes` reserved. Those Changes recorded no answer
point by point, so a read-only check on 2026-12-19 (`build/evidence/full-audit-20261217/reserved-check-20261219/`)
compared each point at the review head `0219016` with dev `82773ad`: 109 are fixed, 73 are still open, one is not a
defect and one cannot be settled from the files. The checkers also found three defects beside the points. The
owner's goal of 2026-12-16 asks that every confirmed point be fixed.

## What Changes

- Each of the 73 open points and the three side findings is read again on the current head and answered at its
  owner: a confirmed defect is fixed, with a test where the defect is in code, a check or a printed command whose
  result a test can hold; a point the current text already answers, or one whose remedy would make the book less
  true, is recorded in `design.md` with the reason.
- The manuscript (`book/`, `exercises/`, `publication/notes/`): printed commands that continue after a failed step
  stop at it; counts, references and conditions that disagree with the text they restate agree with it; the book's
  READMEs describe the source as it is.
- The layout helpers and their tests: the contents' part rows, the figure styles, the reference comments and the
  package notice check hold what they state.
- The companion checks: the transfer cases, the light model's query, the cutoff boundary, the one-sided keys, the
  delisting rule and the model ruler's inputs have tests that fail on the defect each point names.
- The specifications whose text differs from the check or the manuscript (`editorial-acceptance`, `layout`,
  `manuscript-structure`, `reader-exercises`) are restated by this Change's deltas, or the check is brought to the
  requirement.
- `CHANGELOG.md` records the change under Unreleased.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `editorial-acceptance`, `layout`, `manuscript-structure`, `reader-exercises`: the requirements whose statement
  differed from the check or the manuscript are restated.

## Impact

`book/`, `exercises/`, `publication/notes/`, `publication/layout/`, `publication/justfile`, `tests/`,
`openspec/specs/` through this Change's deltas, `CHANGELOG.md` and `publication/acceptance/reviews.toml` (the reading
and the commands review of the new head). The edition stays within the 256-page ceiling. No release, tag or change to
`main`.
