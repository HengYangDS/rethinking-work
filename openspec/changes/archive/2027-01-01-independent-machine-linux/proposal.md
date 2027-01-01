# State the measured Linux guest PDF build in the guides

## Why

`README.md` and `docs/how-the-repository-is-built.md` qualify the independent-machine PDF bootstrap
on the CI macOS ARM64 guest only and say another machine is not proved. On 2027-01-01 a fresh clone
of the `v1.0.13` tag in the CI Linux ARM64 guest (Debian 13.8, arm64), after `mise install
--locked`, the `ci-supply` supply and `pdf 2`, built the release PDF byte for byte (SHA-256
`543d69cf…`, the hash the release reading recorded) when system fonts were ignored
(`TYPST_IGNORE_SYSTEM_FONTS=true`). Without that setting the guest's system `DejaVu Sans Mono` 2.37
took the place of Typst 0.15.1's embedded font and the PDF differed.

## What Changes

- `README.md`: the sentence names both measured guests and the Linux setting.
- `docs/how-the-repository-is-built.md`: the first limit states the qualification on both guests,
  the system-font condition on Linux and the Homebrew step `ci-supply` stops at there; another
  machine or another font supply stays unproved.
- `CHANGELOG.md`: an Unreleased `Changed` entry citing this Change's archive path.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None: no behaviour changes; `.openspec.yaml` sets `skip_specs: true`.

## Impact

`README.md`, `docs/how-the-repository-is-built.md` and `CHANGELOG.md` only.
