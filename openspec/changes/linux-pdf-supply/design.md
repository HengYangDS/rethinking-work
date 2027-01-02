## Context

`pdf-tool` is the one way the tasks run the PDF inspection tools. It requires `_pdf-tools-installed` and
runs the command inside `brew bundle exec`, which is what puts the declared Poppler on PATH and keeps a
failing tool earlier on PATH from shadowing it (`tests/test_pdf_tools.py`). On the CI Linux ARM64 guest
there is no `brew`, and the system `poppler-utils` package provides `/usr/bin/pdfinfo` and
`/usr/bin/pdftotext`.

## Goals / Non-Goals

**Goals:**

- `ci-supply` runs to completion on a Linux host that has the system Poppler package.
- On a host without Homebrew, a missing `pdfinfo`, `pdftotext` or `pdffonts` is refused with the package
  name.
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

An independent review by a fresh agent of `git diff 54803006 2a861e89` found six findings and confirmed
the rest: the existing shadowing test would fail on a host without Homebrew, because the PATH branch uses
the tools on PATH; the build guide's first Linux sentence said plain `pdf 2` built the release PDF while
the measured release build was `pdf 2 2026-12-30` (plain `pdf 2` built the draft `bf7a61dc…`); task 2.1
named `pdf 2` the same way; `_pdf-tools-installed` checked `pdfinfo` and `pdftotext` but not `pdffonts`,
which `tests/edition.py` also resolves; `ci-supply` silenced Homebrew's own check diagnostic on the macOS
branch; and `SECURITY.md` had an over-long mixed-subject sentence. The commit that records this review
answers them: the shadowing test is skipped where `brew` is not on PATH and `tests/README.md` states the
property with its owner; the guide and task 2.1 name `pdf 2 2026-12-30`; the path check includes
`pdffonts`; `ci-supply` keeps the Homebrew diagnostic; and `SECURITY.md` separates the two Poppler
sentences. The CHANGELOG's archive path was left as the other Unreleased entries use it: it resolves when
the archive lands.
