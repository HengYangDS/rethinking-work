# Rebind ETHOS to 0.2.0

## Why

The repository pins ETHOS 0.2.0-beta.18. ETHOS 0.2.0 was published on 23 December 2026 (tag object `6273f463`,
peeling to `4521849e`) as a stable release that upgrades from 0.2.0-beta.18. The version policy takes the latest
stable release over a prerelease.

An independent review that included `CHANGELOG.md` also found that the 1.0.4 entry on the page reports promises JSON in
every case, while `page_diagnostics.py` prints JSON only with `--json`.

`ethos lane project --check` reports `.github/workflows/verify.yml` as drifted from what ETHOS generates. It does so under
0.2.0-beta.18 as well, so the previous rebind left the drift unread.

## What Changes

- `.config/mise/config.toml` pins `"github:HengYangDS/ethos" = "0.2.0"`, and `.config/mise/mise.lock` is written again
  with native `mise lock`.
- `.github/workflows/verify.yml` is generated again by `ethos lane project`: the verification job uploads its evidence
  only when the run is not cancelled and the evidence file exists.
- `CHANGELOG.md` records the move under Unreleased / Changed, and its 1.0.4 entry on the page reports names both
  output forms.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. The book, its checks and its publication behave as before, so `.openspec.yaml` sets `skip_specs: true`.

## Impact

`.config/mise/config.toml`, `.config/mise/mise.lock`, `.github/workflows/verify.yml` and `CHANGELOG.md`, plus the repository family's runtime selection,
which every lane runs on. The 1.0.4 release, its tag and its page stay as published.
