## Why

`v1.0.1` shipped the edition at `419cb62` on 2026-12-16. `dev` now carries 101 commits in 18 Changes since then: the
repository's publication moved to one peer and ETHOS to a GitHub pin; the layout rules, the page ledger and the
release recipes were made single-sourced; the whole-repository review of 2026-12-17 and its delta review were
answered in the manuscript, the exercises, the layout, the checks and the specifications; the practice code, the
figures and the prose were repaired; and the layout rules and the page ceiling were corrected. The owner said
「开始发布 1.0.2」 on 2026-12-19.

## What Changes

- `VERSION` becomes 1.0.2, `CHANGELOG.md` gives it a dated section, and `CITATION.cff` is written by the `citation`
  task.
- The release PDF built at this head with the release inputs the tag will give it is read, and `record-release`
  replaces the `[[release]]` entry with it, dropping the reviews read before this release's trees.
- The error-rate sample of this head's final text is drawn from the commit hash, read, judged under CY/T 266 and
  recorded; any error it counts is repaired with its kind before the release.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None: the edition's obligations are the ones the specifications already state, and the Changes since 1.0.1 carried
their own deltas; `skip_specs` records that.

## Impact

`VERSION`, `CHANGELOG.md`, `CITATION.cff` and `publication/acceptance/reviews.toml`, with any passage the sample's
errors belong to. The release itself follows `docs/publication-acceptance.md` ("Release") and is recorded by Git,
the tag and the forge.
