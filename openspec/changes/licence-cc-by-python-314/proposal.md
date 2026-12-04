## Why

The owner decided (2026-12-04 23:5x, O265 and O266) to relicense the repository under CC BY 4.0 and to upgrade the
Python line to 3.14. The existing MIT licence, in force for all 0.2.x editions, stays attached to those released
editions; from this change onward the grant is CC BY 4.0. The owner's reasoning: the repository's sole product is a
book, and CC BY 4.0 is the licence a book reader recognises; the exercises and scripts are inseparable from the book
and work best under a single licence.

Python 3.14 is the current stable release. The owner's global policy (AGENTS.md) requires repositories governed by
ETHOS to run on 3.14 only unless they also serve as ETHOS observers (this repository does not). The supply-chain
items (Node 26.14.0, Typst 0.15.1, prettier 3.10.2, uv 0.13.12) are upgraded to their current stable releases in
the same change.

## What Changes

- `LICENSE` holds the CC BY 4.0 legal text (from the official Creative Commons plain-text release; sha256
  `9ba9550ad48438d0836ddab3da480b3b69ffa0aac7b7878b5a0039e7ab429411`).
- `pyproject.toml` declares `license = "LicenseRef-CC-BY-4.0"` (the ETHOS paradigm's `LicenseRef-` path, which
  accepts any licence the repository's metadata names) and `requires-python = ">=3.14"`.
- `README.md` names CC BY 4.0 in the Chinese and English licence sentences, notes that 0.2.x editions remain under
  MIT.
- `book/front-matter.typ` and `book/back-matter.typ` name CC BY 4.0 in the edition note.
- `publication/rights/third-party-notices.md` and `publication/rights/neat-book-notice.md` reference CC BY 4.0 for
  this repository; third-party notices keep their own licences unchanged.
- `publication/notes/archive-start.zh.txt` names CC BY 4.0 in the archive note.
- `.config/mise/config.toml` and `.config/mise/mise.lock` pin Python 3.14.10, Node 26.14.0, Typst 0.15.1,
  prettier 3.10.2, uv 0.13.12 and ETHOS 0.2.0-beta.13. The ETHOS move is required: beta.12 fixes the Python
  module floor at 3.12 and refuses `>=3.14`; beta.13 takes the version the repository declares (commit
  `7e1985278`, tagged `v0.2.0-beta.13`, release assets published).
- `uv.lock` re-resolves dependencies under Python 3.14 (coverage 7.17.5 → 7.18.0; other packages unchanged).
- `publication/acceptance/reviews.toml` updates the declared Python line to 3.14.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None.

## Impact

Files: `LICENSE`, `pyproject.toml`, `uv.lock`, `.config/mise/config.toml`, `.config/mise/mise.lock`,
`.config/mise/locks/npm-prettier/` (old 3.10.1 entries removed, new 3.10.2 entries added), `README.md`,
`book/front-matter.typ`, `book/back-matter.typ`, `publication/acceptance/reviews.toml`,
`publication/notes/archive-start.zh.txt`, `publication/rights/third-party-notices.md`,
`publication/rights/neat-book-notice.md`. No spec changes. The edition's page count and content are unchanged.
