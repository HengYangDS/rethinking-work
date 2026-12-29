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

Drawn by `sample.py draw` from the release commit `8f547f5a`: pages 38-88 of the release PDF (SHA-256
`1a0aad6e…`, 217 pages, 0 warnings), 51 pages, 100,878 layout characters, 43 characters by 46 lines at 10.5 pt on
16.0 pt. Every body page had been read before, so the draw is from the whole body.

Five readers read 38-47, 48-57, 58-67, 68-78 and 79-88 (1,450 units) from the PDF and the sources at `8f547f5a`;
the session judged every item (`build/evidence/release-1-0-11/sample/parts/*/judged.md`). No error was counted: 0
points in 100,878 characters = 0.00 per 10,000 (bar: 1). Wording notes were declined and kept for the editor (A 5,
B 9, C 8, D 6, E 7). `sample.py check` raised seven 3-2 candidates (p47, p51, p55, p56, p63, p69, p80), each a
break at a space between English words or tokens, none counted.

No error was counted, so nothing was repaired and the release PDF stands as built. On it the cover (1), contents
(3-6; 50 entries checked against the pages they name), reading paths (7) and colophon (217) were read: no error.

## Risks / Trade-offs

- A reader sees the rewritten chapters and a changed contents; the Changelog and the release notes say
  what changed since 1.0.10.
- A failure between publishing `dev` and `main` leaves one ref behind until the release step resumes.
- GitHub still carries the 26 pre-rewrite release tags; this release adds `v1.0.11` on the rewritten
  history, which restores `releases()` on a clone of the new history. The old tags are the
  identity-repair session's to replace once the base's release is installed.

## Review

The release PDF (SHA-256 `1a0aad6e…`, 217 pages) was read on 2026-12-29: the cover prints 「1.0.11 版 · 2026 年 12 月
29 日」, the colophon on page 217 prints the same edition, the contents on pages 3-6 agree with the pages they name
(49 entries; the closing group heading's page opens 「终 留给下一个人」), and the sample of pages 38-88 found no
error. `record-release` wrote the `[[release]]` entry with verdict "no finding" and dropped the reviews read before
this release's trees. No error was counted and nothing was repaired, so no fresh review of repairs followed (as
in 1.0.8).
