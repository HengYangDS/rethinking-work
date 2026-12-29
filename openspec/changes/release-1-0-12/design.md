## Context

See [proposal.md](proposal.md). The release follows the six steps of `docs/publication-acceptance.md`
("Release"); the previous release Change is `openspec/changes/archive/2026-12-29-release-1-0-11/`; the
book text is unchanged since 1.0.11 and only the contents is re-typeset.

## Goals / Non-Goals

**Goals:**

- Publish the 1.0.12 edition from the proved head, with the edition archive on GitHub as 1.0.11's
  release carried it.

**Non-Goals:**

- Any text change beyond the errors the sample finds and the passages they belong to.

## Decisions

- **Version 1.0.12.** The owner said 「可以发布」 on 2026-12-29 at 20:43; the contents' layout changed
  since 1.0.11.
- **The Changelog section.** `Unreleased` moving under `[1.0.12] - 2026-12-29`, with an empty
  `## [Unreleased]` left above it, as 1.0.6 to 1.0.11 kept one.
- **A new error-rate sample.** The 1.0.11 sample read the 1.0.11 text; the contents changed since, and
  every body page had been read by earlier samples and readers, so the sample is drawn from the whole
  body by the release commit's hash.
- **Who judges.** The owner reads the release PDF and is the gate.
- **One peer.** GitHub alone: the release page carries one archive, `rethinking-work-1.0.12.tgz`, and
  its `SHA256SUMS`; 1.0.11's notes gain the supersede line.

## Risks / Trade-offs

- The contents is re-typeset and page numbers shift by a few pages; the Changelog and the release notes
  say what changed since 1.0.11.
- A failure between publishing `dev` and `main` leaves one ref behind until the release step resumes.

## The sample of this head

Filled when the sample is drawn and judged.

## Review

Filled when the release PDF is read and `record-release` records it.
