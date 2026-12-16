## Context

The audit's report is kept in local evidence; this Change answers every point it made that the code and the history
confirm. Each point was checked before it was fixed: the ruler's lost cases from commits aac775f and aac6052 and the
archived Change `release-1-0-1`, which never names the ruler; the ledger from the layout's own `<part-opening>` and
`<colophon>` pages; the release PDF from the 1.0.1 archive read back from the forge.

## Goals / Non-Goals

The goal is that each confirmed point is fixed at its owner with the smallest change and, where it is logic, a test
that fails without the fix. Not in scope: the book's text and the exercises tree, which need a commands review the
owner has not asked for; the `[build-system]` table of `pyproject.toml`, which the audit could not show to be unused
and which `edition_inputs` and the citation task do not read either way.

## Decisions

- The ruler's cases return as they were in aac775f, with one left out: `test_replaces_the_previous_runs_queries`
  tests the four-line fix to `exercises/templates/eval/model_ruler.py`, and a change under `exercises/` needs a
  commands review of the new tree (`tests/test_acceptance.py`). That fix and its test wait for the next Change that
  changes the exercises; the stale queries it removes are a reader's own leftovers in their working folder, not a
  wrong score. The restored cases fail when the ruler's `.safe_mode` is removed (checked on 2026-12-16).
- A ledger row ends one page before the next of: a chapter mark, a part's title page, the colophon. The two pages are
  read from the labels the layout already sets, so the report needs no knowledge of the book's structure. The fixture
  gains one page of each kind's form at its end, and the ledger test expects it to count in no row.
- A baseline row that names another chapter than the build's row of that number is refused, since a comparison of two
  chapters reads as a change in pages.
- `pdf "" <tag date>` builds the release edition, inputs and all, the way the tag's checkout builds it, so the
  release reading reads the bytes that ship; the PDF does not depend on the commit when it is a release. `release-assets`
  compares the tag's PDF with the `[[release]]` entry's SHA-256 before the archive is built and stops on a mismatch,
  so a reading of another PDF cannot ship silently and no attachment is left. The date is checked as YYYY-MM-DD and
  quoted, so a malformed date is refused before the previous PDF is removed.
- `render` uses `edition_inputs` and empties its folder first, as `pdf` removes the previous PDF.
- Ruff checks line length (E5) at the repository's 100 columns, as ETHOS's gate does; no tracked file breaks it.

## Risks / Trade-offs

The release check depends on the `[[release]]` entry being recorded before `release-assets` runs, which release step
2 already orders. A release whose reading read a draft now stops at step 5 instead of shipping; that is the point.

## Migration

None. An editor's saved ledger baseline from before this Change counts part pages in the previous chapter; save a new
baseline once.

## Authority

The owner's instructions of 2026-12-16 to fix every confirmed finding; this Change grants no publication, release or
tag authority.
