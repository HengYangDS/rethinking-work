## Why

`v1.0.0` shipped the edition at `113bc9a`. `dev` now carries 39 commits in three Changes: the seven exercise defects a
reader run found, the corrections the same run's remaining steps owed readers, and the tool passages anchored to the
stable releases the host ran on 2026-12-14. The owner placed the corrections in 1.0.1 (O310, O311) and on 2026-12-15
asked for it to be released (「发布 1.0.1」).

## What Changes

- `VERSION` becomes 1.0.1, `CHANGELOG.md` gives it a dated section, and `CITATION.cff` is written by the `citation`
  task.
- The release PDF built at this head with the release inputs the tag will give it is read, and `record-release`
  replaces the `[[release]]` entry with it, dropping the reviews read before this release's trees.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None: the edition's obligations are the ones the specifications already state, and the `reader-exercises` requirement
this round serves landed with its own Change (`2026-12-14-exercise-run-fixes`); `skip_specs` records that.

## Impact

`VERSION`, `CHANGELOG.md`, `CITATION.cff` and `publication/acceptance/reviews.toml`. The book, the exercises and the
reader notes change on no path: their tree is the one the recorded reviews cover, and no text changes after them. The
release itself follows `docs/publication-acceptance.md` ("Release") and is recorded by Git, the tag and the forges.
