## Why

An audit of the whole repository at 6ee63dd by a reader that had not seen it found eight points, each checked
against the code and the history before this Change:

- The model ruler, the one exercise template that runs model-written SQL, has no test. Its seven cases moved to
  `tests/test_model_ruler.py` in the Change `repairs-1-0-1` and were then taken out, with a four-line fix, to ride the
  release Change; the release Change was archived without them. Removing the ruler's DuckDB safe mode now passes the
  whole proof.
- The page ledger ends a chapter one page before the next chapter, so a part's title page and the colophon count as
  the last page of the chapter before them: six of the edition's rows report a wrong last page and wrong free lines.
- `render` builds without the edition inputs, so the pages a reviewer reads name a draft that is not the candidate, and
  it leaves the images of pages a shorter build no longer has.
- No declared task builds the release edition before its tag, so the PDF of the release reading came from a script
  written by hand, and nothing checks that the tag ships the PDF that was read. (For 1.0.1 it did: the PDF inside the
  attached archive has the SHA-256 the `[[release]]` entry records, read on 2026-12-16.)
- A ledger baseline is matched by row number only, so after a chapter moves the report compares two chapters.
- `pdf` writes `inputs.json`, which nothing has read since the offline replay was retired; the README names a
  `mise run build` task that does not exist; a test helper takes two parameters that only ever take one value; the
  errata form's placeholder is an old version; and the comments of `plain-text` and `code-face` in `style.typ` sit away
  from the code they describe.

The repository's own ruff policy also ignored line length, which ETHOS's static gate checks at 100 columns, so a line
the local check passed failed the gate.

## What Changes

- `tests/test_model_ruler.py` returns with the ruler's seven cases, which fail when the ruler's safe mode is removed;
  the dead constants in `tests/test_exercises.py` go. The four-line fix for a previous run's queries changes
  `exercises/`, which needs a commands review, and is left out with its test (see the design).
- The ledger ends a chapter before the next chapter, part title page or colophon, and refuses a baseline whose row
  names another chapter.
- `render` builds with the edition inputs and starts from an empty folder.
- `pdf` takes an optional release date and builds the release edition with it; release step 2 uses it, and
  `release-assets` stops when the tag's PDF is not the one the `[[release]]` entry records.
- The unread `--deps` output, the nonexistent task, the single-use parameters and the stale placeholder go; the two
  comments move to their code; ruff checks line length.
- Not changed: the book, the exercises, what any layout rule checks.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `layout`: the page ledger counts no page that stands outside every chapter.
- `editorial-acceptance`: the release reading reads the PDF the tag ships.

## Impact

`publication/diagnostics/page_diagnostics.py`, `publication/justfile`, `publication/layout/style.typ` (comments only),
`docs/publication-acceptance.md`, `README.md`, `publication/README.md`, `tests/README.md`,
`.config/checks/ruff/ruff.toml`, `.github/ISSUE_TEMPLATE/errata.yml`, `tests/test_model_ruler.py` (restored),
`tests/test_exercises.py`, `tests/test_diagnostics.py`, `tests/test_pdf_tools.py`, `tests/test_standard_library.py`,
the diagnostics fixture and `CHANGELOG.md`.
