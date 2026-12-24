## Context

See [proposal.md](proposal.md). The release follows the six steps of `docs/publication-acceptance.md`
("Release"); the previous release Change is `openspec/changes/archive/2026-12-24-release-1-0-5/`.

## Goals / Non-Goals

**Goals:**

- Publish the 1.0.6 edition from the proved head, with the edition archive on GitHub as 1.0.5's
  release carried it.

**Non-Goals:**

- Any book text, exercise or Skill change: `book/` and `exercises/` are the trees 1.0.5 shipped.

## Decisions

- **Version 1.0.6.** The owner asked 「发 1.0.6」 on 2026-12-25; the book text and exercises are
  unchanged since 1.0.5, and the Skill statement changed.
- **The Changelog section.** `Unreleased` moves under `[1.0.6] - 2026-12-25` and an empty `## [Unreleased]`
  section stays above it, as 1.0.5 kept one.
- **Who judges.** The owner reads the release PDF and is the gate. The commands review and the
  readings recorded for 1.0.5 still cover this head's trees, which are unchanged; `record-release`
  keeps them and replaces the `[[release]]` entry.
- **One peer.** GitHub alone: the release page carries one archive,
  `rethinking-work-1.0.6.tgz`, and its `SHA256SUMS`; 1.0.5's notes gain the supersede line.

## The sample of this head

`book/` and `exercises/` are unchanged from 1.0.5, and every input of the release PDF other than
`VERSION` and the tag's date is unchanged from 1.0.5, so the body text is the text the 1.0.5 release
PDF passed with; under "Reuse evidence and stop completed checks" no new draw is made. The release PDF
built at `09a21fd` (`584ca77b…`, 211 pages, 0 compile warnings) differs in extracted text
(`pdftotext -raw`) from the 1.0.5 release PDF only at the cover's edition line and the colophon's
edition line, which now print 1.0.6 版 · 2026 年 12 月 25 日; every other line is identical
(`build/evidence/release-1-0-6/text-diff-v1.0.5-v1.0.6.txt`).

## Risks / Trade-offs

- A reader sees a new version number and date on the cover with the book text unchanged; the
  Changelog and the release notes say what changed since 1.0.5.
- A failure between publishing `dev` and `main` leaves one ref behind until the release step resumes.

## Review

The owner read the release PDF (`584ca77b…`) on 2026-12-25 and reported no finding; recorded by
`record-release` as the `[[release]]` entry with `read = 2026-12-25T05:29:28+08:00`.
