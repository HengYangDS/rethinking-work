## Context

See [proposal.md](proposal.md). The release follows the steps of `docs/publication-acceptance.md` ("Release"), as 0.2.11
did.

## Goals / Non-Goals

**Goals:**

- Release 0.2.12 from the proved head with the archive form of 0.2.11.

**Non-Goals:**

- Changes to the text beyond the corrections the error-rate sample requires: the book is as `dev` holds it at this
  release's base.
- The re-measure by two panels: it reads the released edition after the release.

## Decisions

- The error-rate sample reads the base's text, whose body equals the release's, before the tag; every error it finds
  is corrected, with its kind across the book, in this lane before the release reading.
- The release PDF is read before the tag at this head, built with the release inputs the tag will give it (edition
  `release`, the tag's date); the tag event's build is compared with it by hash after the tag.
- The archive's reader note follows the colophon: it pointed to the foot of the contents page for the third-party
  licences, which this edition moved to the book's last page. The note is part of the commands review's trees, so the
  review that covers it is recorded again.
- The tasks end before archiving; the steps after it are recorded by Git, the tag and the forges.

## Risks / Trade-offs

- [A public release is not withdrawn] → The archive is built from the proved and tagged head and read back by hash on
  both forges before delivery.
- [The release is made before the panels measure it] → The owner's choice; the release notes state how the edition
  was qualified and that its reviews are self-tests, not a publisher's check.
- [The tag falls after midnight] → The edition date would then differ from the changelog's; the tag is made the same
  day, or the date is moved before it.
