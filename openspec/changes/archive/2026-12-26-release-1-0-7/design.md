## Context

See [proposal.md](proposal.md). The release follows the six steps of `docs/publication-acceptance.md`
("Release"); the previous release Change is `openspec/changes/archive/2026-12-24-release-1-0-6/`; the
last release whose book text changed is 1.0.2.

## Goals / Non-Goals

**Goals:**

- Publish the 1.0.7 edition from the proved head, with the edition archive on GitHub as 1.0.6's release
  carried it.

**Non-Goals:**

- Any text change beyond the errors the sample finds and the passages they belong to.

## Decisions

- **Version 1.0.7.** The owner asked 「发布 1.0.7」 on 2026-12-26; the book text changed in eight
  chapters and the wayfinding aids since 1.0.6.
- **The Changelog section.** `Unreleased` moving under `[1.0.7] - 2026-12-26`, with an empty
  `## [Unreleased]` left above it, as 1.0.6 kept one.
- **A new error-rate sample.** The 1.0.2 sample read the 1.0.2 text; eight chapters and the part
  pages, running heads and index changed since. Every body page had been read by 1.0.2's sample and
  its seven readers, so the sample is drawn from the whole body by the release commit's hash.
- **Who judges.** The owner reads the release PDF and is the gate.
- **One peer.** GitHub alone: the release page carries one archive, `rethinking-work-1.0.7.tgz`, and
  its `SHA256SUMS`; 1.0.6's notes gain the supersede line.

## The sample of this head

Drawn by `sample.py draw` from the release commit `79244f0`: pages 23-73 of the release PDF (SHA-256
`be5e631a…`, 212 pages, 0 warnings), 51 pages, 100,878 layout characters, 43 characters by 46 lines at 10.5 pt on
16.0 pt. Every body page had been read before, so the draw is from the whole body.

Five readers read 23-32, 33-42, 43-52, 53-62 and 63-73 (1,453 units) from the PDF and the sources at `79244f0`;
the session judged every item (`build/evidence/release-1-0-7/sample/parts/*/judged.md`). One counted error, 1-8,
1 point: p60 `book/parts/context.typ:60`, the 「为什么」 cell of table 17 dropped the 「终端里」 limit that table 16
and the body text on the same page give. Rate: 1 point in 100,878 characters = 0.10 per 10,000 (bar: 1). Thirty-nine
wording notes were declined and kept for the editor. `sample.py check` raised six 3-2 candidates, all line breaks
between English words, none counted.

The error is repaired at `14b28ca`; the rebuilt release PDF (SHA-256 `9971b0b0…`, 212 pages, 0 warnings) prints
the new cell on p60. On it the cover (1), contents (3-4; 35 entries checked against the chapter openings) and
colophon (212) were read: no error.

## Risks / Trade-offs

- A reader sees rewritten chapters and the wayfinding aids; the Changelog and the release notes say
  what changed since 1.0.6.
- A failure between publishing `dev` and `main` leaves one ref behind until the release step resumes.

## Review

The owner authorized proceeding with the release on 2026-12-26 (「同意你往下推进」); no finding was reported.
`record-release` wrote the `[[release]]` entry for PDF `9971b0b0…` with `read = 2026-12-26T11:58:30+08:00`.

The sample repair's one changed passage (p60, `book/parts/context.typ:60`) was read by a fresh reader who did not
write it, against the rebuilt PDF and the sources at `41e4339`, and the printed commands and the prose beside them
were reviewed in the same pass (`build/evidence/release-1-0-7/reviewer/report.md`): both no finding. Recorded as the
`[[commands]]` and `[[reading]]` entries at `41e4339`, `read = 2026-12-26T12:06:07+08:00`.
