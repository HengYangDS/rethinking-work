## Context

See [proposal.md](proposal.md). The release follows the six steps of `docs/publication-acceptance.md`
("Release"); the previous release Change is `openspec/changes/archive/2026-12-27-release-1-0-9/`; the
last release whose book text changed is 1.0.9.

## Goals / Non-Goals

**Goals:**

- Publish the 1.0.10 edition from the proved head, with the edition archive on GitHub as 1.0.9's
  release carried it.

**Non-Goals:**

- Any text change beyond the errors the sample finds and the passages they belong to.

## Decisions

- **Version 1.0.10.** The owner said 「发布 1.0.10」 on 2026-12-28; the book text changed in twelve
  chapters since 1.0.9.
- **The Changelog section.** `Unreleased` moving under `[1.0.10] - 2026-12-28`, with an empty
  `## [Unreleased]` left above it, as 1.0.6, 1.0.7, 1.0.8 and 1.0.9 kept one.
- **A new error-rate sample.** The 1.0.9 sample read the 1.0.9 text; twelve chapters changed since.
  Every body page had been read by earlier samples and readers, so the sample is drawn from the whole
  body by the release commit's hash.
- **Who judges.** The owner reads the release PDF and is the gate.
- **One peer.** GitHub alone: the release page carries one archive, `rethinking-work-1.0.10.tgz`, and
  its `SHA256SUMS`; 1.0.9's notes gain the supersede line.

## The sample of this head

Drawn by `sample.py draw` from the release commit `e7eb424`: pages 33-83 of the release PDF (SHA-256
`2d82904b…`, 213 pages, 0 warnings), 51 pages, 100,878 layout characters, 43 characters by 46 lines at 10.5 pt on
16.0 pt. Every body page had been read before, so the draw is from the whole body.

Five readers read 33-42, 43-52, 53-62, 63-72 and 73-83 (1,489 units) from the PDF and the sources at `e7eb424`; the
session judged every item (`build/evidence/release-1-0-10/sample/parts/*/judged.md`). No error was counted: 0
points in 100,878 characters = 0.00 per 10,000 (bar: 1). Wording notes were declined and kept for the editor (A 4,
B 8, C 8, D 10, E 10). `sample.py check` raised seven 3-2 candidates (p43, p47, p51, p52, p59, p65, p76), each a
break at a space between English words, none counted.

No error was counted, so nothing was repaired and the release PDF stands as built. On it the cover (1), contents
(3-4; 50 entries checked against the chapter openings) and colophon (213) were read: no error.

## Risks / Trade-offs

- A reader sees rewritten chapters; the Changelog and the release notes say what changed since 1.0.9.
- A failure between publishing `dev` and `main` leaves one ref behind until the release step resumes.

## Review

(Filled after the sample, repairs and record-release.)
