## Context

See [proposal.md](proposal.md). The release follows the six steps of `docs/publication-acceptance.md`
("Release"); the previous release Change is `openspec/changes/archive/2026-12-20-release-1-0-3/`.

## Goals / Non-Goals

**Goals:**

- Publish the 1.0.4 edition from the proved head, with the edition archive on GitHub as 1.0.3's
  release carried it.

**Non-Goals:**

- Any book text change: `book/` is the tree 1.0.3 shipped (`2ace07d2…`). A new error-rate sample is
  not drawn; the body text is 1.0.3's.

## Decisions

- **Version 1.0.4.** The owner asked 「发版 1.0.4」 on 2026-12-23; the book text is unchanged since
  1.0.3, and the exercises and the delivery changed.
- **The Changelog section.** `Unreleased` moves under `[1.0.4] - 2026-12-23` and gains the
  `r65-screen-surface` entry and the archive citations of every entry: the two Changes of 12-21 and
  12-22 and the two fixes.
- **Who judges.** The owner reads the release PDF and is the gate (O305, O306). The commands review
  of the head's trees is the one recorded at `cb0b7cb8` (read 2026-12-21T12:55:44+08:00, blocks
  against `v1.0.3`, exercises tree `2d2959bd…`), which still covers this head's trees (book
  `2ace07d2…`, exercises `2d2959bd…`, notes `f698c9cf…`, Python 3.14); the reading of `book/` is the
  one at `42affe3`.
- **One peer.** GitHub alone (O312): the release page carries one archive,
  `rethinking-work-1.0.4.tgz`, and its `SHA256SUMS`; 1.0.3's notes gain the supersede line.

## The sample of this head

`book/` is `2ace07d2…` as in 1.0.3, and every input of the release PDF other than `VERSION` and the
tag's date is unchanged from 1.0.3, so the body text is the text the 1.0.3 release PDF
(`d85f2381…`) passed with; under "Reuse evidence and stop completed checks" no new draw is made. The
cover and edition line are read on this release's PDF with the release reading.

## Risks / Trade-offs

- A reader sees a new version number and date on the cover with the book text unchanged; the
  Changelog and the release notes say what changed since 1.0.3.
- A failure between publishing `dev` and `main` leaves one ref behind until the release step resumes.

## Review

Pending.
