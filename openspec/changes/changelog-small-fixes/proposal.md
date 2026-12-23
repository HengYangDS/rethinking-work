# Record the two 2026-12-23 fixes under Unreleased in CHANGELOG.md

## Why

Changes `page-range-refusal` and `reader-environment-python-vars` were archived and published to
`dev` without an entry in `CHANGELOG.md`. The repository's convention records every change awaiting a
release under Unreleased and cites the archived Change at its archive path.

## What Changes

- `CHANGELOG.md` gains a `### Fixed` subsection under `## [Unreleased]` with one entry for each
  archived Change: the page report refusal for a page outside the PDF, and the practice-pack reader
  environment without inherited `PYTHON*` variables.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None: no behaviour changes; `.openspec.yaml` sets `skip_specs: true`.

## Impact

`CHANGELOG.md` only.
