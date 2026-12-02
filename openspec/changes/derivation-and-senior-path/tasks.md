# Tasks

Scope: the committee's two remaining conditions under 立意 on edition 0.2.10: incentives, letting go and culture from
one argument, with where the book departs from Deming and from the research on psychological safety; and the senior
member's path as its own section. New scope enters as a task here before it is worked.

## 1. Text

- [x] 1.1 Chapter 30's two paragraphs, chapter 31's section and appendix D's two entries are the agreed L5; done when
      `book/` differs from the lane's base only by `b1-rest-l5-book.patch`.
- [x] 1.2 The changelog records the change; done when the light checks pass.

## 2. Verification

- [x] 2.1 The edition builds within its ceiling and its layout rules; done when it has at most 200 pages and
      `tests/test_layout.py` passes in a host ticket.
- [x] 2.2 The commands review and the reading of the changed passages are recorded in
      `publication/acceptance/reviews.toml`; done when `tests/test_acceptance.py` passes.

The full proof runs once, on the archive head, as the landing procedure orders.
