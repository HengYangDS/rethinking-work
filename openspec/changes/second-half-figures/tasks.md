# Tasks

Scope: the five figures of the second half (`check-reuse`, `long-task`, `helpers`, `ruler`, `layers`), each drawn once by a figure with a caption and an alternative text, with the edition at no more than 200 pages. New scope enters as a task here before it is worked.

## 1. Figures

- [x] 1.1 The five diagram sources, their five `reader-figure` calls and their five rows in `diagrams/README.md` are in the lane; done when `verify.typ`, `run.typ`, `orchestrate.typ`, `evaluate.typ` and `standing.typ` each hold one call
      (five calls found by `grep` on the lane's working tree).
- [x] 1.2 The scratch build keeps the ceiling and the early layout rules; done when it has at most 200 pages, no compiler warning, and `layout-early.py` reports nothing
      (200 pages, 0 warnings, five rules pass, with the patch staged on `0162772`).
- [ ] 1.3 The changelog records the addition; done when the light checks pass.

## 2. Verification

- [ ] 2.1 The layout and publication tests pass in a host ticket; done when `tests/test_layout.py` and `tests/test_publication.py` pass on the head that carries the changelog.
- [ ] 2.2 Every page from each figure to the end of its chapter is looked at; done when none shows a short page, a stranded line or a box that overflows
      (the pages that hold the figures were looked at on the lane head, the pages after them are not yet).
- [ ] 2.3 Readers compare each caption, description and box wording with the text it stands for; done when their findings are fixed, or declined with the reason
      (a paid run: `budget.py --need` first).
- [ ] 2.4 The commands review and the reading of the changed passages are recorded in `publication/acceptance/reviews.toml`; done when `tests/test_acceptance.py` passes.

The independent review, the archive, the full proof, the landing and the retirement of the lane follow the landing procedure and run once, on the archive head.
