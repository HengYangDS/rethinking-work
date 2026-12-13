## 1. The Change validates

- [x] 1.1 The OpenSpec validation passes with `skip_specs` declared and no capability named; evidence:
      `ethos status --json` reports `pass` with no gap owned by this Change on `231053e`.

## 2. The review's points

- [x] 2.1 `exercises/README.md` names whom its duties bind in **Applies to**, states the model exception once, and
      keeps the case composition in its term; evidence: `exercises/README.md`.
- [x] 2.2 `diagrams/README.md` uses `alternative text` in both places and carries the caption duty in the body;
      evidence: `diagrams/README.md`.
- [x] 2.3 `publication/README.md`'s **Supply** term matches its Supply section, the list names `diagnostics/`, and
      the contents' numbering is stated beside `front.typ`; evidence: `publication/README.md`.
- [x] 2.4 `book/README.md`'s terms separate a part from the `parts/` folder and state no presentation fact;
      evidence: `book/README.md`.

## 3. The record and the checks

- [x] 3.1 A reader who did not write the change reads the repaired passages and verifies them; evidence: its
      verdict of eight settled and none declined, then the `[[commands]]` and `[[reading]]` entries in
      `publication/acceptance/reviews.toml` read `2026-12-13T21:19:04+08:00`.
- [x] 3.2 On the head, `just --justfile publication/justfile format-check` passes, every changed link resolves, and
      `just --justfile publication/justfile exercises` passes; evidence: format-check reports no issue, 63 relative
      links resolve, and the exercises recipe ran 28 tests with `OK` on `231053e`.
