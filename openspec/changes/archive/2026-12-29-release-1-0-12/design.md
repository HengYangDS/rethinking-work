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

Drawn by `sample.py draw` from the release commit `a4c0c11a`: pages 72-122 of the release PDF (SHA-256
`cdc4d003…`, 216 pages, 0 warnings), 51 pages, 100,878 layout characters, 43 characters by 46 lines at
10.5 pt on 16.0 pt. Every body page had been read before, so the draw is from the whole body.

Five readers read 72-81, 82-91, 92-101, 102-111 and 112-122 (1,449 units) from the PDF and the sources
at `a4c0c11a`; the session judged every item (`build/evidence/release-1-0-12/sample/parts/*/judged.md`).
Two errors counted, 4 points: p99 `book/parts/practice-agent.typ:136` said 「这两种做法…不管花费」 where
the same bullet adds step and cost caps to the Claude Code approach (1-11, 2); p105
`book/parts/verify.typ:46` said 「探针要取 S02」 where chapter 17 (「本例用 S01」, 「再核对探针 S01」,
「S01 那条探针」) and chapter 18 (「S01 是探针」) make S01 the probe and S02 the record checked by hand
(1-11, 2). Rate: 4 points in 100,878 characters = 0.40 per 10,000 (bar: 1). Wording notes were declined
and kept for the editor (A 7, B 5, C 4, D 6, E 7). `sample.py check` raised three 3-2 candidates (p79,
p90, p108), each a break at a space between English words or tokens, none counted.

The errors are repaired at `ad0a7931`: the two sentences now read 「这两种权限设置管的是可写的范围、
能不能联网和要不要询问，不管花费」 and 「核对要取 S02」. The rebuilt release PDF (SHA-256 `6864a58f…`,
216 pages, 0 warnings) prints the new text on pages 99 and 105, and its text differs from the pre-repair
PDF's only on those pages. On it the cover (1), contents (3-6; 50 entries checked against the pages they
name), reading paths (6) and colophon (216) were read: no error. The two repaired passages were read by a
fresh reader who did not write them (`build/evidence/release-1-0-12/reviewer/report.md`): no finding.

## Review

The release PDF (SHA-256 `6864a58f…`, 216 pages) was read on 2026-12-29: the cover prints 「1.0.12 版 ·
2026 年 12 月 29 日」, the colophon on page 216 prints the same edition, the contents on pages 3-6 agree
with the pages they name (49 entries; the closing group heading's page opens 「终 留给下一个人」), and
the sample of pages 72-122 found two errors, repaired at `ad0a7931` and re-read in the rebuilt PDF.
`record-release` wrote the `[[release]]` entry with verdict "no finding" and dropped the reviews read
before this release's trees. The two repaired passages were read by a fresh reader: no finding.
