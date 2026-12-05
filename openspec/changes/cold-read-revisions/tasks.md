# Tasks

Scope: the 163 points of the cold read of the frozen candidate `cf2d021`
(`build/evidence/freeze-candidate-20261204/cold-read/readers/P1.md` to `P7.md`). New scope enters as a task here
before it is worked.

## 1. Text

- [x] 1.1 Every point is fixed, adjusted or declined with its reason in `design.md`; done when the disposition list
      accounts for all 163 points and the book carries each accepted change.
- [x] 1.2 The book-wide names are applied everywhere; done when no source under `book/` prints a replaced name.
- [x] 1.3 The changelog records the change; done when the light checks pass.

## 2. Verification

- [ ] 2.1 The edition builds within its ceiling and its layout rules; done when it has at most 200 pages, no compiler
      warning, and `tests/test_layout.py` passes in a host ticket on this head.
- [x] 2.2 Readers who did not write the changes read every changed passage; done when each point they raise is settled
      or declined with its reason.
- [x] 2.3 The commands review and the reading of the changed passages are recorded in
      `publication/acceptance/reviews.toml`; done when `tests/test_acceptance.py` passes.

The full proof runs once, on the archive head, as the landing procedure orders.
