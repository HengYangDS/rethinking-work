# Tasks: reading experience

Scope: `book/front-matter.typ`, `book/manuscript.typ`, `book/parts/*.typ`, `book/index.typ`,
`publication/layout/style.typ`, `tests/edition.py`, `tests/test_publication.py`,
`publication/acceptance/reviews.toml`, `CHANGELOG.md`. Landing, publication and
the lane's retirement follow the archive as workflow.

## 1. Inventory and decisions

- [x] 1.1 Inventory the wayfinding apparatus on the built PDF at `5cbe5f5`: each part page and what it holds; the
      four reading paths and their lines; the running head rule; the 上手 marks and index keys; the free lines on
      each chapter's last page; the reader figure captions. Done when the readings are saved under
      `build/evidence/reading-experience/` and every item in `design.md` is confirmed, corrected or dropped there.
- [x] 1.2 Record the settled wordings for the part maps, the paths and the index task words in `design.md`.
      Done when every one quotes the book's own words and its source.

## 2. Edits

- [x] 2.1 Part maps: each part page's `map` lists its chapters and their questions using the existing parameter.
- [x] 2.2 Reading paths: each path names its reader and its parts on one line after the contents.
- [x] 2.3 Running head: a page names its section after the chapter where a section runs on it.
- [x] 2.4 Index: the 上手 entries carry the task word beside the chapter, with their keys.
- [x] 2.5 Chapter endings: fold any chapter that ends on a sliver page, keeping the edition at or below 256 pages.
- [x] 2.6 Figures: every reader figure caption uses the one form.

## 3. Measure and check

- [ ] 3.1 Ledger before and after under `build/evidence/reading-experience/`, and `just --justfile
publication/justfile check` passes on the lane's head.
- [ ] 3.2 One reader of the changed passages and one independent ocr review; every point answered in `design.md`
      and recorded in `publication/acceptance/reviews.toml`.
- [ ] 3.3 Unreleased entry in `CHANGELOG.md`; light gates pass.
