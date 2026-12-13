## Context

See [proposal.md](proposal.md). A superseded page is read by someone who reached an old edition, usually from a link
or a search, and needs to know two things: that a later edition replaced it, and where the current one is. Its notes
are Chinese with an English paragraph at the end, so the note speaks both.

## Goals / Non-Goals

**Goals:**

- One form, stated once, that every superseded page carries and that stays true when later editions follow.

**Non-Goals:**

- Rewriting the notes below the block, or the release pages' titles, attachments, tags or dates.
- The summary of the release steps in `docs/how-the-repository-is-built.md`, which names step 6 without its form
  and stays correct.

## Decisions

- Name the immediate successor with the date of its edition. That fact never changes, and it is what the reader
  of an old page needs to place it among the editions.
- Link the forge's own address of its latest release, `/releases/latest` on GitHub and
  `/-/releases/permalink/latest` on GitLab, not the successor's page. The successor is itself superseded in turn, so
  a link to it sends a reader of 0.1.0 through every later page; the latest address resolves at the click, and the
  block never needs editing again. The first form, 0.1.0 to 0.2.2, named 0.2.3 as the latest and became untrue at
  0.2.4; this form has no such statement.
- Chinese first, then English, in one block quote, as 0.2.13 wrote it on 0.2.12's pages: the notes open in Chinese
  and close with an English paragraph.
- The date is the successor's tag date, which its cover prints (`edition_inputs` in `publication/justfile`), not
  the date its Changelog section was given by hand: a proof can carry a release past midnight between the two, as
  it did for 0.1.0 (Changelog 2026-11-17, tag 2026-11-18 02:23). The two agree for every successor so far. The
  month and day are written without leading zeros in the Chinese line, as the notes' first line writes the edition
  date, and as ISO 8601 in the English line.
- One blank line separates the block from the notes, without which Markdown takes the notes' first line into the
  quote, and no line ends with a full stop, which an automatic link could take into the address.

## Risks / Trade-offs

- [GitLab's web address `/-/releases/permalink/latest` needs a signed-in reader] → The project is not public, so
  every link on its pages does; the API's `releases/permalink/latest` answered `v0.2.13` on 2026-12-13.
- [A forge changes its latest-release address] → The block is rewritten on every page in one pass, as this Change
  does; the form in step 6 is the one place to change.

## Migration Plan

Write the form into step 6, prove, land and publish `dev`. The pages are rewritten from the same form, each page's
previous notes kept as a preimage under `build/evidence/` and read back after the write. Rollback of the pages is
writing those preimages back.
