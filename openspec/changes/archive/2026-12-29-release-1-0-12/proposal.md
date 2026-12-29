# Release 1.0.12

## Why

`v1.0.11` shipped the edition on 2026-12-29. `dev` has carried one Change since then: `contents-spacing`
(the two-column contents sets its entries apart by level: sections 3 pt apart, a chapter 6 pt above its
first section and 12 pt below the entry above it, a part's row 16 pt below the entry above it, every title
8 pt before its page number; chapter titles and pages at the declared contents size; part rows bold; the
column gutter 32 pt; the edition is 216 pages), archived with its checks over the layout and tests. The
owner said 「可以发布」 on 2026-12-29 at 20:43.

## What Changes

- `VERSION` becomes 1.0.12, `CHANGELOG.md` gives it a dated `[1.0.12]` section moving the Unreleased
  entry under it, and `CITATION.cff` is written with the `citation` task.
- The error-rate sample of this head's final text reads at least 100,000 consecutive layout characters;
  errors it finds are corrected.
- The release PDF built at this head with the release inputs is read and recorded by `record-release`
  with its SHA-256.
- The 1.0.12 edition archive carries that PDF and the exercises of this head.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None: `contents-spacing` carried its own layout requirement into the main specs; `skip_specs` records
that this release adds none.

## Impact

`VERSION`, `CHANGELOG.md`, `CITATION.cff`, `publication/acceptance/reviews.toml` and the passages an error
the sample finds lies in. The release follows `docs/publication-acceptance.md` ("Release") and is recorded
by Git, the tag and the forge.
