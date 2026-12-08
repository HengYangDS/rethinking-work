## 1. The moves

- [x] 1.1 Move oasdiff, Vale and uv with `mise upgrade --bump`. Done when mise's pins and lock name oasdiff 1.42.0,
      Vale 3.30.0 and uv 0.13.13 and a locked install succeeds. Both hold: `mise install --locked` installs all 13
      tools and `vale --version` reports 3.30.0.
- [x] 1.2 Name Mise 2026.12.5 in `.config/ci/verification.toml` and write the CI files with `ethos lane project`.
      Done when `ethos lane project --check` passes and the GitHub workflow names Mise 2026.12.5 and `jdx/mise-action`
      v5.3.0. `lane project --check` passes; the GitLab file does not name either and is unchanged.
- [x] 1.3 Re-resolve the Python lock with the locked uv. Done when the lock diff holds version moves only and names
      coverage 7.18.0. uv resolves 9 packages and moves coverage alone.

## 2. Record and checks

- [x] 2.1 Record the move under `Unreleased` in `CHANGELOG.md`. Done when the repository's formatting check passes.
      `format-check` passes.
- [x] 2.2 Run `mise run check` under a host ticket on the head of the book lane
      `work/20261206-structure-and-argument` with this Change applied. Done when it passes there, or fails only
      where that head fails without this Change. On 12b459d the formatting check and the prose check (Vale 3.30.0,
      42 files) pass; the tests fail the same three cases with and without this Change (two missing review
      records and one justified line), and 76 pass.

## Workflow follow-up

- The full ETHOS proof runs on the archived head under one host ticket, and the book lane's owner sees a preview
  before landing.
- If `dev` moves before this Change lands, the lane is refreshed onto it and 2.2 runs again.
