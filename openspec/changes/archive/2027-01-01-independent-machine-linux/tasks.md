# Tasks: state the measured Linux guest PDF build in the guides

Scope: `README.md`, `docs/how-the-repository-is-built.md`, `CHANGELOG.md` and this Change's documents.
The full proof on the archived head, landing, publication and the lane's retirement follow the archive
as workflow.

## 1. Wording

- [x] 1.1 Rewrite the two guide sentences and add the Unreleased entry; done when `grep -n 'CI Linux ARM64 guest' README.md docs/how-the-repository-is-built.md` matches both files, `TYPST_IGNORE_SYSTEM_FONTS=true` appears in both, and the light gates pass.
- [x] 1.2 Commit through the driver; done when the gates pass on the committed head.

## 2. Verification

- [x] 2.1 One independent review of the whole change and its findings answered; done when each finding is answered or declined with its reason.
- [x] 2.2 The Change validates strictly and its tasks are complete before the archive.
