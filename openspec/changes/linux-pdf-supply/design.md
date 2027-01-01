## Context

`pdf-tool` is the one way the tasks run the PDF inspection tools. It requires `_pdf-tools-installed` and
runs the command inside `brew bundle exec`, which is what puts the declared Poppler on PATH and keeps a
failing tool earlier on PATH from shadowing it (`tests/test_pdf_tools.py`). On the CI Linux ARM64 guest
there is no `brew`, and the system `poppler-utils` package provides `/usr/bin/pdfinfo` and
`/usr/bin/pdftotext`.

## Goals / Non-Goals

**Goals:**

- `ci-supply` runs to completion on a Linux host that has the system Poppler package.
- On a host without Homebrew, a missing `pdfinfo` or `pdftotext` is refused with the package name.
- The macOS Homebrew behaviour and its shadowing test are unchanged.

**Non-Goals:**

- No package installation by the tasks on Linux: the system package manager owns system packages, as
  Homebrew owns its formulae on macOS.
- No change to the `pdf` task or its system-font behaviour (the later change).
- No claim that a host without poppler-utils is supplied automatically.

## Decisions

- The owner is chosen once by `command -v brew`: where `brew` is on PATH, Homebrew Bundle owns the tools
  exactly as before; elsewhere the tools come from PATH. This is the positive contract "which owner
  provides the tools", not a per-command fallback.
- `_pdf-tools-installed` and `pdf-tool` become `[script]` recipes so the two branches stay readable.
- `ci-supply`'s install step stays Homebrew-only; without Homebrew it re-runs the check so its message
  names the missing executable and the package.
- A test sets PATH to a directory holding only `sh` and the declared `pdfinfo` and `pdftotext`, which
  proves the no-Homebrew branch resolves and runs the tools.

## Risks / Trade-offs

- [A Linux host without poppler-utils] → `ci-supply` stops with the package name; the guide says the
  system package provides the tools.

## Review

Pending.
