# Let the test gate take ETHOS's default hang guard

## Why

The proof's test gate `source-behavior` declares its own `timeout_seconds`: a hang guard, not an acceptance limit. It
was 180 seconds, raised to 300 on 2026-12-23 when two slow hosted runs reached it and passed on another attempt. The
hosted verification step that includes the gate took 188 seconds on 2026-12-23 and 165 on 2026-12-24, so 300 is about
half again the observed time. ETHOS's default for a gate without a value of its own, `timeout.gate_seconds`, is 600
seconds (`src/ethos/contracts/paradigm/paradigm.toml` in ETHOS 0.2.0). The repository value is below that default and
must be raised whenever the tests or the hosted runners slow down; letting the default apply gives about four times the
observed step time and still ends a hung run well inside the job's 45-minute limit.

## What Changes

- `.ethos/profile.toml` removes `timeout_seconds` from the `source-behavior` gate, and its comment says why.
- `CHANGELOG.md` records the default guard in place of the 300-second entry under Unreleased.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. No requirement names the guard; `.openspec.yaml` sets `skip_specs: true`.

## Impact

`.ethos/profile.toml` and `CHANGELOG.md`. The gates that declare their own guards keep them, and the tests and their
own limits stay as they are.
