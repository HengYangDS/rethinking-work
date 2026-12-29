# Tasks: contents spacing

Scope: `publication/layout/style.typ`, `publication/layout/front.typ`, `tests/edition.py`,
`tests/contents_layout.py`, `tests/test_contents.py`, `tests/test_publication.py` and the Unreleased entry of
`CHANGELOG.md`. Landing, publication and the lane's retirement follow the archive as workflow.

## 1. Layout

- [x] 1.1 Declare the contents' steps and page gap once in `publication/layout/style.typ` beside the contents'
      columns and gutter, and widen the gutter; done when `front.typ` reads every contents step from the
      declarations and holds no literal step of its own.
- [x] 1.2 Set the part rows, chapter entries and section entries in `publication/layout/front.typ` at the
      declared sizes and steps; done when the built contents shows a section step of 3 pt, 6 pt under a chapter,
      12 pt above a chapter and 16 pt above a part row, and a chapter title and page print at 9 pt.
- [x] 1.3 Give each entry's grid the declared gap before its page number; done when a title as wide as its
      column wraps inside the column and no title touches a page number on any contents page.

## 2. Checks

- [x] 2.1 Read the contents' steps and gap in `tests/edition.py` and check them on the built PDF in
      `tests/test_contents.py`: the section step, the chapter's two steps, the part row's step and the gap
      before every page number; done when the test fails on the 1.0.11 spacing and passes on the new build.
- [x] 2.2 Rebuild the edition; done when the page count is within the ceiling, the compile gives no warning and
      `just --justfile publication/justfile check` passes on the lane's head.
- [x] 2.3 Record one Unreleased entry in `CHANGELOG.md`; done when the light gates pass.
