# Tasks

Scope: `CITATION.cff`, the check that holds it, and the ETHOS 0.2.0-beta.15 runtime whose root catalog admits it.
Evidence paths are under the canonical checkout's `build/evidence/citation-file/`; a lane has no `build/` of its own.
The light gates are light work; the full proof runs as the child of one host ticket.

## 1. Runtime

- [x] 1.1 Replace the `[tools."http:ethos"]` table in `.config/mise/config.toml` with the rows of
      `ethos-0.2.0-beta.15.mise.toml` and lock it with native `mise lock` for the three platforms; done when each row
      equals the published row, each checksum equals the release's `SHA256SUMS` and the asset digest, the lock holds
      0.2.0-beta.15 for the three platforms and no 0.2.0-beta.14 entry, and the other tools' entries are unchanged.
      Done 2026-12-13 11:0x: the three checksums equal `SHA256SUMS` and the asset digests, the table equals the
      release's declaration, the lock holds 0.2.0-beta.15 alone for ETHOS and the other tools' entries are unchanged,
      lockfile format 4 (`release-beta.15/`, `lock-readback.txt`); `mise install --locked` installed it at 11:03, under
      a day after its release, so the release age does not hold back an exact locked version.
- [x] 1.2 Bind the repository family to the 0.2.0-beta.15 runtime with the release's console `hook install`, keeping
      0.2.0-beta.14 as the rollback; done when `ethos status` reports 0.2.0-beta.15 and `ROLLBACK` names 0.2.0-beta.14.
      Done 2026-12-13 11:13: `CURRENT` is the 0.2.0-beta.15 runtime (`fda39382…`) and `ROLLBACK` the 0.2.0-beta.14 one
      (`e3800644…`); `ethos status` reports 0.2.0-beta.15 (`admission/hook-install.json`,
      `admission/status-after-bind.json`). The session of the other open lane of this repository was told at 11:02,
      and the host queue held no ticket of this repository at the bind.
- [x] 1.3 Check both pipelines with `ethos lane project --check` after the bind; done when it reports them
      conforming, or the previewed projection for the drift it reports is applied. Done 2026-12-13 11:1x: conforming,
      nothing applied (`admission/project-check.json`).
- [x] 1.4 Read what the 0.2.0-beta.15 paradigm audit reports on the lane head; done when each gap, or its absence, is
      recorded here. Read 2026-12-13 11:1x (`admission/status-after-bind.json`): verdict pass, no required gap, no gap
      on `CITATION.cff`; six reported gaps, `document-state-departed` and `document-relation-departed` on
      `docs/README.md`, `docs/how-the-repository-is-built.md` and `docs/publication-acceptance.md`, whose front matter
      declares `state: active` (now `canonical`) and `relations.canonical_for`. Both obligations report and do not
      block in this release; they are answered in a Change of their own.

## 2. Citation

- [x] 2.1 Add `CITATION.cff` in the form of the design; done when it validates against the CFF 1.2.0 schema. Done
      2026-12-13 11:0x: no error against the published CFF 1.2.0 schema, and a licence that is not an SPDX
      identifier, an unknown reference type and a missing `authors` each give one error (`cff-schema/validation.txt`).
- [x] 2.2 Hold it in `tests/test_front_door.py` to the declarations it repeats; done when the tests pass and each of
      a changed version, a changed author and a second author makes one of them fail. Done 2026-12-13 11:0x: 8 tests
      pass (`test-front-door.txt`); a changed version, a changed author and a second author each fail one test, and
      the restored file passes (`test-red-green.txt`).
- [x] 2.3 Make release step 1 in `docs/publication-acceptance.md` set the file's version and date, and record the
      change in the Changelog; done when the format check passes. Done 2026-12-13 11:0x: step 1 names the file; the
      Changelog gains the file under Added and the runtime under Changed; the format check passes.

## 3. Qualification

- [ ] 3.1 The light gates pass on the committed head under 0.2.0-beta.15; done when each gate's own reading is
      recorded.
- [ ] 3.2 One reviewer that has not seen the change reviews its whole diff; done when each finding is answered in the
      change or declined here with its reason.
