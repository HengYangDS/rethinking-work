# Release 1.0.10

## Why

`v1.0.9` shipped the edition at `46e406f` on 2026-12-27. `dev` has carried two Changes since then:
`deai-chapters-4` (chapters 1, 2 and 4 to 8 rewritten in every paragraph; the edition stays at 212
pages) and `deai-chapters-5` (the four practice chapters and the closing rewritten in every paragraph;
the edition is 213 pages, one more than 212 because 协作的练习 runs to a sixth page), both with their
reviews recorded over their book trees. The owner said 「发布 1.0.10」 on 2026-12-28.

## What Changes

- `VERSION` becomes 1.0.10, `CHANGELOG.md` gives it a dated `[1.0.10]` section and `CITATION.cff` is
  written with the `citation` task.
- The error-rate sample of this head's final text, since the book text changed in twelve chapters
  after the 1.0.9 sample, reads at least 100,000 consecutive layout characters; errors it finds are
  corrected.
- The release PDF built at this head with the release inputs is read and recorded by
  `record-release` with its SHA-256.
- The 1.0.10 edition archive carries that PDF and the exercises of this head.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None: the Changes since 1.0.9 kept the requirements aligned; `skip_specs` records that.

## Impact

`VERSION`, `CHANGELOG.md`, `CITATION.cff`, `publication/acceptance/reviews.toml` and the passages an
error the sample finds lies in. The release follows `docs/publication-acceptance.md` ("Release") and
is recorded by Git, the tag and the forge.
