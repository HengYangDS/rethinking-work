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
- [x] 2.2 The commands review and the reading of the changed passages are recorded in
      `publication/acceptance/reviews.toml`; done when `tests/test_acceptance.py` passes
      (8 tests pass on `6c008d9`; entries read 2026-12-04T14:17:05+08:00).

The full proof runs once, on the archive head, as the landing procedure orders.

## 3. Global de-AI pass (owner, 2026-12-03 18:5x)

Scope: the owner asked for a global pass that removes wording no Chinese technical author would write, without
raising the book above its page ceiling. The pass is read by three families part by part; this section records its
work and its verification.

- [x] 3.1 Every accepted row of the eight part tables and the book-level decisions is in the book, or is replaced by
      a later agreed row; done when the round-6 and round-7 tables report no missing row, and `parts/superseded.tsv`
      traces each row that a later round rewrote to the row now in its place, apart from the one space recorded in
      `parts/part-5-merge-note.md` (verify-merge.py: 39 and 11 rows checked, 0 missing).
- [x] 3.2 No place prints 「要点」 for a card; done when `grep -rn 要点 book/` shows only exercise-package sections
      and reference answers (4 occurrences, all of that kind).
- [x] 3.3 An unseen reader compares every changed passage, 原文 against 现在; done when its findings are in
      `build/evidence/deai/` and each is fixed, or declined with its reason
      (round-9 bundle 43 passages; 1 fix: orchestrate.typ:18 comma; 3 declined with reason).
- [x] 3.4 The edition keeps its ceiling and layout; done when the scratch build has at most 200 pages, no compiler
      warning, and `tests/test_layout.py` passes in a host ticket on this head (200 pages; 15 passed on `6c008d9`).
- [x] 3.5 The changelog records the pass; done when the light checks pass (readiness gates all pass on `6c008d9`).
