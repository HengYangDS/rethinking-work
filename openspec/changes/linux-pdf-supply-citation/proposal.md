# Cite the archived linux-pdf-supply record under its archive date

## Why

The Unreleased CHANGELOG entry of `linux-pdf-supply` cites
`openspec/changes/archive/2027-01-01-linux-pdf-supply/`, but the Change was archived on 2027-01-02 as
`openspec/changes/archive/2027-01-02-linux-pdf-supply/`. `tests/test_front_door.py` refuses a citation
whose record a clone does not hold, so the full proof failed at `source-behavior`.

## What Changes

- `CHANGELOG.md`: the one archive path becomes `openspec/changes/archive/2027-01-02-linux-pdf-supply/`.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None: no behaviour changes; `.openspec.yaml` sets `skip_specs: true`.

## Impact

`CHANGELOG.md` only.
