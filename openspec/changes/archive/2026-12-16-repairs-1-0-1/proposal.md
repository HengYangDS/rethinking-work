## Why

The owner asked for a comprehensive repair and optimisation pass before 1.0.1 ships (「做全面修复优化」, 2026-12-15), and
chose that it cover both the repository and the book. A read-only audit of the whole repository found six defects, none
of which corrupts a released artifact but each of which can mislead the person reading its output:

- A `v<VERSION>` tag that is lightweight or unsigned is invisible to the acceptance check, so a head can pass with the
  baseline of an older release recorded against it.
- The page report numbers chapters from the baseline ledger's row order, so `--baseline` shifts every number after a
  chapter the baseline lacks, and a malformed row raises `IndexError` instead of naming the row.
- A second `model_ruler --ask` run leaves the previous run's `runs/*.sql` files beside the new ones, so a reader cannot
  tell which query produced the results on screen.
- `edition-archive` deletes every `build/artifacts/edition/*.tgz`, including archives of earlier releases that were
  built and never attached.
- The page report recomputes every page's foot on each call, re-reading page boxes that its own requirement says are
  read once.
- The page report declares the same argparse options twice, once before and once after the subcommand, so an option
  added to one copy silently does not exist in the other.

## What Changes

- `tests/test_acceptance.py` counts every `refs/tags/v*` tag and fails, naming it, when a tag matching
  `v<major>.<minor>.<patch>` carries no signature or no tag date; the baseline still comes from the signed tags only.
- `publication/diagnostics/page-diagnostics.py` takes chapter numbers from the built book's own chapter marks, refuses
  a baseline row that is not one, and caches the feet it computes.
- `exercises/templates/eval/model_ruler.py` clears the previous run's kept queries before it writes the new ones.
- `publication/justfile` limits the edition archive's cleanup to the archive of the version being built.
- The page report's command line is declared once, so every option exists before and after the subcommand.
- `tests/test_exercises.py` gives the model ruler's cases their own module, `tests/test_model_ruler.py`: a test for the new
  cleanup took the file past the repository's module size ceiling, and the ruler is the one exercise that calls a model.
  The practice pack keeps shipping `tests/test_exercises.py` and counts the checks in it.

The book's own text is read whole and repaired in the same Change: the passages that contradict the records the book
cites, the sentences that take more words than their point needs, and the typography the gates do not hold.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `editorial-acceptance`: a release tag that carries no signature now fails the check that reads the baseline, instead
  of being skipped, so a head cannot pass against an older release by way of a tag no one signed.

## Impact

`tests/test_acceptance.py`, `tests/test_diagnostics.py`, `tests/test_exercises.py`, `tests/test_model_ruler.py` (new),
`tests/test_practice_pack.py`, `tests/README.md`, `publication/diagnostics/page-diagnostics.py`, `publication/justfile`,
`exercises/templates/eval/model_ruler.py`, `openspec/specs/editorial-acceptance/spec.md`, and the book's text under
`book/`. The release procedure, the tag and the release pages are the release Change's, not this one's.
