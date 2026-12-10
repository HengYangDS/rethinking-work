## Context

See [proposal.md](proposal.md). The archived Change `release-0-2-12` names the risk: a tag that falls after midnight
leaves the Changelog's date behind the edition's.

## Goals / Non-Goals

**Goals:**

- One date for 0.2.12 in the Changelog, on the cover, in the colophon and on the tag.

**Non-Goals:**

- Any change to the book, the exercises or the reader notes.

## Decisions

- The date is moved, not the tag: the tag records when it was made.
- The release PDF is built with the inputs the tag will give it (edition `release`, date 2026-12-11) and compared with
  the reviewed one page by page; only the date may differ.

## Risks / Trade-offs

- [The tag again falls on a later day] → The date moves again before the tag, with the reading redone.
