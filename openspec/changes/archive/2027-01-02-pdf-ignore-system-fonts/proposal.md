# Ignore system fonts in the PDF and render tasks

## Why

On the CI Linux ARM64 guest the `pdf` task built the release PDF byte for byte only with
`TYPST_IGNORE_SYSTEM_FONTS=true`: the guest's system `DejaVu Sans Mono` 2.37 shadowed Typst 0.15.1's
embedded font, and the PDF differed. The `pdf` and `render` tasks pass no font setting of their own, so
the bytes depend on the caller's environment. On 2027-01-02 the macOS host built the release edition
(`543d69cf…`) both with and without the setting, and `tests/test_diagnostics.py` and
`tests/test_layout_helpers.py` already compile their fixtures with system fonts ignored.

## What Changes

- `publication/justfile`: the `typst compile` lines of `pdf` and `render` pass `--ignore-system-fonts`
  (Typst's native flag, the same as the environment setting).
- `README.md` and `docs/how-the-repository-is-built.md`: the Linux qualification no longer carries the
  setting as a condition; the guide states that the tasks ignore system fonts and why.
- `CHANGELOG.md`: an Unreleased entry citing this Change's archive path.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None: no behaviour the specs declare changes; `.openspec.yaml` sets `skip_specs: true`.

## Impact

`publication/justfile`, `README.md`, `docs/how-the-repository-is-built.md` and `CHANGELOG.md`.
