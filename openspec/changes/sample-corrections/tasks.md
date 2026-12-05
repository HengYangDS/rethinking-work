# Tasks

Scope: the three counted errors of the frozen candidate's error-rate sample and the one stale printed count found
by the command re-run, both under `build/evidence/freeze-candidate-20261205/`. New scope enters as a task here
before it is worked.

## 1. Text

- [ ] 1.1 The three counted errors are corrected as `sample/errors.tsv` gives them; done when no source under
      `book/` prints the old wording.
- [ ] 1.2 The code-review-graph line in `context.typ` matches the block's output at this head; done when the
      printed line and the run agree.
- [ ] 1.3 The changelog records the change; done when the light checks pass.

## 2. Verification

- [ ] 2.1 The edition stays within its ceiling and its layout rules; done when it has at most 200 pages, no
      compiler warning, and `tests/test_layout.py` passes in a host ticket on this head.
- [ ] 2.2 The commands review and the reading of the changed passages are recorded in
      `publication/acceptance/reviews.toml`; done when `tests/test_acceptance.py` passes.
- [ ] 2.3 The PDF is rebuilt from this head and the candidate re-frozen; done when its sha256 and page count are
      recorded under `build/evidence/freeze-candidate-20261205/`.
