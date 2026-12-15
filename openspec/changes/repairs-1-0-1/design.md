## Context

See [proposal.md](proposal.md). The audit that raised the six defects read the whole repository at `dev` `2cf344d`; its
findings are ordered by what they can mislead. The book's text is read in the same pass because the owner asked for one
repair round over both, and because a text change reopens the acceptance records the release carries.

## Goals / Non-Goals

**Goals:**

- Each defect repaired at its owner, with one check that fails when it returns.
- The book read whole once, its defects repaired, its pages kept within the ceiling.

**Non-Goals:**

- Changing a tool version, a printed command's behaviour or the edition's design.
- Re-opening the measurement of prose quality (O302, O303): the owner reads the result.

## Decisions

- **The tag check fails rather than warns.** The baseline rule already says the last release is the last tag that
  carries a signature; a tag that exists and carries none is a defect in the release, not a tag to skip. Failing names
  it at the moment the head is proved, which is the earliest place it can be named.
- **The page reports take chapter numbers from the book.** The ledger's row order is not its chapter number; the book's
  own marks are, and the report already reads them. A baseline is compared by that number, and a row that is not one is
  refused by name, as `report_ledger` already refuses it.
- **Cleanup names the archive of the version being built.** A release's archive is rebuilt from its tag; an earlier
  release's archive is not this run's to delete.
- **The model ruler's cases move to a module of their own.** `tests/test_exercises.py` stood at 496 effective lines of the
  repository's 500, and the check for the new cleanup would have taken it past. The ruler is the one exercise that calls
  a model, so it is the part that can be held apart without splitting the case contracts the practice pack ships; the
  pack keeps that file, and its note counts the checks the file now holds.
- **The book is repaired where the evidence is at hand.** Each edited sentence names the record it follows — a run
  record, the book's own tables, or a chapter that states the same fact — and a sentence whose point is already made is
  cut rather than shortened in place.

## Risks / Trade-offs

- A stricter tag check can fail a head whose release tag was made unsigned; that is the defect it is meant to name, and
  the repair is to re-tag.
- Book edits move pages; the ceiling and the page-end rule are re-measured after the last edit, not per edit.
