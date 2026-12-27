# Release 1.0.9

## Why

`v1.0.8` shipped the edition at `e09f86c` on 2026-12-27. `dev` has carried one Change since then:
`deai-chapters-3` (chapters 22 to 26, 28, 29 and 31 rewritten in every paragraph, the layout trim
that keeps two notes whole and the edition at 212 pages, and the reviews recorded over its book
tree). The owner said 「发 1.0.9」 on 2026-12-27.

## What Changes

- `VERSION` becomes 1.0.9, `CHANGELOG.md` gives it a dated `[1.0.9]` section and `CITATION.cff` is
  written with the `citation` task.
- The error-rate sample of this head's final text, since the book text changed in eight chapters
  after the 1.0.8 sample, reads at least 100,000 consecutive layout characters; errors it finds are
  corrected.
- The release PDF built at this head with the release inputs is read and recorded by
  `record-release` with its SHA-256.
- The 1.0.9 edition archive carries that PDF and the exercises of this head.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None: the Change since 1.0.8 kept the requirements aligned; `skip_specs` records that.

## Impact

`VERSION`, `CHANGELOG.md`, `CITATION.cff`, `publication/acceptance/reviews.toml` and the passages an
error the sample finds lies in. The release follows `docs/publication-acceptance.md` ("Release") and
is recorded by Git, the tag and the forge.
