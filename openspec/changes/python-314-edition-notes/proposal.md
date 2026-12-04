## Why

The owner decided on 2026-12-04, in the instruction that also moved the licence, that this repository's Python
line becomes 3.14 and its supply chain the current stable releases. The licence Change landed the licence and the
tool pins but kept the Python line at 3.12 and left the printed edition notes saying MIT, because
`docs/publication-acceptance.md` lands a head that changes `book/`, `publication/notes/` or the Python line its
commands name only with a commands review of its trees and line and, for `book/`, a reading of every changed
passage; `tests/test_acceptance.py` fails a head without them. This Change carries exactly those pieces, so that
the printed text of the next edition matches the repository's licence and the line its commands run on.

## What Changes

- Breaking: `.config/mise/config.toml` pins `python = "3.14"` and `.config/mise/mise.lock` records that release for
  both platforms; `pyproject.toml` declares `requires-python = ">=3.14,<3.15"` and `uv.lock` resolves for it.
  Nothing in the repository runs on 3.12 afterwards.
- `book/front-matter.typ`'s edition note and `book/back-matter.typ`'s pack description name CC BY 4.0, and
  `publication/notes/archive-start.zh.txt` names it in its `LICENSE` line.
- `publication/acceptance/reviews.toml` gains a commands review of this head's `book/`, `exercises/` and
  `publication/notes/` trees and its Python 3.14 line, against the run records of the last signed release, and a
  reading of the changed `book/` passages by readers who did not write them.
- `CHANGELOG.md` records the change under Unreleased.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. The acceptance obligations this Change satisfies are already stated in `editorial-acceptance`.

## Impact

Files: `.config/mise/config.toml`, `.config/mise/mise.lock`, `pyproject.toml`, `uv.lock`, `book/front-matter.typ`,
`book/back-matter.typ`, `publication/notes/archive-start.zh.txt`, `publication/acceptance/reviews.toml`,
`CHANGELOG.md`, and this Change. `VERSION` and `book/metadata.typ` keep the edition identity: this Change neither
builds nor releases an edition, and it does not revise the book's argument.
