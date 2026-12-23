# Shorten the publication tests without dropping a check

## Why

The proof's test gate `source-behavior` has a hang guard of 180 seconds. On 2026-12-23 two hosted runs ended at it
(`020e9c47`, first attempt; `364cd1a5`, second attempt), and hosted runs that passed were close to it. The same gate took
41 to 58 seconds on the maintainer's machine in the proofs of 2026-12-19 and 12-20, 54 at 1.0.3, and 66 to 92 since the
tests of `r65-screen-surface` joined.

One measured run of the 319 tests took 78 seconds, 75 of them spent by the main thread waiting for one subprocess after
another. Its four avoidable parts are the wait for the book's own compile and evaluation (about 11 seconds), the scan
of the host's fonts in every layout specimen, a scratch Git repository made anew for each record test, and coverage
attached to a stand-in script that no report counts.

## What Changes

- The book's one compile and one evaluation start when a run that needs them starts, and the checks collect them; the
  tests that come first run meanwhile.
- The layout specimens compile with system fonts ignored, as the diagnostics fixture already does.
- The record tests copy one scratch repository made once per class.
- The model ruler's timeout case waits 0.2 seconds instead of 1.
- The supply tests' stand-in fetch script starts without the site packages, so coverage does not attach to it.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. Every test, and every assertion in it, stays; `.openspec.yaml` sets `skip_specs: true`.

## Impact

`tests/` and its README, `CHANGELOG.md`, and the gate's comment in `.ethos/profile.toml`, whose measured figures are out
of date. The guard
stays at 180 seconds. No dependency is added.
