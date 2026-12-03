# Tasks

Scope: the open body faces of O246 and what they require of the supply, the notices and the layout. New scope enters as
a task here before it is worked.

## 1. Faces and supply

- [x] 1.1 `style.typ` declares Noto Serif CJK SC and Charis; done when the edition builds without a warning within its
      page ceiling and `pdffonts` lists only declared faces.
- [x] 1.2 The supply names both archives and `ci-supply` takes every archive it names; done when `mise run ci-supply`
      reports every archive's faces present on this host and each listed face is found once in its archive.
- [x] 1.3 The rights notice, `publication/README.md` and the changelog follow; done when
      `just --justfile publication/justfile format-check` and `openspec validate open-body-faces --strict` pass.

## 2. Layout

- [x] 2.1 The two faults the new faces open are cleared; done when `tests/test_layout.py` passes in a ticket.
- [x] 2.2 Every page is looked at in the new faces; done when each page has been read for a fault of its face and each
      fault found is fixed or recorded in the design.
- [x] 2.3 The book edit is reviewed; done when its commands review and reading are recorded in `reviews.toml`.

## 3. Verification

- [x] 3.1 One independent review of the whole change is answered in code or in the design; done before the archive.

The full proof runs once, on the archive head, as the landing procedure orders.
