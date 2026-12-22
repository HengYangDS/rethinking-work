# Tasks: rebind ETHOS to 0.2.0-beta.18

Scope: ETHOS 0.2.0-beta.18 in this repository and the `[screen] modules` declaration deferred by
`r65-screen-surface`. New scope enters as a task here before it is worked. Evidence paths are under
`build/evidence/rebind-ethos-beta-18/` in the main checkout. The light gates are light work; the full proof runs as
the child of one host ticket.

## 1. Supply

- [x] 1.1 Change the pin in `.config/mise/config.toml` to `0.2.0-beta.18` and lock it again with native
      `mise lock`; done when the lock holds `github:HengYangDS/ethos` at 0.2.0-beta.18 for linux-arm64, linux-x64
      and macos-arm64 with provenance `github-attestations`, the three checksums equal the release's `SHA256SUMS`,
      and no 0.2.0-beta.15 entry remains. Done 2026-12-22 22:05: `mise lock` pruned beta.15 and wrote the three
      platform checksums `a1ffbb2a…`, `a98b63f0…`, `779eacf6…`, equal to `SHA256SUMS` read from the release.
- [x] 1.2 Install the pinned release on this host and bind the family's runtime selection to it, keeping
      0.2.0-beta.15 as `ROLLBACK`; done when the install reports the attestation verified,
      `mise exec --locked -- ethos --version` prints 0.2.0-beta.18, `.git/ethos/runtime/CURRENT` names the
      0.2.0-beta.18 runtime and `ethos status --json` reads ready under it. Done 2026-12-22 22:16:
      `mise install --locked` installed 0.2.0-beta.18, `ethos hook install --runtime …/dcb52b87…` set `CURRENT` to
      `dcb52b87…` and kept `ROLLBACK` at `fda39382…` (0.2.0-beta.15); `ethos --version` prints 0.2.0-beta.18.

## 2. Declaration

- [x] 2.1 Add `[screen] modules = ["publication/presentation.py", "exercises/templates/eval/presentation.py"]` to
      `.ethos/profile.toml`, restore the sentence naming `[screen].modules` in `publication/README.md`, and record
      the move under Unreleased / Changed in `CHANGELOG.md`; done when the screen scan under 0.2.0-beta.18 reports
      no `screen-output` or `structured-logging` gap and no declared module naming nothing, and the profile loads
      valid. Done 2026-12-22 22:34: `load_repository_profile` reads state `valid` and the two modules; the screen
      scan under 0.2.0-beta.18 prints `total 0`.
- [x] 2.2 Run `openspec validate rebind-ethos-beta-18 --strict`, the formatting and prose gates, and commit the
      change through the driver; done when the light gates pass on the committed head. Done 2026-12-22 22:40: all 12 readiness
      gates pass on `8c4cc107`; committed as `8c4cc107`.

## 3. Proof and landing

- [x] 3.1 Run one independent review of the whole change and answer its findings in the change or here; done when
      each finding is answered or declined with its reason. Done 2026-12-22: ocr selected three items
      (`.openspec.yaml`, `.config/mise/config.toml`, `.ethos/profile.toml`) and reported 0 findings; recorded in
      `design.md` under Review.
- [x] 3.2 Archive the Change, run the full proof on the archived head under one host ticket, land, close out,
      publish `dev` and retire the lane; done when the proof reports pass, `dev` is published and the lane is
      retired.
