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

Pending: the draw, the readers and their count are recorded here before the release.

## Risks / Trade-offs

- A reader sees rewritten chapters and the wayfinding aids; the Changelog and the release notes say
  what changed since 1.0.6.
- A failure between publishing `dev` and `main` leaves one ref behind until the release step resumes.

## Review

Pending: the owner's reading of the release PDF.
