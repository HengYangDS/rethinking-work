## Context

See [proposal.md](proposal.md). The release follows the six steps of `docs/publication-acceptance.md`
("Release"); the previous release Change is `openspec/changes/archive/2026-12-27-release-1-0-8/`; the
last release whose book text changed is 1.0.8.

## Goals / Non-Goals

**Goals:**

- Publish the 1.0.9 edition from the proved head, with the edition archive on GitHub as 1.0.8's release
  carried it.

**Non-Goals:**

- Any text change beyond the errors the sample finds and the passages they belong to.

## Decisions

- **Version 1.0.9.** The owner said 「发 1.0.9」 on 2026-12-27; the book text changed in eight chapters
  since 1.0.8.
- **The Changelog section.** `Unreleased` moving under `[1.0.9] - 2026-12-27`, with an empty
  `## [Unreleased]` left above it, as 1.0.6, 1.0.7 and 1.0.8 kept one.
- **A new error-rate sample.** The 1.0.8 sample read the 1.0.8 text; eight chapters changed since. Every
  body page had been read by earlier samples and readers, so the sample is drawn from the whole body by
  the release commit's hash.
- **Who judges.** The owner reads the release PDF and is the gate.
- **One peer.** GitHub alone: the release page carries one archive, `rethinking-work-1.0.9.tgz`, and its
  `SHA256SUMS`; 1.0.8's notes gain the supersede line.

## The sample of this head

Drawn by `sample.py draw` from the release commit `dedbba6`: pages 126-176 of the release PDF (SHA-256
`fc33232d…`, 212 pages, 0 warnings), 51 pages, 100,878 layout characters, 43 characters by 46 lines at 10.5 pt on
16.0 pt. Every body page had been read before, so the draw is from the whole body.

Five readers read 126-135, 136-145, 146-155, 156-165 and 166-176 (1,422 units) from the PDF and the sources at
`dedbba6`; the session judged every item (`build/evidence/release-1-0-9/sample/parts/*/judged.md`). Four counted
errors, 2.3 points: p135 `book/parts/evaluate.typ:17` wrote 「二十道题」 where the same section and its formula use
20 (1-18, 0.1); p174 `book/parts/talent.typ:12` pointed 「挂到运行的流程上」 at chapter 27 instead of chapter 12's
hooks (1-10, 2); p175 `book/parts/talent.typ:34` and p171 `book/parts/improve.typ:51` end a question after a
lead-in naming a question with 「。」 where GB/T 15834 gives 「？」 (2-1, 0.1 each). Rate: 2.3 points in 100,878
characters = 0.23 per 10,000 (bar: 1). Wording notes were declined and kept for the editor (A 3, B 5, C 7, D 5,
E 5). `sample.py check` raised one 3-2 candidate (p130, a word split at a line end between English words), none
counted.

The errors are repaired at `9af1ae7`; the rebuilt release PDF (SHA-256 `f9617b74…`, 212 pages, 0 warnings) prints
the new text on pages 135, 171, 174 and 175. On it the cover (1), contents (3-4; 50 entries checked against the
chapter openings) and colophon (212) were read: no error.

## Risks / Trade-offs

- A reader sees rewritten chapters; the Changelog and the release notes say what changed since 1.0.8.
- A failure between publishing `dev` and `main` leaves one ref behind until the release step resumes.

## Review

The owner said 「发 1.0.9」 on 2026-12-27; no finding was reported. `record-release` wrote the `[[release]]` entry for
PDF `f9617b74…` with `read = 2026-12-27T19:25:41+08:00` and dropped the reviews read earlier.

The sample's four repaired passages (pages 135, 171, 174, 175) were read by a fresh reader who did not write them,
against the rebuilt PDF and the sources at `c4081c55`, and the printed blocks and the prose beside them were reviewed
in the same pass (`build/evidence/release-1-0-9/reviewer/report.md`): both no finding. Recorded as the `[[commands]]`
and `[[reading]]` entries at `c4081c55`, `read = 2026-12-27T19:25:41+08:00`.
