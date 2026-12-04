# Tasks

Scope: the five figures of the second half (`check-reuse`, `long-task`, `helpers`, `ruler`, `layers`), each drawn once by a figure with a caption and an alternative text, with the edition at no more than 200 pages. New scope enters as a task here before it is worked.

## 1. Figures

- [x] 1.1 The five diagram sources, their five `reader-figure` calls and their five rows in `diagrams/README.md` are in the lane; done when `verify.typ`, `run.typ`, `orchestrate.typ`, `evaluate.typ` and `standing.typ` each hold one call
      (five calls found by `grep` on the lane's working tree).
- [x] 1.2 The scratch build keeps the ceiling and the early layout rules; done when it has at most 200 pages, no compiler warning, and `layout-early.py` reports nothing
      (200 pages, 0 warnings, five rules pass, with the patch staged on `0162772`).
- [x] 1.3 The changelog records the addition; done when the light checks pass
      (the entry is in `4fa6c77`; the 34 light checks pass on that head).

## 2. Verification

- [x] 2.1 The layout and publication tests pass in a host ticket; done when `tests/test_layout.py` and `tests/test_publication.py` pass on the head that carries the changelog
      (`4fa6c77`: 34 tests OK in ticket `layout-shf-4fa6c77-c`, 2026-12-04 17:15:22).
- [x] 2.2 Every page from each figure to the end of its chapter is looked at; done when none shows a short page, a stranded line or a box that overflows
      (24 pages of the `4fa6c77` build: 100; 107–115; 122–128; 130–133; 152–154. No page is short except where a chapter ends, no line is stranded, no box overflows).
- [x] 2.3 Readers compare each caption, description and box wording with the text it stands for; done when their findings are fixed, or declined with the reason
      (readers A and B, four rounds each, in `build/evidence/committee-structure/second-half-figures/readers/`, paid within the O260 cap; every finding is fixed in this head: 图 8 「检查往往察觉不到」, 图 9 the split line and both labels, 图 10 the delegation label moved onto the trunk and its alt rewritten, 图 11 two small texts and two arrows rerouted; 图 12 unchanged. The 200-page build was looked at: figures on pages 100, 107, 122, 130, 152).
- [x] 2.4 The commands review and the reading of the changed passages are recorded in `publication/acceptance/reviews.toml`; done when `tests/test_acceptance.py` passes.
      (8 tests pass on `9584504`; entries read 2026-12-04T20:19:03+08:00, both "no finding").

The independent review, the archive, the full proof, the landing and the retirement of the lane follow the landing procedure and run once, on the archive head.
