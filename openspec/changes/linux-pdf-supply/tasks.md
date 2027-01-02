# Tasks: make the PDF tools check portable and complete `ci-supply` on Linux

Scope: `publication/justfile`, `tests/test_pdf_tools.py`, the supply paragraphs of the guides and
`CHANGELOG.md`. The full proof on the archived head, landing, publication and the lane's retirement follow
the archive as workflow.

## 1. Code and wording

- [x] 1.1 Make `_pdf-tools-installed` and `pdf-tool` choose Homebrew or PATH by `command -v brew`, and make `ci-supply` install only where Homebrew exists; done when `test_pdf_tools.py` passes on the macOS host and the new no-Homebrew test passes.
- [x] 1.2 Update the supply text in `publication/README.md`, `docs/how-the-repository-is-built.md`, `SECURITY.md`, `publication/rights/third-party-notices.md` and the Unreleased `CHANGELOG.md` entry; done when the light gates pass.
- [x] 1.3 Commit through the driver; done when the gates pass on the committed head.

## 2. Linux guest measurement

- [x] 2.1 On the CI Linux ARM64 guest, a fresh clone of the `v1.0.13` tag with the committed `publication/justfile`, its font and Typst package caches removed, runs `mise install --locked` and `ci-supply` (exit 0), then `pdf 2 2026-12-30` (plain `pdf 2` built a draft, `bf7a61dc…`, because the clone's justfile differs from the tag) with `TYPST_IGNORE_SYSTEM_FONTS=true`; done when the guest downloads the supply itself and the PDF's SHA-256 is `543d69cf8f1695929c0fc51f02754d6efe58884b273ae9e67a2cb61858224ec9`.
- [x] 2.2 Rewrite the build guide's Linux limit with the measured clean run and record the evidence in `build/evidence/linux-pdf-supply/README.md`.

## 3. Verification

- [x] 3.1 One independent review of the whole change and its findings answered; done when each finding is answered or declined with its reason.
- [ ] 3.2 The Change validates strictly and its tasks are complete before the archive.
