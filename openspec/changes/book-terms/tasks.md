# Tasks

Scope: the three coined names the readers judged not standard on `b12f34f`, wherever the book, its figures and the
practice pack print them, and the p. 113 split. New scope enters as a task here before it is worked.

## 1. Text

- [x] 1.1 The three replacements, the measure words and the index keys are applied; done when no source outside
      `openspec/` and `CHANGELOG.md` prints 做法卡, 冻结时刻 or 转述有损.
- [x] 1.2 The decided-terms rule names the three old words; done when `vale ... test .config/checks/vale` passes with
      the new case and `vale ... book/` reports nothing.
- [x] 1.3 Chapter 18's block is split before the command that creates the task; done when the scratch build's early
      layout rules report no thin split on p. 113.
- [x] 1.4 The changelog records the change; done when the light checks pass.

## 2. Verification

- [x] 2.1 The edition builds within its ceiling and its layout rules; done when it has at most 200 pages and
      `tests/test_layout.py` passes in a host ticket (199 pages; 34 passed on `5cb37dc`).
- [ ] 2.2 The commands review and the reading of the changed passages are recorded in
      `publication/acceptance/reviews.toml`; done when `tests/test_acceptance.py` passes.

The full proof runs once, on the archive head, as the landing procedure orders.
