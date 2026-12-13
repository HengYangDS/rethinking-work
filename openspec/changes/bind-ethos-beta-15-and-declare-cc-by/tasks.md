Every command named here is light, except the repository's check: it runs as the child of one host
ticket. No task touches `book/`, `publication/` or `exercises/`, so no acceptance review is needed.

## 1. Supply

- [x] 1.1 Replace the 0.2.0-beta.14 declaration in `.config/mise/config.toml` with the rows of
      `ethos-0.2.0-beta.15.mise.toml`, keeping linux-arm64, linux-x64 and macos-arm64, and lock it
      again with native `mise lock`. Done when each row equals the published row, each checksum equals
      `SHA256SUMS` and that archive's published digest, and the lock holds 0.2.0-beta.15 for those three
      platforms with no 0.2.0-beta.14 entry. Met 2026-12-13 12:55: the three rows were copied from
      `ethos-0.2.0-beta.15.mise.toml` (807 bytes, sha256 `c9362d4d…`), whose archive checksums equal
      the `SHA256SUMS` lines read in the same batch (`a3d4ab95…` linux-arm64, `265bceef…` linux-x64,
      `e6a50000…` macos-arm64); `mise lock` wrote the lock at 12:55:32 with beta.15 for three platforms
      (eight occurrences), no beta.14 entry, and pruned `http:ethos@0.2.0-beta.14`.
- [x] 1.2 Read the repository family's runtime selection and bind 0.2.0-beta.15 if it is not current,
      keeping the previous runtime as the rollback. Done when `.git/ethos/runtime/CURRENT` names the
      0.2.0-beta.15 runtime, `ROLLBACK` names the one it replaced, and `ethos status --json` reads ready
      under 0.2.0-beta.15. Met 2026-12-13 12:45: the family already selected `fda39382…`
      (0.2.0-beta.15) and `ROLLBACK` names `e3800644…` (its 0.2.0-beta.14 build), read from the
      Git-common `runtime/CURRENT` and `ROLLBACK`; `ethos status --json` reports `ready` under
      0.2.0-beta.15, so no binding was needed.
- [x] 1.3 Check both generated pipelines with `ethos lane project --check --json` and apply the preview
      only for the drift it reports. Done when the check reports both projections conforming. Met
      2026-12-13 12:56:05 under 0.2.0b15: `conforming`, no drift, so nothing was applied.

## 2. Declaration

- [x] 2.1 Declare `license = "CC-BY-4.0"` in `pyproject.toml`'s `[project]` in place of
      `"LicenseRef-CC-BY-4.0"`, and read the paradigm's licence report on the lane head. Done when the
      report shows no licence gap and no file other than the Changelog's own record states the
      `LicenseRef-` form. Met 2026-12-13 13:02 on head `bc06743`: `repository_paradigm_report` over
      `git ls-tree` reports no `license-grant`, `license-entry`, `license-declaration` or
      `license-metadata` gap; its one required gap is the `line-ending` on `.gitattributes` that the
      call without Git's attribute readings produces. `pyproject.toml` is the only file that declared
      the form, and it now states `CC-BY-4.0`; `CHANGELOG.md` names the old value only as what this
      entry replaced.
- [x] 2.2 Record the supply move and the identifier under `Unreleased` in `CHANGELOG.md`. Done when the
      entry names 0.2.0-beta.15 and `CC-BY-4.0`, and names no other release as the one the repository
      runs. Met 2026-12-13 12:56: the `Changed` entry under `Unreleased` names 0.2.0-beta.15 as the
      release the repository runs and `CC-BY-4.0` as the declaration; the earlier 0.2.13 entry keeps
      its history.

## 3. Verify

- [x] 3.1 Run each planned gate once on the lane head before the ticket. Done when every gate but the
      repository's check reports a pass and each result is recorded. Met 2026-12-13 12:57 on `bc06743`:
      config-quality, docs-registry, markdown-links, markdown-lint, schemas, prose, skills,
      source-format, formatting, book-prose and openspec pass; `source-static-analysis` ran nothing and
      reports `quality_obligation_unproven:behavior`, which is the behavior gate's prerequisite — the
      full proof, which runs the gates in order, passes all thirteen.
- [x] 3.2 Run the repository's check under one host ticket. Done when `mise run check` passes on the
      commit it names. Met on `bc06743`, 12:59:23 to 12:59:47, exit 0, 91 tests, under the ticket
      `01797137938583097000-6061-5fa3d815c71b8f71`.
