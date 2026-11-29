# Tasks

Scope: correct the places the whole-body error-rate sample of `01dc80a` counted, and their kinds across the book,
before any release. New scope enters as a task here before it is worked.

## 1. Corrections

- [ ] 1.1 The counted places are rewritten; done when none of their counted wording remains in `book/`.
- [ ] 1.2 The places of the same kinds are corrected or answered; done when every place the sampler's search listed
      is corrected or answered in the design.
- [ ] 1.3 The free cold read's points on the corrections are taken or answered; done when the design covers each.

## 2. Verification

- [ ] 2.1 The edition builds within its ceiling and its layout rules; done when it has at most 200 pages and
      `tests/test_layout.py` passes in a host ticket.
- [ ] 2.2 The commands review and the re-read of the changed passages are recorded in
      `publication/acceptance/reviews.toml`; done when `tests/test_acceptance.py` passes.
- [ ] 2.3 The changelog records the corrections under Unreleased; done when the light checks pass.
- [ ] 2.4 The full proof passes on the lane's final head in a host ticket, running the tool moves of
      `supply-latest-stable` too.
