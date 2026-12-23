# Tasks: rebind ETHOS to 0.2.0

Scope: ETHOS 0.2.0 in this repository and one corrected sentence of `CHANGELOG.md`. New scope enters as a task here
before it is worked. Landing, publication and the lane's retirement follow the archive as workflow.

## 1. Supply

- [x] 1.1 Change the pin in `.config/mise/config.toml` to `0.2.0` and lock it again with native `mise lock`; done when
      the lock holds 0.2.0 for linux-arm64, linux-x64 and macos-arm64 with provenance `github-attestations`, the three
      checksums equal the release's `SHA256SUMS`, and the lock is otherwise unchanged.
- [x] 1.2 Bind the family's runtime selection to the installed release, keeping 0.2.0-beta.18 as `ROLLBACK`; done when
      `ethos --version` prints 0.2.0 in the lane and `ethos status --json` reports no required gap.

## 2. Record and verify

- [x] 2.1 Record the move under Unreleased / Changed in `CHANGELOG.md` and name both output forms in the 1.0.4 entry on
      the page reports; done when the light gates pass.
- [x] 2.2 Generate the workflow again under 0.2.0 and read the paradigm report; done when `ethos lane project --check`
      reports conforming and `ethos lane repair-paradigm` names no `screen-output` or `structured-logging` obligation.
- [x] 2.3 Run one independent review whose own manifest lists the changed files, and answer its findings in `design.md`.
