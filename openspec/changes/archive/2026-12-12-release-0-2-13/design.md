## Context

See [proposal.md](proposal.md). The release follows the steps of `docs/publication-acceptance.md` ("Release"), as
0.2.12 did.

## Goals / Non-Goals

**Goals:**

- Release 0.2.13 from the proved head with the archive form of 0.2.12.

**Non-Goals:**

- Any change to the text beyond the one line `dev` already holds: the book is as its base is.
- A new error-rate sample: see the reuse below.

## Decisions

- The release PDF is read before the tag at this head, built with the release inputs the tag will give it (edition
  `release`, the tag's date); the tag event's build is compared with it by hash after the tag.
- The 0.2.12 error-rate sample (`run-ea121de`: pages 47-97, 100,878 layout characters, 0.02 counted per 10,000)
  stands for this edition. The body differs from the text it read by one word in one callout title, and the
  recorded reading of the head's `book/` tree read that word; a later sample draws other pages from the commit
  hash and could not read the changed word, so it would spend a reading and change no decision ("Reuse evidence and
  stop completed checks").
- The release notes state how the edition was qualified: the commands review and the reading of its `book/` tree,
  the 0.2.12 sample, and that these are self-tests, not a publisher's check.

## Risks / Trade-offs

- [A public release is not withdrawn] → The archive is built from the proved and tagged head and read back by hash on
  both forges before delivery.
- [The tag falls after midnight] → The edition date would then differ from the changelog's; the tag is made the same
  day, or the date is moved before it.
