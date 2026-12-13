Every command named here is light, except the repository's check: it runs as the child of one host
ticket. No task touches `book/`, `publication/` or `exercises/`, so no acceptance review is needed.

## 1. Supply

- [ ] 1.1 Replace the 0.2.0-beta.14 declaration in `.config/mise/config.toml` with the rows of
      `ethos-0.2.0-beta.15.mise.toml`, keeping linux-arm64, linux-x64 and macos-arm64, and lock it
      again with native `mise lock`. Done when each row equals the published row, each checksum equals
      `SHA256SUMS` and that archive's published digest, and the lock holds 0.2.0-beta.15 for those three
      platforms with no 0.2.0-beta.14 entry.
- [ ] 1.2 Read the repository family's runtime selection and bind 0.2.0-beta.15 if it is not current,
      keeping the previous runtime as the rollback. Done when `.git/ethos/runtime/CURRENT` names the
      0.2.0-beta.15 runtime, `ROLLBACK` names the one it replaced, and `ethos status --json` reads ready
      under 0.2.0-beta.15.
- [ ] 1.3 Check both generated pipelines with `ethos lane project --check --json` and apply the preview
      only for the drift it reports. Done when the check reports both projections conforming.

## 2. Declaration

- [ ] 2.1 Declare `license = "CC-BY-4.0"` in `pyproject.toml`'s `[project]` in place of
      `"LicenseRef-CC-BY-4.0"`, and read the paradigm's licence report on the lane head. Done when the
      report shows no licence gap and no other tracked file states the `LicenseRef-` form.
- [ ] 2.2 Record the supply move and the identifier under `Unreleased` in `CHANGELOG.md`. Done when the
      entry names 0.2.0-beta.15 and `CC-BY-4.0`, and names no other release as the one the repository
      runs.

## 3. Verify

- [ ] 3.1 Run each planned gate once on the lane head before the ticket. Done when every gate but the
      repository's check reports a pass and each result is recorded.
- [ ] 3.2 Run the repository's check under one host ticket. Done when `mise run check` passes on the
      commit it names.
