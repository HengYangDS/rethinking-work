# State the measured independent-machine PDF build in the guides

## Why

`README.md` and `docs/how-the-repository-is-built.md` say the independent-machine PDF bootstrap is
unqualified. On 2026-12-31 a fresh clone of the `v1.0.13` tag in the CI macOS ARM64 guest, after
`mise install --locked` and the `ci-supply` task, built the release PDF byte for byte (SHA-256
`543d69cf…`, the hash the release reading recorded).

## What Changes

- `README.md`: the sentence names the measured reproduction and its machine.
- `docs/how-the-repository-is-built.md`: the first limit becomes the measured qualification on that guest,
  with what remains unproved (another machine, another font supply).
- `CHANGELOG.md`: an Unreleased `Changed` entry citing this Change's archive path.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None: no behaviour changes; `.openspec.yaml` sets `skip_specs: true`.

## Impact

`README.md`, `docs/how-the-repository-is-built.md` and `CHANGELOG.md` only.
