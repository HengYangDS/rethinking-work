# Release 1.0.6

## Why

`v1.0.5` shipped the edition at `be7cb2b` on 2026-12-24. `dev` has carried one Change since then:
`skill-ethos-version` (the `book-delivery` Skill names the pinned ETHOS 0.2.0 in place of
0.2.0-beta.15, and its package digest follows). The owner asked 「发 1.0.6」 on 2026-12-25.

## What Changes

- `VERSION` becomes 1.0.6, `CHANGELOG.md` gives it a dated `[1.0.6]` section and `CITATION.cff` is
  written with the `citation` task.
- The release PDF built at this head with the release inputs is read by the owner and recorded by
  `record-release` with its SHA-256.
- The 1.0.6 edition archive carries that PDF and the exercises of this head.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None: the Change since 1.0.5 kept the requirements aligned; `skip_specs` records that.

## Impact

`VERSION`, `CHANGELOG.md`, `CITATION.cff` and `publication/acceptance/reviews.toml`. The release
follows `docs/publication-acceptance.md` ("Release") and is recorded by Git, the tag and the forge.
