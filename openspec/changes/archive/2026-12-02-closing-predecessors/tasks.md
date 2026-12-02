# Tasks

Scope: the committee's three conditions under 立意 on edition 0.2.10 that concern the predecessors, the closing and
the citation of 带宽. New scope enters as a task here before it is worked.

## 1. Text

- [x] 1.1 The closing, chapter 3's three sentences, chapter 31's one word and appendix D's sources are the tenth draft;
      done when `book/` differs from `dev` only by `theme-10-book.patch`.
- [x] 1.2 The changelog records the change; done when the light checks pass.

## 2. Verification

- [x] 2.1 The edition builds within its ceiling and its layout rules; done when it has at most 200 pages and
      `tests/test_layout.py` passes in a host ticket.
- [x] 2.2 The commands review and the reading of the changed passages are recorded in
      `publication/acceptance/reviews.toml`; done when `tests/test_acceptance.py` passes.

The full proof runs once, on the archive head, as the landing procedure orders.
