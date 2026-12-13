# Tasks

Scope: the four steps of the acceptance guide that ran from scripts outside Git (the owner's choice of 2026-12-13).
Evidence paths are under the canonical checkout's `build/evidence/delivery-tasks/`; a lane has no `build/` of its own.
Light checks run as light work; the full proof runs as the child of one host ticket.

## 1. The review record

- [x] 1.1 Add `publication/acceptance/record.py` with `review` and `release`; done when `tests/test_record.py` passes:
      a review is appended as written and the rest of the record is unchanged, a release replaces the last and
      removes the reviews read before the head's `book/` tree was first reviewed, compared as times, and each refusal
      leaves the record unchanged. Done 2026-12-13 16:24:57, revised after review 1 (`light-tests-3.txt`,
      `mutations-1.txt`): 5 tests with 4 subtests pass; a fields file with a comment or of another kind, and a release
      of another version, of two tables or of an unreviewed tree are each refused with exit 2 and the record
      unchanged; comparing `read` as text, accepting two release tables or keeping a comment each fails a test.
- [x] 1.2 Add `record-review` and `record-release`, which restore the record when `tests/test_acceptance.py` fails;
      done when `just --list` shows both and a fields file that fails the acceptance test leaves the record unchanged.
      Done 2026-12-13 16:19:47 to 16:20:05 (`record-trial/`), rerun after review 1 at 16:45:45 to 16:45:47
      (`record-trial-2/summary.txt`): a fields file with a comment is refused (2); a reading with a verdict outside its
      shape is written, fails the acceptance test and is restored (1); a reading of the head, and one of another
      subject when the head is already covered, are kept. `record-release` refuses 0.2.14 and two tables (2), and keeps
      a 0.2.13 reading. The trial entries were removed with `git checkout`.

## 2. Pages

- [x] 2.1 Give `pdf` an optional thread count, remove the previous PDF before it compiles and keep its messages in
      `compile.log`; done when `just pdf 2` writes the PDF and the log and a failed compile leaves no PDF. Done
      2026-12-13 16:22:56 (`pages/`): 200 pages in 9.5 s, 1.25 cores, peak 116%, light by host rule 3's two measures;
      the log is empty and as new as the PDF. After review 1, 16:46:08 to 16:46:25 (`pages-2/`): a compile that fails
      leaves no PDF and `ledger` refuses (1); `pdf 2` then builds in 7.4 s at 1.26 cores and `ledger` reads it.
- [x] 2.2 Add `ledger` and make `diagnostics` and `ledger` refuse a PDF whose compile warned; done when both refuse a
      log with a warning and `ledger` prints the ledger of the built PDF. Done 2026-12-13 16:23:30 (`pages/`):
      `ledger` prints 42 chapter rows, and nothing changed against itself as baseline; with a warning line in the log
      `diagnostics` exits 3, and with the PDF newer than its log `ledger` exits 1.

## 3. Release attachments

- [x] 3.1 Add `release-assets`, which builds the edition first; done when it refuses a draft edition, its dry run
      orders the edition check, the build, the archive and the attachments, and on a checkout of the tag `v0.2.13` it
      writes the archive and a `SHA256SUMS` that `shasum -c` accepts and prints `重新理解工作 0.2.13`. Done 2026-12-13
      16:24:36 (`release-assets/`), before the build was added: on a clone of the tag, with the lane's justfile placed
      untracked so that the checkout still reads as the release edition, the task writes a `SHA256SUMS` equal byte for
      byte to the one published with v0.2.13, `shasum -c` accepts the archive, and the title is printed; on the lane's
      draft it refuses. The dry run after review 1 (`release-assets/dry-run-2.txt`) shows the order; a run with the
      build is heavy and was not made in this lane.

## 4. Guides and Changelog

- [x] 4.1 Name the tasks in `docs/publication-acceptance.md` and `publication/README.md`, and record the Change in
      `CHANGELOG.md`; done when the formatting check passes. Done 2026-12-13 16:22:01 (`format-check-1.txt`), and
      after review 1 at 16:47:27 (`format-check-2.txt`).

## 5. Verification

- [x] 5.1 Run the light checks on the lane: the formatting check, `openspec validate --strict`, and the tests that
      start no build of the book. Done 2026-12-13 16:25:17: the formatting check passes, the Change is valid, and 58
      tests pass in the eight modules that build no book (`light-tests-1.txt`, `light-tests-2.txt`;
      `test_diagnostics.py` needs the supply's fonts, which the `test` task exports). After review 1, 16:47:11: 59
      pass, at 0.89 cores (`light-tests-3.txt`).
- [x] 5.2 Have a reviewer who did not write the change review it; answer each finding in the change or here. Done
      2026-12-13 (`review-1.md`): of fifteen points, 1 to 10, 12 and 13 are answered in the change (the subject and
      tree checks removed, the design's list of refusals, the stale PDF, the build before the attachments, the restore
      message, entry splitting and comments, the two missing tests, the README's wording, the Changelog list, the ruff
      comment, the tests index, the design's clock time); 11 is answered in 3.1; 14 (`just --fmt --check` fails on the
      justfile, as it did before this change) and 15 (`test -nt` compares whole seconds, in the design's risks) need
      no change here.
- [x] 5.3 Run the readiness gates one at a time on the committed head; done when each passes and its full proof plan
      has no other gap. Done 2026-12-13 16:56:30 on `9727730` (`check-9727730.out`): the 12 gates pass, the
      static-analysis providers among them at the proof's 100 columns, which `8bd4660` had exceeded; the whole check
      64.8 s at 1.12 cores. The full proof of the archived head runs after the archive, in one host ticket.
- [x] 5.4 Take the candidate's contribution into the lane after `candidate/dev` advanced to `72ef54ad` (Change
      `answer-the-second-reader-walk`, landed 17:16); done when the lane head is based on it and the readiness gates
      pass there. Done 2026-12-13 18:46 (`lane/merge-*.json`, `lane/compensate.json`): the archive commit was reopened
      with `archive-change --compensate` (a lane whose Change is archived has no active Change for the merge's authored
      resolution), ETHOS's merge (`--strategy merge`, not the default rebase, which stops at the Changelog conflict with
      no continue mode) made `bfe25b2` with both Changelog entries kept, the lane's above the landed one's; 12 gates
      pass on it at 18:51:07 (`check-bfe25b2.out`). Of the files the Change edits, `record.py`, `justfile`,
      `tests/README.md` and `test_record.py` are byte-identical to `c37f33f2`'s; the two guides carry the landed
      Change's edits beside this one's, and the Changelog carries both entries.
