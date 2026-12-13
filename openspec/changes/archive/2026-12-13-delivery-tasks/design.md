## Context

See [proposal.md](proposal.md). The four outside scripts were `record-reviews.py`, `record-release.py`,
`scratch-build.sh` and the attachment half of `release.sh`, in an editor's ignored `build/evidence/driver/`. The rest of
that folder serves several repositories and goes to the host's shared helpers, not here.

## Goals / Non-Goals

**Goals:**

- A clone runs every step of the acceptance guide that only this repository's files decide, through `publication/justfile`.
- The record's rules stay where they are: `tests/test_acceptance.py` holds the shape and the coverage of the head; the
  writer adds no second copy of them.

**Non-Goals:**

- Ticking a Change's tasks, which the outside scripts also did: a task is ticked by the editor who checks its condition.
- Uploading the attachments or publishing the release: that is forge work, done once per release with the owner's word.
- Light-run measurement or host admission: the host's rules and helpers own them; a task here only takes the thread
  count it is given.

## Decisions

- The writer keeps the fields as written. A reviewer's fields block is appended, and a release table replaces the last,
  as text: the record is read by `tomllib`, Python's standard library has no TOML writer, and re-serialising would
  change the reviewer's formatting for nothing. `tool-survey` found no installed tool that writes such a
  record; the outside script did the same with text.
- One owner for what a review must cover. Rather than check the subject, the trees and the Python line itself, the
  task runs `tests/test_acceptance.py` after writing and restores the record if it fails. The test is the only place
  that says what covers a head, and the subject is copied as the reviewer read it: a lane rebased after its review
  records the commit that was read, not the rebased head. The writer refuses only what the test cannot see or what a
  release needs: a fields file with a comment, which TOML readers drop and the record does not keep; a fields file
  that holds another kind of table; a release that is not one table of the version in `VERSION`; and a release of a
  head whose `book/` tree has no review in the record.
- The release removes what the guide says the record no longer keeps: entries read before the earliest review of the
  head's `book/` tree, compared as times. Every review that covers the release's trees carries that `book/` tree, so
  its earliest review is the bound; an earlier-read commands review of the same `book/` tree with other exercises is
  kept as well, one entry more than the guide needs and never one fewer.
- `pdf` removes the previous PDF before it compiles, so a failed compile leaves none to report on, and keeps the
  compiler's messages in `compile.log` beside the PDF; a page report refuses a PDF whose log has a warning or is older
  than the PDF. The guard sits with the reports, not the build: `pdf` still writes a PDF with warnings, as Typst does, and
  the tests refuse warnings on their own build.
- `ledger` is a task of its own, not a mode of `diagnostics`: it is the module's `ledger` command, whose output an
  editor saves as the next comparison's baseline.
- `release-assets` decides "release edition" from `edition_inputs`, the same reading that dates the edition, and
  refuses otherwise. It builds the edition itself, so its attachments are of the tag's checkout and never of an
  earlier build left in `build/artifacts/`; that makes it heavy work, run in a host ticket. It prints the title as its only output line, so a caller passes it to the forge without knowing
  where the title is declared.
- The tests run `record.py` as a subprocess on a scratch Git repository under `build/runtime/work/`, as
  `test_diagnostics.py` runs its module; the standard-library rule for `tests/` allows no import of it.

## Risks / Trade-offs

- A failing acceptance test restores the record also when the failure is not the new entry's (a missing tag in a
  shallow clone). The message names the test, and the editor reads its output.
- `release-assets` overwrites `build/artifacts/release/`, which holds only derived files.
- `test -nt` compares whole seconds, so a PDF rewritten by another route within the second its log was touched is not
  caught; `pdf` is the only task that writes the candidate PDF.
