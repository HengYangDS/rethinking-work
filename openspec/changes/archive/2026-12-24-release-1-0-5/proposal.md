# Release 1.0.5

## Why

`v1.0.4` shipped the edition at `31c1ed35` on 2026-12-23. `dev` has carried five Changes since then:
`rebind-ethos-0-2-0` (the repository runs ETHOS 0.2.0), `test-speed` (the tests take about a fifth less
time on the maintainer's machine), `test-guard` and `test-gate-default` (the proof's test gate takes
ETHOS's default hang guard of 600 seconds) and `positive-contracts` (four tests state their contracts
as equalities and `AGENTS.md` names ETHOS's status output and guidance). The owner asked 「发 1.0.5」
on 2026-12-24.

## What Changes

- `VERSION` becomes 1.0.5, `CHANGELOG.md` gives it a dated `[1.0.5]` section and `CITATION.cff` is
  written with the `citation` task.
- The release PDF built at this head with the release inputs is read by the owner and recorded by
  `record-release` with its SHA-256.
- The 1.0.5 edition archive carries that PDF and the exercises of this head.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None: the Changes since 1.0.4 kept the requirements aligned; `skip_specs` records that.

## Impact

`VERSION`, `CHANGELOG.md`, `CITATION.cff` and `publication/acceptance/reviews.toml`. The release
follows `docs/publication-acceptance.md` ("Release") and is recorded by Git, the tag and the forge.
