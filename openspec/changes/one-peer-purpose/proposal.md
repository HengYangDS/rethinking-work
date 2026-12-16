## Why

The Change `one-publication-peer` replaced both capability requirements with the peer the repository's topology
declares, but each accepted spec still opens with a Purpose line that describes two peers. Its requirement and its
Purpose now disagree, and the archive carries no delta into a Purpose line.

## What Changes

- `openspec/specs/source-verification/spec.md` names the declared publication peer in its Purpose.
- `openspec/specs/edition-delivery/spec.md` names the same peer in its Purpose.
- No requirement, scenario, declaration, document or test changes.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None: the two lines are Purpose prose, which a delta does not carry, so the Change states no requirement.

## Impact

Two Purpose lines in `openspec/specs/source-verification/spec.md` and `openspec/specs/edition-delivery/spec.md`.
