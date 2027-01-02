# Tasks: check a tag's release PDF against the release reading in the publication job

Scope: `.config/ci/pipeline.cue`, `.github/workflows/verify.yml` (generated), `publication/justfile`,
`publication/README.md`, `docs/how-the-repository-is-built.md`, `docs/publication-acceptance.md` and
`CHANGELOG.md`. The full proof on the archived head, landing, publication and the lane's retirement follow
the archive as workflow.

## 1. Code and declaration

- [x] 1.1 Add the tag-only `_read-pdf` step to `publicationJob` in `pipeline.cue` and print the matched SHA-256 in `_read-pdf`; done when `ethos lane project --check` passes and a release-edition `_read-pdf` on the host prints `543d69cf…`.
- [x] 1.2 Regenerate `.github/workflows/verify.yml` with `ethos lane project`; done when the tag step is in the generated publication job and the light gates pass.
- [x] 1.3 State the tag check in `publication/README.md`, `docs/how-the-repository-is-built.md`, `docs/publication-acceptance.md` and the Unreleased `CHANGELOG.md` entry.
- [x] 1.4 Commit through the driver; done when the gates pass on the committed head.

## 2. Verification

- [ ] 2.1 One independent review of the whole change and its findings answered; done when each finding is answered or declined with its reason.
- [ ] 2.2 The Change validates strictly and its tasks are complete before the archive.
