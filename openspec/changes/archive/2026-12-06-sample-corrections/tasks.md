# Tasks

Scope: the three counted errors of the frozen candidate's error-rate sample and the one stale printed count found
by the command re-run, both under `build/evidence/freeze-candidate-20261205/`. New scope enters as a task here
before it is worked.

## 1. Text

- [x] 1.1 The three counted errors are corrected as `sample/errors.tsv` gives them; done when no source under
      `book/` prints the old wording.
- [x] 1.2 The code-review-graph line in `context.typ` matches the block's output at this head; done when the
      printed line and the run agree.
- [x] 1.3 The changelog records the change; done when the light checks pass.

## 2. Verification

- [x] 2.1 The layout check is carried by the Change `rerun-corrections`, whose head contains this Change's text;
      done when that Change's task 2.1 holds the layout result for the head that is frozen, and this record names
      the successor instead of keeping a second copy of the step.
- [x] 2.2 The commands review and the reading of the changed passages are recorded in
      `publication/acceptance/reviews.toml`; done when `tests/test_acceptance.py` passes.
- [x] 2.3 The rebuild and the re-freeze are carried by the Change `rerun-corrections`, which rebuilds the one
      candidate that contains this Change's text; done when that Change's task 2.3 records the sha256 and page
      count, and this record names the successor.
