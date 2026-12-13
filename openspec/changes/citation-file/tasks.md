# Tasks

Scope: `CITATION.cff`, its form and task, the check that holds it, and the ETHOS 0.2.0-beta.15 runtime whose root
catalog admits it. Evidence paths are under the canonical checkout's `build/evidence/citation-file/`; a lane keeps no
evidence under its own `build/`. The light gates are light work; the full proof runs as the child of one host ticket.

## 1. Runtime

- [x] 1.1 Replace the `[tools."http:ethos"]` table in `.config/mise/config.toml` with the rows of
      `ethos-0.2.0-beta.15.mise.toml` and lock it with native `mise lock` for the three platforms; done when each row
      equals the published row, each checksum equals the release's `SHA256SUMS` and the asset digest, the lock holds
      0.2.0-beta.15 for the three platforms and no 0.2.0-beta.14 entry, and the other tools' entries are unchanged.
      Done 2026-12-13 10:59:37 (`release-beta.15/`, `lock-readback.txt`).
- [x] 1.2 Bind the repository family to the 0.2.0-beta.15 runtime with the release's console `hook install`, keeping
      0.2.0-beta.14 as the rollback; done when `ethos status` reports 0.2.0-beta.15 and `ROLLBACK` names 0.2.0-beta.14.
      Done 2026-12-13 11:13:39 (`admission/hook-install.json`, `admission/status-after-bind.json`).
- [x] 1.3 Check both pipelines with `ethos lane project --check` after the bind; done when it reports them
      conforming, or the previewed projection for the drift it reports is applied. Done 2026-12-13 11:13:43,
      conforming (`admission/project-check.json`).
- [x] 1.4 Read what the 0.2.0-beta.15 paradigm audit reports on the lane head; done when each gap, or its absence, is
      recorded here. Read 2026-12-13 11:13:39 (`admission/status-after-bind.json`): no required gap and none on
      `CITATION.cff`; `document-state-departed` and `document-relation-departed` report, without blocking, on
      `docs/README.md`, `docs/how-the-repository-is-built.md` and `docs/publication-acceptance.md`. This lane's session
      offers the owner a Change for them once this lane is retired, by 2026-12-16.
- [x] 1.5 State in the `source-verification` delta that a release of ETHOS is admitted once it is published; done when
      `openspec validate citation-file --strict` passes. Done 2026-12-13 12:52:38 (`validate-exemption.txt`).

## 2. Citation

- [x] 2.1 Write `CITATION.cff` from its form, `publication/citation.cff`, with a `citation` task in
      `publication/justfile`, in the form of the design; done when the written file validates against the CFF 1.2.0
      schema. Done 2026-12-13 11:33:45 (`cff-schema/validation-filled.txt`).
- [x] 2.2 Check in `tests/test_front_door.py` that the committed file is what the task writes; done when the tests
      pass and each of a release that does not run the task, a version without a dated section, a changed declared
      author, a second author added by hand and a field added by hand makes the check fail, and the task writes nothing
      for a placeholder without a declaration or two dated sections. Done 2026-12-13 12:01:36 (`test-front-door-3.txt`,
      `test-red-green-2.txt`, `test-red-green-3.txt`).
- [x] 2.3 Make release step 1 in `docs/publication-acceptance.md` run the task, name the task where the repository's
      guides list its tasks and release steps, and record the change in the Changelog; done when the format check
      passes. Done 2026-12-13 12:01:19 (`format-check-2.txt`).

## 3. Qualification

- [x] 3.1 The light gates pass on the committed head under 0.2.0-beta.15; done when each gate's own reading is
      recorded. Done 2026-12-13 12:55:27 on `d132c00`, all twelve pass (`check-d132c00.txt`).
- [x] 3.2 One reviewer that has not seen the change reviews its whole diff; done when each finding is answered in the
      change or declined here with its reason. Reviewed twice (`review-4e87ad0.md`, `review-097ce8e.md`); declined:
      a task for the release age, since landing is a lifecycle effect and not a task; and the justfile's recipe
      documentation and `[script]` interpreter, which concern every script task, so this lane's session offers them
      with 1.4's Change.
