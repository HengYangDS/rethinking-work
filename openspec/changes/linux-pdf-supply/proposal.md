# Make the PDF tools check portable and complete `ci-supply` on Linux

## Why

`_pdf-tools-installed` and `pdf-tool` in `publication/justfile` call Homebrew Bundle unconditionally, and
`ci-supply` runs `brew bundle install` when the check fails. On the CI Linux ARM64 guest, which has no
Homebrew, `ci-supply` therefore stops at its PDF tools step (exit 127) after fonts, Typst packages and the
test environment, although the guest already has `pdfinfo` and `pdftotext` from its system `poppler-utils`
25.03.0. The 2027-01-01 Linux qualification also copied the fonts and Typst packages from the host's
verified cache instead of letting the guest download them.

## What Changes

- `publication/justfile`: where Homebrew is installed, `_pdf-tools-installed` and `pdf-tool` keep using
  Homebrew Bundle and `ci-supply` keeps running `brew bundle install`; where it is absent, the check
  requires `pdfinfo` and `pdftotext` on PATH, `pdf-tool` runs the command directly, and `ci-supply`
  stops with a message naming the system package when either is missing.
- `tests/test_pdf_tools.py`: a test runs `pdf-tool` with a PATH that holds only `sh` and the two Poppler
  executables, so the no-Homebrew branch is exercised.
- `publication/README.md`, `docs/how-the-repository-is-built.md`, `SECURITY.md`,
  `publication/rights/third-party-notices.md` and `CHANGELOG.md`: the supply text states where each owner
  applies; the build guide's Linux qualification is updated with the measured clean run.
- Evidence of the Linux guest run: `build/evidence/linux-pdf-supply/README.md` (local, ignored).

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None: the macOS Homebrew behaviour is unchanged; `.openspec.yaml` sets `skip_specs: true`.

## Impact

`publication/justfile`, `tests/test_pdf_tools.py`, the supply paragraphs of the guides and the changelog.
