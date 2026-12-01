# Tasks

Scope: the committee's suggestions 3 and 5 on edition 0.2.10 (names and a figure for chapter 3's conditions; pages
freed by concise rewriting and by moving the exercises' answers). New scope enters as a task here before it is worked.

## 1. Structure

- [x] 1.1 The two conditions are named and the derivation figure replaces the list in chapter 3; done when every place
      that cites the conditions uses the names and `diagrams/README.md` lists the figure.
- [x] 1.2 第一次会话, 把事交出去 and 谁来做，谁负责 are folded; done when each has one page fewer than in 0.2.10.
- [x] 1.3 The four exercise chapters number their questions and close with their answers; done when no answer stands
      under its question and each question and answer link to each other.
- [x] 1.4 The layout holds the question and answer helpers and no declared page turn; done when `page-turn` occurs
      nowhere in the layout, the manuscript, the tests or the layout specification.
- [x] 1.5 The changelog records the change; done when the light checks pass.
- [x] 1.6 The independent review of the code is answered; done when each finding is taken in the code or declined
      with its reason in the design, and the release edition keeps its hash.

## 2. Verification

- [ ] 2.1 The edition builds within its ceiling and its layout rules; done when it has at most 200 pages and
      `tests/test_layout.py` passes in a host ticket.
- [x] 2.2 The commands review and the reading of the changed passages are recorded in
      `publication/acceptance/reviews.toml`; done when `tests/test_acceptance.py` passes.

The full proof runs once, on the archive head, as the landing procedure orders.
