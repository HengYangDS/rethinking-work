# Tasks: closing and contents

Scope: `book/parts/closing.typ`, `publication/layout/front.typ`, `tests/edition.py`,
`tests/test_publication.py`, the flagged `book/parts/*.typ` files, `publication/acceptance/reviews.toml`
and the Unreleased entry of `CHANGELOG.md`. Landing, publication and the lane's retirement follow the
archive as workflow.

## 1. Inventory and decisions

- [x] 1.1 Record the whole-book comparison of opening first sentences and closing kinds in
      `build/evidence/closing-and-contents/kinds.md`: all 31 chapters and 4 practices in reading order, each
      with its opening kind and closing kind; done when every rule of `book-chinese-prose` is judged and
      every chapter the comparison flags is named.
- [x] 1.2 Delete the third paragraph of the 结语 in `book/parts/closing.typ` (「书分六部，各答一问。…」);
      done when the 结语 reads on from its second paragraph to the four principles and nothing else in the
      file changes.
- [x] 1.3 Raise the contents to section level in `publication/layout/front.typ`: each chapter's level-2
      headings under its entry, indented, with their pages, linked; done when the built contents lists them
      in reading order and measures about 2–3 pages.
- [x] 1.4 State the contents' contract in `tests/edition.py` and `tests/test_publication.py`: the entries on
      the contents pages, in reading order, are the preface opener, then each chapter's entry and its
      sections' entries, each linking to the page it names; done when the tests pass on the rebuilt edition.

## 2. Edits

- [x] 2.1 Rewrite the opening or closing paragraph of each chapter the comparison flags; done when no kind
      is used in two consecutive chapters and no more than a third of the chapters close on a restatement or
      a maxim.
- [x] 2.2 Rebuild the edition and record the ledger and diagnostics under `build/evidence/closing-and-contents/`;
      done when the page count is at or below 256 and no layout rule reports.

## 3. Measure and check

- [ ] 3.1 `just --justfile publication/justfile check` passes on the lane's head.
- [x] 3.2 The whole-book cold read in 30-page parts after the last edit: every A and B finding fixed, every
      point settled in `design.md`, and a fresh reader reads the changed passages.
- [ ] 3.3 One independent review (ocr) of the whole change; every point answered in `design.md`; the
      `[[commands]]` and `[[reading]]` entries recorded in `publication/acceptance/reviews.toml`.
- [x] 3.4 Record the change under Unreleased in `CHANGELOG.md`; done when the light gates pass.
