# Tasks

Scope: 丁 and 戊 of the repository benchmark's gap list (`build/evidence/repo-benchmark-20261201/gaps.md`), which
waited from 12-03 on an ETHOS template that never shipped. Evidence paths are under the canonical checkout's
`build/evidence/forge-report-routes/`; a lane has no `build/` of its own. The light gates are light work; the full proof
runs as the child of one host ticket.

## 1. Routes

- [x] 1.1 Add `.github/ISSUE_TEMPLATE/errata.yml`; done when it declares required `version` and `page` fields and
      GitHub's issue-form keys carry no key outside the documented schema. Done 2026-12-13 20:22: the form declares
      `name`, `description`, `title`, `labels` and `body`, four `body` items and `validations: required` on each;
      every key was read against GitHub's issue-form syntax page, and no key lies outside it. The form appears on the
      public issue page only when the default branch, `main`, carries it, which O297 holds back.
- [x] 1.2 Add `SECURITY.md`; done when every claim it makes about the repository's jobs and limits is read from
      `.github/workflows/verify.yml` and the repository's own settings on 2026-12-13. Done 2026-12-13 20:22:
      `permissions: contents: read` and no `secrets` use at the workflow level, `pull_request` on `dev` and `main`;
      private vulnerability reporting reads enabled, and secret scanning with push protection reads enabled.
- [x] 1.3 Change README.md's errata row to name the form and its fields; done when the front-door test passes. Done
      2026-12-13 20:31:55: the row names the Erratum form and the four things it asks; 7 tests pass in 0.11 s
      (`test-front-door.txt`), Prettier passes after it padded the row (`format-check.txt`).
- [x] 1.4 Hold the form's required fields in `tests/test_front_door.py`; done when the test passes and fails when a
      required field is removed in a scratch copy. Done 2026-12-13 20:29: `page` made optional in place fails with
      `the errata form's page field is not required`, and the restored form passes; the helper reads blocks by id
      and holds no prose.
- [x] 1.5 State the new check in `tests/README.md`; done when the paragraph names the fields it holds. Done
      2026-12-13 20:26: the `test_front_door.py` paragraph names the required edition version and page.

## 2. Specification

- [x] 2.1 The delta requirement is the one the check holds; done when `openspec validate --strict` passes. Done
      2026-12-13 20:31:55: `Change 'forge-report-routes' is valid` (`openspec-validate.txt`).

## 3. Changelog

- [x] 3.1 Record the Change; done when the format check passes. Done 2026-12-13 20:31:55: one `Added` entry names
      both files and the check (`format-check.txt`).

## 4. Qualification

- [x] 4.1 The light gates pass on the committed head; done when each gate's own reading is recorded. Done
      2026-12-13 20:38 at `96b0bc7`: of the 12 readiness gates, 11 run there and pass, and
      `source-static-analysis` is refused alone by ETHOS (`quality_obligation_unproven:behavior`), its
      profile-declared providers passing when called directly; each gate's wall time, CPU time and peak sample is
      recorded, the committed head's full proof plan has no other gap, and the whole check took 52.5 s at 1.14
      cores (`check-96b0bc7.txt`).
- [x] 4.2 One reviewer that has not seen the change reviews its whole diff; done when each finding is answered in the
      change or declined here with its reason. Done 2026-12-13 22:43: five findings, each answered in the change,
      none declined. (1) `SECURITY.md` placed the PDF and the practice pack on the release page; the page carries
      the archive and `SHA256SUMS`, so the sentence now says the archive and what it holds. (2) `CHANGELOG.md`,
      `tests/README.md` and the test's docstring named only two required fields where the form requires four; they
      now name the four, and version and page stay the two the requirement pins. (3) `design.md` counted the first
      workflow run as the form's acceptance, which no job reads; only the public new-issue page is named.
      (4) This checklist's 4.1 claimed all 12 gates run, where the evidence records one refused alone and its
      providers called directly; corrected above. (5) The test failed on a missing form with a bare path; it now
      asserts the file exists first and names the errata route.
