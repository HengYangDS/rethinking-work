## Why

`openspec/changes/bind-ethos-beta-15-and-declare-cc-by/` landed on `dev` as `84ae50b`. Its `Unreleased` entry says
the repository's ETHOS pin moved with that Change. It did not: the citation-file Change bound
`.config/mise/config.toml` and the lock to 0.2.0-beta.15 first (`e0b94f3`, 2026-12-13 11:17), and when the bind
Change rebased onto that history its identical declaration row merged without a change. What the bind Change
landed is the `linux-arm64` row each declared tool's lock entry lacked, the SPDX identifier `CC-BY-4.0` in
`pyproject.toml`, and the entry itself. The entry is corrected here so the record names who moved the pin.

## What Changes

- `CHANGELOG.md`'s `Unreleased` entry for that Change states what it landed and names the citation-file Change
  as the one that bound 0.2.0-beta.15.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None.

## Impact

Files: `CHANGELOG.md`, and this Change. No source, supply, lock, book or publication file changes; no pin moves.
