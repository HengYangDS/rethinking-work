# Tasks

Scope: correct the places the whole-body error-rate sample of `e3982fd` counted, and their kinds across the book,
before the release. New scope enters as a task here before it is worked.

## 1. Corrections

- [x] 1.1 The counted places are rewritten; done when none of their counted wording remains in `book/` or `diagrams/`.
- [x] 1.2 The places of the same kinds are corrected or answered; done when every place the readers of the colon kind
      found or left undecided is corrected or answered in the design.
- [x] 1.3 The free cold read's points on the corrections are taken or answered; done when the design covers each.
- [x] 1.4 The changelog records the corrections under Unreleased; done when the light checks pass.

## 2. Verification

- [x] 2.1 The edition builds within its ceiling and its layout rules; done when it has at most 200 pages and
      `tests/test_layout.py` passes in a host ticket.
- [x] 2.2 The commands review and the re-read of the changed passages are recorded in
      `publication/acceptance/reviews.toml`; done when `tests/test_acceptance.py` passes.

The full proof runs once, on the archive head, as the landing procedure orders.
