# Tasks

Scope: `CITATION.cff`, its template and task, the check that holds it, and the ETHOS 0.2.0-beta.15 runtime whose
root catalog admits it. Evidence paths are under the canonical checkout's `build/evidence/citation-file/`; a lane keeps
no evidence under its own `build/`.
The light gates are light work; the full proof runs as the child of one host ticket.

## 1. Runtime

- [x] 1.1 Replace the `[tools."http:ethos"]` table in `.config/mise/config.toml` with the rows of
      `ethos-0.2.0-beta.15.mise.toml` and lock it with native `mise lock` for the three platforms; done when each row
      equals the published row, each checksum equals the release's `SHA256SUMS` and the asset digest, the lock holds
      0.2.0-beta.15 for the three platforms and no 0.2.0-beta.14 entry, and the other tools' entries are unchanged.
      Done 2026-12-13 11:0x: the three checksums equal `SHA256SUMS` and the asset digests, the table equals the
      release's declaration, the lock holds 0.2.0-beta.15 alone for ETHOS and the other tools' entries are unchanged,
      lockfile format 4 (`release-beta.15/`, `lock-readback.txt`); `mise install --locked` installed it at 11:03, 12
      minutes after its release at 10:51, so Mise does not hold the release age for an exact `http:` version; the lane
      holds it by landing no earlier than 10:52 on 2026-12-14 (design).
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
      block in this release; they are answered in a Change of their own, which this lane's session offers the owner
      once this lane is retired, by 2026-12-16.

## 2. Citation

- [x] 2.1 Add `CITATION.cff` in the form of the design; done when it validates against the CFF 1.2.0 schema. Done
      2026-12-13 11:0x: no error against the published CFF 1.2.0 schema, and a licence that is not an SPDX
      identifier, an unknown reference type and a missing `authors` each give one error (`cff-schema/validation.txt`);
      the file the `citation` task writes gives no error either (`cff-schema/validation-filled.txt`).
- [x] 2.2 Write the file from `publication/notes/citation.cff` with a `citation` task in `publication/justfile`, and
      check in `tests/test_front_door.py` that the committed file is what the task writes; done when the tests pass
      and each of a release that does not run the task, a version without a dated section, a changed declared author,
      a second author added by hand and a field added by hand makes the check fail. Done 2026-12-13 11:3x: the six
      front-door tests pass (`test-front-door-2.txt`); each of the five fails the check, naming the task or the
      missing section, and the restored files pass (`test-red-green-2.txt`). The first form, a hand-kept file read by
      indentation (`test-front-door.txt`, `test-red-green.txt`), was replaced after review (3.2).
- [x] 2.3 Make release step 1 in `docs/publication-acceptance.md` run the task, and record the change in the Changelog;
      done when the format check passes. Done 2026-12-13 11:3x: step 1 names the task; the Changelog gains the file
      under Added and the runtime under Changed; the format check passes.

## 3. Qualification

- [ ] 3.1 The light gates pass on the committed head under 0.2.0-beta.15; done when each gate's own reading is
      recorded.
- [ ] 3.2 One reviewer that has not seen the change reviews its whole diff; done when each finding is answered in the
      change or declined here with its reason. The first reader of `dbc6391..4e87ad0` (2026-12-13 11:2x,
      `review-4e87ad0.md`) found five to fix and ten minor points, answered in the change: the release age is held by
      landing no earlier than 10:52 on 2026-12-14 (design and proposal; not a task, which would be done only after the
      archive); the file is written by the `citation` task and the check compares it with the task's output, which
      also answers the single-author, field-name and hand-kept findings; the citation date and the printed date are
      related in the design; GitLab is no longer described; the test's docstring, the Changelog entries, release step
      1, the design's check, the task note and the proposal's wording follow the findings; the BibTeX limits and the
      gap between `main` and the release page are risks; the deferred paradigm gaps have an owner and a date.
