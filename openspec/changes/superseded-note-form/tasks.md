# Tasks

Scope: the form of the superseded note in the release procedure, and the pages that carry it. Evidence paths are
under the canonical checkout's `build/evidence/superseded-note-form/`; a lane has no `build/` of its own. The light
gates are light work; the full proof runs as the child of one host ticket.

## 1. Form

- [x] 1.1 Give step 6 of "Release" in `docs/publication-acceptance.md` the note's form and where its values come
      from; done when the format check passes on the lane. Done 2026-12-13 08:06: the form, its values (the tag's
      date, which the cover prints), the blank line after it and the forge's latest-release address; corrected after
      an unseen reader's review (`review-step6.md`); the format check passes.
- [x] 1.2 Record the change under Changed in the Changelog's Unreleased section; done when the format check passes.
      Done 2026-12-13 08:06: one Changed entry; the format check passes.

## 2. Pages

- [x] 2.1 Rewrite the notes of every superseded release on both forges to the form, each page's previous notes kept
      as a preimage; done when every page read back equals what was written and the text below the block equals the
      preimage's. Done 2026-12-13 08:07: 14 pages on each forge, 0.1.0 to 0.2.12, read back equal to what was
      written, the notes below the block equal to the preimages', names, tags, dates and attachments unchanged, and
      0.2.13 untouched (`preimage/`, `new/`, `after/`); both forges render the block as a quote with live links.

## 3. Qualification

- [x] 3.1 The light gates pass on the committed head; done when each gate's own reading is recorded. Done
      2026-12-13 08:2x: all 12 readiness gates pass on `c6f5df6` and its full proof plan has no other gap, the whole
      check 52.1 s at 1.14 cores (`check-c6f5df6.txt`). The note's form stands after the steps, not inside step 6:
      inside a list item, the repository's Prettier wants a blank line before the code fence and ETHOS's
      `markdown_list_spacing` refuses one (`commit-1.log`, `commit-1b.log`).
