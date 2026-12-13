# Tasks

Scope: the follow-ups of `citation-file` (tasks 1.4 and 3.2) and of `bind-ethos-beta-15-and-declare-cc-by`. Evidence paths are
under the canonical checkout's `build/evidence/beta-15-follow-ups/`; a lane has no `build/` of its own. The light
gates are light work; the full proof runs as the child of one host ticket.

## 1. Guides

- [x] 1.1 Apply `ethos lane repair-paradigm` to the three guides and give `CONTRIBUTING.md` the same two lines; done
      when `ethos status` on the lane reports no paradigm gap. Done 2026-12-13 13:23:11 (`lane/repair-apply.json`):
      the six reported gaps repaired, and `CONTRIBUTING.md` likewise; `ethos status` on the lane at 13:27:02 reports
      no required or reported paradigm gap (`status-lane-1.json`).

## 2. Tasks

- [x] 2.1 Declare the script interpreter once and drop the four tasks' shebang and `set` lines; done when a
      `[script]` recipe under the setting runs in bash with the three options and the `citation` and `exercises`
      tasks pass on the lane. Done 2026-12-13 13:56:19 on the lane refreshed to `738832e`: a scratch recipe under the
      same setting reported `/bin/bash` 3.2.57 with `errexit`, `nounset` and `pipefail` on; the front-door test
      passes, 6 tests in 0.24 s (`test-front-door-2.txt`), and `exercises` passes, 28 tests in 3.63 s
      (`exercises-2.txt`). The first form named the `bash` on `PATH`; the review moved it to `/bin/bash` (4.2).
- [x] 2.2 State the six fragmentary task summaries in `[doc]`; done when `just --list` shows each as one sentence.
      Done 2026-12-13 13:56:19 (`just-list-2.txt`): `ci-supply`, `citation`, `diagnostics`, `edition-archive`,
      `exercises` and `prose-check` are listed with whole sentences; five had shown half a sentence and `ci-supply`
      its second sentence.
- [x] 2.3 Pass the licence identifier through in the `citation` task; done when the front-door test passes with
      `CITATION.cff` unchanged. Done 2026-12-13 13:56:15: the test passes, its task output equal to the committed
      file, `license: "CC-BY-4.0"`, and `CITATION.cff` is unchanged.

## 3. Changelog

- [x] 3.1 Drop the `citation-file` entry's clause that the lock moves ETHOS alone and record this Change; done when
      the format check passes. Done 2026-12-13 13:56:42: Prettier passes on the eight changed Markdown files
      (`format-check-lane.txt`); `changelog-edit.py` replays the three edits on any base.

## 4. Qualification

- [x] 4.1 The light gates pass on the committed head; done when each gate's own reading is recorded. Done
      2026-12-13 13:58:43: all 12 readiness gates pass on the tree committed as `e685bf0`, each gate's wall time,
      CPU time and peak sample recorded, and its full proof plan has no other gap; the whole check 64.8 s at 1.15
      cores (`check-e685bf0.txt`).
- [x] 4.2 One reviewer that has not seen the change reviews its whole diff; done when each finding is answered in the
      change or declined here with its reason. Reviewed 2026-12-13 on a scratch copy of the same change on `82c8795`
      (`review-0a69035.md`); answered: the interpreter is `/bin/bash`, so a laptop whose `PATH` finds bash 5.3 runs
      the tasks as the hosted image's bash 3.2 does; the Fixed entry says only the shebang was a comment; five half
      sentences and `ci-supply`'s second; `the test environment` in `ci-supply`'s summary; the moved comments name
      their subject; `canonical_for` is said to be retired, not replaced; the Changelog edit is named by its Change
      and its reason; 2.1's note on `just --dump`. Passed on: the missing Unreleased entries for the book's
      `argument-skeleton` Changes, to 「验证书中的命令」, and the breadth of the lock-rows entry, to the lane that
      wrote it.
