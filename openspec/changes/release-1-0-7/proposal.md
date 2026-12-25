# Release 1.0.7

## Why

`v1.0.6` shipped the edition at `9ce5b5d` on 2026-12-25. `dev` has carried four Changes since then:
`deai-prose` (the `book-chinese-prose` Skill's rules), `pilot-chapters` (chapters 3, 11 and 30
rewritten), `deai-chapters-1` (chapters 10, 12, 13, 20 and 27 rewritten) and `reading-experience`
(part maps, section names in the running head, the 上手 index entry; 212 pages). The owner asked
「发布 1.0.7」 on 2026-12-26.

## What Changes

- `VERSION` becomes 1.0.7, `CHANGELOG.md` gives it a dated `[1.0.7]` section and `CITATION.cff` is
  written with the `citation` task.
- The error-rate sample of this head's final text, since the book text changed after the 1.0.2 sample,
  reads at least 100,000 consecutive layout characters; errors it finds are corrected.
- The release PDF built at this head with the release inputs is read by the owner and recorded by
  `record-release` with its SHA-256.
- The 1.0.7 edition archive carries that PDF and the exercises of this head.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None: the Changes since 1.0.6 kept the requirements aligned; `skip_specs` records that.

## Impact

`VERSION`, `CHANGELOG.md`, `CITATION.cff`, `publication/acceptance/reviews.toml` and the passages an
error the sample finds lies in. The release follows `docs/publication-acceptance.md` ("Release") and
is recorded by Git, the tag and the forge.
