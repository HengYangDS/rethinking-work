## Why

On 8 December 2026 the owner asked that every repository ETHOS governs move its third-party supply to the latest
stable release, under the 24-hour release age the repository already sets for mise. Three of mise's tools, the Mise
release the hosted jobs install and one locked Python package trail such a release.

## What Changes

- mise's pins move: oasdiff 1.42.0, Vale 3.30.0 and uv 0.13.13; mise writes their lock entries.
- The hosted jobs install Mise 2026.12.5: the verification declaration names it, and ETHOS's projection writes the
  CI files from that declaration. The projection also moves `jdx/mise-action` from v5.2.7 to v5.3.0, the commit the
  CI model of the ETHOS release this repository declares writes.
- uv re-resolves the Python lock: coverage moves to 7.18.0.
- `CHANGELOG.md` records the move.

Held, each with the condition that lifts it:

- Python stays on its 3.14 line, whose lock already names 3.14.10: the declared line moves only by its own decision.
- `jdx/mise-action` stays behind its latest release, v5.5.0, at the commit ETHOS's CI model writes; the next ETHOS
  release names v5.5.0 and moves it.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None.

## Impact

The development and CI toolchain (`.config/mise/`, `.config/ci/verification.toml` and the two CI files ETHOS writes
from it) and the test environment's lock. Vale's new release reads the book's prose rules; the book's sources and the
rules change only if the prose check finds what Vale 3.29.0 did not.
