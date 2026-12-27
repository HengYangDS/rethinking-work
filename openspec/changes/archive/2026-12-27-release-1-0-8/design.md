## Context

See [proposal.md](proposal.md). The release follows the six steps of `docs/publication-acceptance.md`
("Release"); the previous release Change is `openspec/changes/archive/2026-12-26-release-1-0-7/`; the
last release whose book text changed is 1.0.7.

## Goals / Non-Goals

**Goals:**

- Publish the 1.0.8 edition from the proved head, with the edition archive on GitHub as 1.0.7's release
  carried it.

**Non-Goals:**

- Any text change beyond the layout fix already in `deai-chapters-2` and the errors the sample finds and
  the passages they belong to.

## Decisions

- **Version 1.0.8.** The owner answered 「发」 on 2026-12-27 to the question whether to release; the
  book text changed in eight chapters since 1.0.7.
- **The Changelog section.** `Unreleased` moving under `[1.0.8] - 2026-12-27`, with an empty
  `## [Unreleased]` left above it, as 1.0.6 and 1.0.7 kept one.
- **A new error-rate sample.** The 1.0.7 sample read the 1.0.7 text; eight chapters changed since. Every
  body page had been read by 1.0.2's sample and its readers and 1.0.7's sample, so the sample is drawn
  from the whole body by the release commit's hash.
- **Who judges.** The owner reads the release PDF and is the gate.
- **One peer.** GitHub alone: the release page carries one archive, `rethinking-work-1.0.8.tgz`, and
  its `SHA256SUMS`; 1.0.7's notes gain the supersede line.

## The sample of this head

Drawn by `sample.py draw` from the prepare commit `59de657`, not chosen: pages 20-70, 51 pages, 100,878
layout characters. Five Claude readers read it in parts of ten to eleven pages against the release PDF
and the sources at that commit; the session judged every item; no error was counted, and 31 wording
notes were declined as errors and kept for the editor. `sample.py tally` gives 0 points over 100,878
characters: 0.00 per 10,000, against the bar of 1.0. The PDF was not rebuilt. Details are in
`build/evidence/release-1-0-8/sample/RESULT.md`.

## Risks / Trade-offs

- A reader sees rewritten chapters; the Changelog and the release notes say what changed since 1.0.7.
- A failure between publishing `dev` and `main` leaves one ref behind until the release step resumes.

## Review

The release PDF (SHA-256 `671dfbea31989ae500dbb60fe68e73e0bed83fb062bfa56f3e02ec277fcfe571`, 212
pages) was read on 2026-12-27: the cover prints 「1.0.8 版 · 2026 年 12 月 27 日」, the colophon on
page 212 prints the same edition, the contents on pages 3-4 agree with the pages they name, and the
printed blocks (the 委托样本 note and the 上手 lines) read as intended. `record-release` wrote the
`[[release]]` entry with verdict "no finding" and dropped the reviews read before this release's trees.
