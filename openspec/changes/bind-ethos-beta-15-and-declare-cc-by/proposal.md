## Why

ETHOS 0.2.0-beta.15 was tagged `v0.2.0-beta.15` on 2026-12-13 at 10:57 CST and published at 02:51 UTC. It
carries the licence-agnostic check that the 2026-12-04 licence Change waited for: `LICENSE` and the paradigm
then accepted a grant only when `pyproject.toml` named it with a `LicenseRef-` identifier, so that Change
declared `LicenseRef-CC-BY-4.0` and recorded that the declaration moves to the SPDX identifier `CC-BY-4.0` in a
follow-up change once ETHOS stops restricting the licence's kind. 0.2.0-beta.15 stops restricting it, and reads
one declared SPDX expression.

The repository adopts each ETHOS release as its supply (D5 of the 2026-12-01 plan). Of beta.15's three breaking
changes, two meet nothing here: `CONTRIBUTING.md` passes no `--tag` to `ethos land --release` (the string does
not occur), and no file reads `governance_context.agent_guidance.sources[].sections` (the guidance is read by
path, as `AGENTS.md` says). The docs registry's dropped `unindexed_plans` field is not present either.

## What Changes

- `.config/mise/config.toml` declares ETHOS 0.2.0-beta.15 in place of 0.2.0-beta.14, and native `mise lock`
  holds it for the same three platforms.
- `pyproject.toml` declares `license = "CC-BY-4.0"` in place of `"LicenseRef-CC-BY-4.0"` — the SPDX identifier
  the 2026-12-04 Change said would replace the `LicenseRef-` form.
- `CHANGELOG.md` records both moves under `Unreleased`.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None.

## Impact

Files: `.config/mise/config.toml`, `.config/mise/mise.lock`, `pyproject.toml`, `CHANGELOG.md`, and this Change.
No spec changes (`skip_specs`); no book, publication, supply or test file is touched, and no edition is built or
released.
