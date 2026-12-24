## Context

See [proposal.md](proposal.md). The release follows the six steps of `docs/publication-acceptance.md`
("Release"); the previous release Change is `openspec/changes/archive/2026-12-23-release-1-0-4/`.

## Goals / Non-Goals

**Goals:**

- Publish the 1.0.5 edition from the proved head, with the edition archive on GitHub as 1.0.4's
  release carried it.

**Non-Goals:**

- Any book text or exercise change: `book/` and `exercises/` are the trees 1.0.4 shipped. A new
  error-rate sample is not drawn; the body text is 1.0.4's.

## Decisions

- **Version 1.0.5.** The owner asked 「发 1.0.5」 on 2026-12-24; the book text and exercises are
  unchanged since 1.0.4, and the repository's tooling and tests changed.
- **The Changelog section.** `Unreleased` moves under `[1.0.5] - 2026-12-24` and gains the archive
  citations of every entry, including `positive-contracts`, which had none.
- **Who judges.** The owner reads the release PDF and is the gate (O305, O306). The commands review
  and the readings recorded for 1.0.4 still cover this head's trees, which are unchanged;
  `record-release` keeps them and replaces the `[[release]]` entry.
- **One peer.** GitHub alone (O312): the release page carries one archive,
  `rethinking-work-1.0.5.tgz`, and its `SHA256SUMS`; 1.0.4's notes gain the supersede line.

## The sample of this head

`book/` and `exercises/` are unchanged from 1.0.4, and every input of the release PDF other than
`VERSION` and the tag's date is unchanged from 1.0.4, so the body text is the text the 1.0.4 release
PDF passed with; under "Reuse evidence and stop completed checks" no new draw is made. The 1.0.4
release reused the 1.0.2 sample the same way. The release PDF built at `d8e7e01` (`7082b6b8…`, 211
pages, 0 compile warnings) differs in extracted text (`pdftotext -raw`) from the 1.0.4 release PDF
only at the cover's edition line and the colophon's edition line, which now print 1.0.5 版 · 2026 年
12 月 24 日; every other line is identical (`build/evidence/release-1-0-5/text-diff-v1.0.4-v1.0.5.txt`).

## Risks / Trade-offs

- A reader sees a new version number and date on the cover with the book text unchanged; the
  Changelog and the release notes say what changed since 1.0.4.
- A failure between publishing `dev` and `main` leaves one ref behind until the release step resumes.

## Review

The owner read the release PDF (`7082b6b8…`) on 2026-12-24 and reported no finding; recorded by
`record-release` as the `[[release]]` entry with `read = 2026-12-24T17:08:09+08:00`.
