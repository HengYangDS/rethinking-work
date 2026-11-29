# Tasks

Scope: correct the fifteen places the error-rate sample of `2039b35` counted, and their kinds across the book, as the
owner chose. New scope enters as a task here before it is worked.

## 1. Corrections

- [ ] 1.1 The fifteen counted places are rewritten; done when none of their counted wording remains in `book/` or
      `diagrams/`.
- [ ] 1.2 The places of the same kind found across the book (`context.typ`, three; the back matter's tool map, two;
      `memory.typ`, two) are corrected; done when the sampler's kinds lists have no uncorrected hit.
- [ ] 1.3 The free cold read's points on `3f6802e` are answered (`context.typ` 调用了谁, `orchestrate.typ` 是谁写上的,
      six wordings); done when each point is taken or answered in the design.
- [ ] 1.4 The sampler's notes on the re-read of `3f6802e` are taken or answered; done when design decision 11 covers
      each.
- [ ] 1.5 The second cold read's errors and notes are taken or answered; done when design decision 12 covers each.
- [ ] 1.6 The sampler's readers' points on `11dc544` and `6fdef43` are taken or answered; done when design decision 13
      covers each.
- [ ] 1.7 The third cold read's notes are taken or answered; done when design decision 14 covers each.
- [ ] 1.8 The places the re-reads of `fd934cd` and `96db469` counted, and their kind in appendix D, are corrected;
      done when design decision 15's rule holds in the table's 条件与结果 column.

## 2. Verification

- [ ] 2.1 The edition builds within its ceiling and its layout rules; done when it has at most 200 pages and
      `tests/test_layout.py` passes in a host ticket.
- [ ] 2.2 The commands review and the re-read of the changed passages are recorded in
      `publication/acceptance/reviews.toml`; done when `tests/test_acceptance.py` passes.
- [ ] 2.3 The changelog records the corrections under Unreleased; done when the light checks pass.
