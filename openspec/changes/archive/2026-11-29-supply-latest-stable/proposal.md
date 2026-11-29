## Why

On 2026-11-29 the owner decided that the supply chain of ETHOS and of every repository it governs moves to the latest
stable releases, each repository in its own Change, with Python not going to 3.15. Six Mise pins (Python among them)
and two packages in `uv.lock` have newer stable releases past the repository's 24-hour release age.

## What Changes

- DuckDB 2.0.0 → 2.0.1, oasdiff 1.39.0 → 1.41.0, Vale 3.28.1 → 3.29.0 and uv 0.13.9 → 0.13.10 in the Mise
  configuration and its lock; coverage 7.17.3 → 7.17.5 and packaging 26.3 → 26.4 in `uv.lock`. The tool map in the
  book's appendix names oasdiff 1.41 with them.
- The CUE pin is removed: no command of this repository runs it, and ETHOS compiles the CI source with its own CUE
  (design decision 2).
- Python stays on 3.12 for now: ETHOS 0.2.0-beta.12's repository paradigm requires `requires-python` to declare the
  lower bound 3.12, so a move to 3.14 waits for an ETHOS release that allows it (design decision 1).
- The ETHOS pin and what its model generates, the GitHub Actions pins among it, stay until a new ETHOS release is
  bound; Mise (2026.11.14), Node, Typst, Just, Prettier, ast-grep, the eleven Typst packages and the Noto CJK release
  are already at their latest stable releases.
- Record the moves under Changed in the Changelog's Unreleased section.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. The checks and the publication behave as before on the new versions, so `.openspec.yaml` sets
`skip_specs: true`.

## Impact

`.config/mise/config.toml`, `.config/mise/mise.lock`, `uv.lock`, `CHANGELOG.md` and one cell of the tool map in
`book/back-matter.typ`. The book's tree changes, so the head needs a new commands review and reading (design decision
3).
