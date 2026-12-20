## Context

See [proposal.md](proposal.md). The release follows the six steps of `docs/publication-acceptance.md` ("Release"); the
previous release Change is `openspec/changes/archive/2026-12-20-release-1-0-2/`.

## Goals / Non-Goals

**Goals:**

- Publish the 1.0.3 edition from the proved head, with the edition archive on the one peer, GitHub, as 1.0.2's
  release carried it. The archive carries the corrected exercises of `review-remediation`.

**Non-Goals:**

- Any book text change: `book/` is the tree 1.0.2 shipped (`2ace07d2…`).
- A new error-rate sample. The release PDF's body text is the text 1.0.2 shipped; the 1.0.2 sample stands for it
  (see below).

## Decisions

- **Version 1.0.3.** The owner asked 「用新构建的 PDF 打新版本？」 on 2026-12-21; the number is the next patch release
  after 1.0.2, whose book text is unchanged.
- **The Changelog section states `review-remediation`.** `Unreleased` is empty at this head; the `[1.0.3]` section
  states what reached readers since 1.0.2, dated the day the tag is made, and cites the Change at its archive path.
- **The release PDF is read before the tag**, built at this head with the release inputs the tag will give it
  (edition `release`, the tag's date); after the tag, the tag event's build is compared with it by hash. Its body
  text is 1.0.2's; its cover and edition line print 1.0.3, and its metadata carries version 1.0.3 and the tag's
  date.
- **Who judges.** The owner reads the release PDF and is the gate (O305, O306). The commands review of this head's
  trees is recorded at `654894d` (read 2026-12-20T22:14:02+08:00, blocks against `v1.0.2`, covering the book and
  exercises trees, the reader notes and the Python line), and the reading of the `book/` tree is the one recorded at
  `42affe3`; the release reading is the owner's.
- **One peer.** GitHub alone (O312): the release page carries one archive, `rethinking-work-1.0.3.tgz`, and its
  `SHA256SUMS`; the previous release's note gains the supersede line.

## The sample of this head

`book/` and every input of the release PDF other than `VERSION` and the tag's date are those of 1.0.2, so the PDF's
body text is the text the 1.0.2 release PDF (`a19f0edd…`, 211 pages) passed with. The 1.0.2 sample read 51 pages (30
to 80), 100,878 layout characters, counted five errors (10 points, 0.99 per 10,000, pass) and every one was repaired
in `197053e` before that release; `build/evidence/release-1-0-2/sample/`. Under "Reuse evidence and stop completed
checks" the result stands for the same text and no new draw is made. The cover and edition line are read on this
release's PDF with the release reading. The release PDF built at `9f51c9e` (`d85f2381…`, 211 pages, 0 compile
warnings, no page-diagnostics finding) differs in extracted text (`pdftotext -raw`) from the 1.0.2 release PDF
only at the cover's edition line and the colophon's edition line, which print 1.0.3 版 · 2026 年 12 月 21 日;
every other line is identical (`build/evidence/release-1-0-3/text-diff-v1.0.2-v1.0.3.txt`).

## Risks / Trade-offs

- A reader who quotes the book sees a new version number and date on the cover while the text is unchanged; the
  Changelog and the release notes say that the exercises and the repository are what changed.
- The tag is cut on `main` after `dev` is published; a failure between the two publications leaves one peer behind
  until the release step resumes, which the tag's job does not repair.
