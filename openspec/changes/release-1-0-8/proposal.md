# Release 1.0.8

## Why

`v1.0.7` shipped the edition at `e3786ec` on 2026-12-26. `dev` has carried two Changes since then:
`rebind-ethos-0-3-0-beta-1` (the repository pins ETHOS 0.3.0-beta.1 and its toolchain; no command,
book content or model pin changes) and `deai-chapters-2` (chapters 9, 14 to 19 and 21 rewritten in
every paragraph, and the layout fix that keeps the edition at 212 pages). The owner answered 「发」
on 2026-12-27 to the question whether to release 1.0.8.

## What Changes

- `VERSION` becomes 1.0.8, `CHANGELOG.md` gives it a dated `[1.0.8]` section and `CITATION.cff` is
  written with the `citation` task.
- The error-rate sample of this head's final text, since the book text changed in eight chapters
  after the 1.0.7 sample, reads at least 100,000 consecutive layout characters; errors it finds are
  corrected.
- The release PDF built at this head with the release inputs is read and recorded by
  `record-release` with its SHA-256.
- The 1.0.8 edition archive carries that PDF and the exercises of this head.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None: the Changes since 1.0.7 kept the requirements aligned; `skip_specs` records that.

## Impact

`VERSION`, `CHANGELOG.md`, `CITATION.cff`, `publication/acceptance/reviews.toml` and the passages an
error the sample finds lies in. The release follows `docs/publication-acceptance.md` ("Release") and
is recorded by Git, the tag and the forge.
