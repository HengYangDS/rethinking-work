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
- **The model ruler's fix rides the release Change.** Its four lines clear the previous run's kept queries, and its
  check moves the ruler's cases to a module of their own, because `tests/test_exercises.py` stood at 496 effective lines
  of the repository's 500. Both stay together and land in `release-1-0-1`, not here: `tests/test_acceptance.py` asks for
  a `[[commands]]` record whose book, exercises and notes trees match the head, so any change under `exercises/` owes a
  commands review, and that Change records one for 1.0.1's final trees. A second review for four lines is the cost this
  avoids; `dev` keeps the stale-query defect only until that lane lands, which is this release's next step.
- **The book's scope is the fifteen items the evidence names (2026-12-15).** The decision is the owner's, relayed to
  this session by the session 「重新思考工作」; this session did not hear it from the owner directly. The reason given:
  two reading rounds and the release's 51-page sample already cover the book, and no defect list supports a third full
  read. The fifteen are the four the release sample counted, the seven the exercise run found, and four premises or
  version statements. Task 5.2 closes on what was checked rather than edited (the reference-call space is the layout's
  own separation), and 5.3 stands.
- **The book's fifteen items are edited where the evidence is, and that is presently the release lane.** Its working
  tree already holds fixes for the sample's four counted errors and a set of wording repairs; the two lanes therefore
  touch the same files, and one of them must land first. This Change's repository repairs do not depend on that choice,
  so the Change is left ready to prove and land without the book edits, and task 5.1 keeps the disposition open until
  the reconciliation is made.

## Risks / Trade-offs

- A stricter tag check can fail a head whose release tag was made unsigned; that is the defect it is meant to name, and
  the repair is to re-tag.
- Book edits move pages; the ceiling and the page-end rule are re-measured after the last edit, not per edit.

## The book's fifteen items moved to the release Change

The owner narrowed the book's part to fifteen evidenced items on 2026-12-15. That work went to `release-1-0-1`, which
already carried the 1.0.1 book, because one artifact has one owner: its task 3.1 and its design's table name each of
the fifteen and where the head stands. Tasks 5.1 and 5.3 were removed here with that move. 5.2 stays: it reads the
typography the gates do not hold, and found the reference spacing correct and the repeated blank lines inert, so it
changes no book file at all. Checked against the book of `20261215-release-1-0-1` at `e085c19`, seven of the fifteen
were already repaired by `a00026e` on 2026-12-14, because the exercise run read a copy that predated it; the premises
were already stated; the four sampled errors are that lane's.
