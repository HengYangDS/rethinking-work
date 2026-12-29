## Context

See [proposal.md](proposal.md). The release follows the six steps of `docs/publication-acceptance.md`
("Release"); the previous release Change is `openspec/changes/archive/2026-12-28-release-1-0-10/`; the
last release whose book text changed is 1.0.10.

## Goals / Non-Goals

**Goals:**

- Publish the 1.0.11 edition from the proved head, with the edition archive on GitHub as 1.0.10's
  release carried it.

**Non-Goals:**

- Any text change beyond the errors the sample finds and the passages they belong to.

## Decisions

- **Version 1.0.11.** The owner said 「可以发布」 on 2026-12-29; the book text changed since 1.0.10 and
  the repository now pins ETHOS 0.3.0-beta.3.
- **The Changelog section.** `Unreleased` moving under `[1.0.11] - 2026-12-29`, with an empty
  `## [Unreleased]` left above it, as 1.0.6 to 1.0.10 kept one. The `rebind-ethos-0-3-0-beta-3` line,
  which the rebind lane had placed in the `[1.0.9]` section although the 1.0.9 edition shipped
  0.3.0-beta.2 and the rebind Change's proposal asked for Unreleased, moves under `[1.0.11]` and the
  `[1.0.9]` line returns to 0.3.0-beta.2.
- **A new error-rate sample.** The 1.0.10 sample read the 1.0.10 text; the text changed since. Every
  body page had been read by earlier samples and readers, so the sample is drawn from the whole body by
  the release commit's hash.
- **Who judges.** The owner reads the release PDF and is the gate.
- **One peer.** GitHub alone: the release page carries one archive, `rethinking-work-1.0.11.tgz`, and
  its `SHA256SUMS`; 1.0.10's notes gain the supersede line.

## The sample of this head

Filled after the sample is drawn and judged.

## Risks / Trade-offs

- A reader sees the rewritten chapters and a changed contents; the Changelog and the release notes say
  what changed since 1.0.10.
- A failure between publishing `dev` and `main` leaves one ref behind until the release step resumes.
- GitHub still carries the 26 pre-rewrite release tags; this release adds `v1.0.11` on the rewritten
  history, which restores `releases()` on a clone of the new history. The old tags are the
  identity-repair session's to replace once the base's release is installed.

## Review

Filled after the release PDF is read and recorded.
