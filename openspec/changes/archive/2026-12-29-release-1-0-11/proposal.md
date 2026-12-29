# Release 1.0.11

## Why

`v1.0.10` shipped the edition at `61e181b` (rewritten as `13728896` by the identity repair) on 2026-12-28.
`dev` has carried two Changes since then: `rebind-ethos-0-3-0-beta-3` (the repository pins ETHOS
0.3.0-beta.3; no command, book content or model pin changes) and `closing-and-contents` (the 结语 no
longer restates the six parts, the contents lists each chapter's level-2 sections under its entry in two
columns, six openings and one closing are rewritten, the whole-book cold read's findings are fixed; the
edition is 217 pages), both with their reviews recorded over their book trees. The owner said 「可以发布」
on 2026-12-29.

## What Changes

- `VERSION` becomes 1.0.11, `CHANGELOG.md` gives it a dated `[1.0.11]` section moving the Unreleased
  entries under it, and `CITATION.cff` is written with the `citation` task. The
  `rebind-ethos-0-3-0-beta-3` line sits under `[1.0.11]` and the `[1.0.9]` section's pin line returns to
  the 0.3.0-beta.2 the 1.0.9 edition shipped.
- The error-rate sample of this head's final text reads at least 100,000 consecutive layout characters;
  errors it finds are corrected.
- The release PDF built at this head with the release inputs is read and recorded by `record-release`
  with its SHA-256.
- The 1.0.11 edition archive carries that PDF and the exercises of this head.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None: the Changes since 1.0.10 kept the requirements aligned; `skip_specs` records that.

## Impact

`VERSION`, `CHANGELOG.md`, `CITATION.cff`, `publication/acceptance/reviews.toml` and the passages an error
the sample finds lies in. The release follows `docs/publication-acceptance.md` ("Release") and is recorded
by Git, the tag and the forge.
