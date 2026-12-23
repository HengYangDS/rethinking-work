# Release 1.0.4

## Why

`v1.0.3` shipped the edition at `3260c505` on 2026-12-21. `dev` has carried three Changes since then:
`r65-screen-surface` (the four scripts render their results and refusals through two presentation
modules, with `--json` as a sibling rendering), `rebind-ethos-beta-18` (the repository runs on ETHOS
0.2.0-beta.18 and declares `[screen] modules`) and two fixes recorded under Unreleased
(`page-range-refusal`, `reader-environment-python-vars`). The owner asked 「发版 1.0.4」 on
2026-12-23.

## What Changes

- `VERSION` becomes 1.0.4, `CHANGELOG.md` gives it a dated `[1.0.4]` section and `CITATION.cff` is
  written with the `citation` task.
- The release PDF built at this head with the release inputs is read by the owner and recorded by
  `record-release` with its SHA-256.
- The 1.0.4 edition archive carries that PDF and the exercises of this head.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None: the Changes since 1.0.3 kept the requirements aligned; `skip_specs` records that.

## Impact

`VERSION`, `CHANGELOG.md`, `CITATION.cff` and `publication/acceptance/reviews.toml`. The release
follows `docs/publication-acceptance.md` ("Release") and is recorded by Git, the tag and the forge.
