# Tasks: ignore system fonts in the PDF and render tasks

Scope: `publication/justfile`, `README.md`, `docs/how-the-repository-is-built.md` and `CHANGELOG.md`.
The full proof on the archived head, landing, publication and the lane's retirement follow the archive as
workflow.

## 1. Code and wording

- [x] 1.1 Pass `--ignore-system-fonts` in the `pdf` and `render` `typst compile` lines; done when the host `pdf 2 2026-12-30` without the environment setting gives SHA-256 `543d69cf…`.
- [x] 1.2 Reword `README.md`, `docs/how-the-repository-is-built.md` and the Unreleased `CHANGELOG.md` entry; done when the light gates pass.
- [x] 1.3 Commit through the driver; done when the gates pass on the committed head.

## 2. Guest measurement

- [x] 2.1 On the CI Linux ARM64 guest a default `pdf 2 2026-12-30` with the Change's justfile gives `543d69cf…` without `TYPST_IGNORE_SYSTEM_FONTS`.
- [x] 2.2 On the CI macOS ARM64 guest a default `pdf 2 2026-12-30` with the Change's justfile gives `543d69cf…`.
- [x] 2.3 Record both runs in `build/evidence/pdf-ignore-system-fonts/README.md` and state them in the guide.

## 3. Verification

- [x] 3.1 One independent review of the whole change and its findings answered; done when each finding is answered or declined with its reason.
- [x] 3.2 The Change validates strictly and its tasks are complete before the archive.
