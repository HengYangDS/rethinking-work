## Why

Five layout rules are written twice: `tests/test_layout.py` holds the edition to them, and the page report
(`publication/diagnostics/page-diagnostics.py`) applies them to a PDF already built, so that an editor sees before a
layout run whether the run will pass. The two copies read the same facts through two copies of the Typst queries and
the layout's declarations, and they had begun to drift: the report skips a page that a `<page-turn>` label ends,
where the test does not, and the two find a page's foot in different ways. When one copy changes and the other does
not, the report passes a candidate that the queued test then fails, or the reverse, and nothing notices.

## What Changes

- The page diagnostics module becomes `publication/diagnostics/page_diagnostics.py`, a name Python can import. It
  holds each of the five rules once, as a function that returns what breaks the rule, with the document facts and the
  declarations they read; the report prints those functions' results in its existing lines.
- `tests/test_layout.py` calls the same functions on its own build and asserts that each returns nothing;
  `tests/edition.py` evaluates the module's facts and declarations with its own instead of holding copies.
- The report's `<page-turn>` filter goes: no source sets that label, so it filtered nothing. A page's foot is found in
  one way, the report's, which on the 200-page edition finds the same foot as the test's on every page.
- The tests import the module by its package path, `publication.diagnostics.page_diagnostics`, from the repository
  root that pytest's `pythonpath` declares, so a type checker resolves it with no setting of its own; the
  standard-library test holds `publication/` to the same imports as the tests.
- The portability test reads tracked files only, since an imported module's bytecode, an ignored file, holds the
  host's path; the helper that lists them moves into `tests/edition.py`.
- Not changed: what any rule checks, its thresholds, the report's output, the book.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `layout`: the page report and the layout test apply one written copy of each rule they share.

## Impact

`publication/diagnostics/page_diagnostics.py` (renamed), `tests/test_layout.py`, `tests/edition.py`,
`tests/test_diagnostics.py`, `tests/test_standard_library.py`, `tests/test_publication.py`,
`tests/test_front_door.py`, `publication/justfile`,
`.config/checks/pytest/pytest.toml`, `.config/checks/coverage/coverage.toml`, `publication/README.md`,
`tests/README.md` and `CHANGELOG.md`.
