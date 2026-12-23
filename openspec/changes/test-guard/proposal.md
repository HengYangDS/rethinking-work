# Raise the test gate's hang guard to 300 seconds

## Why

The proof's test gate `source-behavior` ends at 180 seconds. The figure was set when the tests took 26 to 29 seconds on
the maintainer's machine; they now take about 60. Of the 11 hosted runs that reached a runner from 2026-12-21 until the
Change `test-speed` landed, two ended at the guard (`020e9c47`, first attempt; `364cd1a5`, second
attempt), and both commits passed on another attempt. `test-speed` shortened the local run, but the one hosted run since then took as long as the earlier ones for
the speed of its runner. The owner chose this guard on 2026-12-23.

The changelog's entry on `test-speed` also gives its gain without saying that it was measured on one machine.

## What Changes

- `.ethos/profile.toml` sets the gate's `timeout_seconds` to 300, and its comment gives the reason.
- `CHANGELOG.md` records the guard and limits the entry on the tests' time to the maintainer's machine.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. No requirement names the guard; `.openspec.yaml` sets `skip_specs: true`.

## Impact

`.ethos/profile.toml` and `CHANGELOG.md`. The tests, their own one-minute limits and the job's limit stay as they are.
