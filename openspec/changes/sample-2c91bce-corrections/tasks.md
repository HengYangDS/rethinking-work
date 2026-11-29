# Tasks

Scope: correct the eleven errors the second error-rate sample of `2c91bce` counted, and their kinds across the book,
before any release. New scope enters as a task here before it is worked.

## 1. Corrections

- [x] 1.1 The eleven counted places are rewritten; done when none of their counted wording remains in `book/`.
- [x] 1.2 The places of the same kinds found across the book are corrected; done when every place the whole-book
      search reported is corrected or answered in the design.
- [x] 1.3 The free cold reads' points on the corrections are taken or answered; done when design decisions 4, 5
      and 8 cover each.
- [x] 1.4 The places the paid re-read of `391163c` counted, and their kinds, are corrected; done when design decision
      6 covers each.
- [x] 1.5 The places the read-through of the unsampled pages at `391163c` counted, and their kinds, are
      corrected; done when design decision 7 covers each.
- [x] 1.6 The place the paid re-read of `21832e1` counted, and its kind, is corrected; done when design decision 9
      covers it.

## 2. Verification

- [x] 2.1 The edition builds within its ceiling and its layout rules; done when it has at most 200 pages and
      `tests/test_layout.py` passes in a host ticket.
- [x] 2.2 The commands review and the re-read of the changed passages are recorded in
      `publication/acceptance/reviews.toml`; done when `tests/test_acceptance.py` passes.
- [x] 2.3 The changelog records the corrections under Unreleased; done when the light checks pass.
