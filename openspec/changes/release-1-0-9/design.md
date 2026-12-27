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

To be filled after the draw and reading.

## Risks / Trade-offs

- A reader sees rewritten chapters; the Changelog and the release notes say what changed since 1.0.8.
- A failure between publishing `dev` and `main` leaves one ref behind until the release step resumes.

## Review

To be filled after the release PDF is read.
