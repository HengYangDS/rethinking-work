## Why

The whole-repository review of 2026-12-17 (Open Code Review, three models, at 0219016; merged in
`build/evidence/full-audit-20261217/ocr-summary.md`) left 390 live merged points. `manuscript-spec-fixes`,
`check-fixes-2` and `audit-residual-fixes` answered the manuscript points, the repo code, checks,
configuration, rights notices and docs that `next-change-scope.md` grouped, and a further 21 points. The
remaining live medium and low points outside the manuscript, the book layout and the specs another lane
reserves have not been answered one by one. The owner's goal of 2026-12-16 (O318) asks that every confirmed
point be fixed.

## What Changes

- Every remaining live point of the review in the files this Change owns is reproduced by a probe or a test
  on the current head and answered: a confirmed point is fixed at its owner with a test that fails on the
  old code, and a refuted point is recorded in `design.md` with the probe result.
- The test suite holds what its names, docstrings and `tests/README.md` say: the diagnostics fixture, the
  edition and publication helpers, the exercise, reference, publication, front-door, record, practice-pack,
  standard-library and diagnostics tests.
- The Vale rules name only the decided forms, and the words of the prose that hold one are declared
  exceptions held to the prose; the tests that held an absence state the whole result instead.
- The Vale rules and their cases read what their comments and the prose spec say; the coverage, Ruff,
  Prettier, Mise, CI and profile configuration is left at its owner or corrected where its comment or
  check does not hold.
- The `.agents` Skills, `docs/`, `README.md`, `CONTRIBUTING.md`, `SECURITY.md`, `AGENTS.md`, the publication
  README and the diagrams state the repository as it is.
- The specifications whose text differs from the check or the manuscript (`book-argument`, `chinese-prose`,
  `edition-delivery`, `edition-identity`, `source-verification`) are restated by this Change's deltas.
- `CHANGELOG.md` records the change under Unreleased.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `book-argument`, `chinese-prose`, `edition-delivery`, `edition-identity`, `source-verification`: the
  requirements whose statement differed from the check or the manuscript are restated.

## Impact

Tests, fixtures and test documentation under `tests/`; the diagnostics, acceptance-record and justfile
sources under `publication/`; `.config/` checks and configuration; the `.agents` Skills and contributor
documentation; `diagrams/`; the five specifications through this Change's deltas; `CHANGELOG.md`; and one
commands review in `publication/acceptance/reviews.toml`, since the exercise check file changes. The book's
text, the exercises and the layout are unchanged; one comment of `book/metadata.typ` is corrected, so the
merged `book/` tree also takes a reading.
