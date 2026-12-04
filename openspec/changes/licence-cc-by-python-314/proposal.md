## Why

The owner decided (2026-12-04, O265 and O266) to relicense the repository under CC BY 4.0. The existing MIT
licence, in force for all 0.2.x editions, stays attached to those released editions; from this change onward the
grant is CC BY 4.0. The owner's reasoning: the repository's sole product is a book, and CC BY 4.0 is the licence a
book reader recognises; the exercises and scripts are inseparable from the book and work best under a single
licence.

The owner asked in the same breath for Python 3.14 and the current stable tools. Python 3.14 changes the Python
line the book's printed commands name, and `docs/publication-acceptance.md` lands a head that changes `book/`,
`publication/notes/` or that line only with a commands review of its trees and line and, for `book/`, a reading of
each changed passage; `tests/test_acceptance.py` fails a head without them. The next edition's rebuild produces
exactly those reviews once, after its text revisions, so the Python line, the printed edition notes in
`book/front-matter.typ` and `book/back-matter.typ` and the archive note in `publication/notes/` move with that
rebuild. This change carries the licence and the tool releases that alter none of those trees, and the recorded
reviews continue to cover its head.

## What Changes

- `LICENSE` holds the CC BY 4.0 legal text (the official Creative Commons plain-text release; sha256
  `9ba9550ad48438d0836ddab3da480b3b69ffa0aac7b7878b5a0039e7ab429411`). `.gitattributes` marks it
  `linguist-vendored`, so its bytes stay those of the release.
- `pyproject.toml` declares `license = "LicenseRef-CC-BY-4.0"`, the ETHOS paradigm's `LicenseRef-` path. The SPDX
  identifier replaces it after ETHOS ships its licence-agnostic check.
- `README.md` names CC BY 4.0 in the Chinese and English licence statements, records that 0.2.x editions remain
  under MIT, names the licence holder, and names the CC BY 4.0 text among the package's contents in the download
  journey.
- `publication/rights/third-party-notices.md` and `publication/rights/neat-book-notice.md` reference CC BY 4.0
  for this repository; third-party notices keep their own licences unchanged.
- `.config/mise/config.toml` and `.config/mise/mise.lock` pin Node 26.14.0, prettier 3.10.2, uv 0.13.12 and
  ETHOS 0.2.0-beta.13 (commit `7e1985278`, tag `v0.2.0-beta.13`). Typst stays 0.15.1, already current.
- The Python line stays `3.12` (`requires-python` stays `>=3.12,<3.13`), and `uv.lock` does not move.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None.

## Impact

Files: `LICENSE`, `.gitattributes`, `pyproject.toml`, `.config/mise/config.toml`, `.config/mise/mise.lock`,
`.config/mise/locks/npm-prettier/` (3.10.1 entries replaced by 3.10.2), `README.md`,
`publication/rights/third-party-notices.md`, `publication/rights/neat-book-notice.md`, `CHANGELOG.md`, and this
Change. No spec changes. `book/`, `exercises/`, `publication/notes/`, `publication/acceptance/reviews.toml` and
the Python line are untouched.
