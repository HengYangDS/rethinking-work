## Context

See [proposal.md](proposal.md). The release Change `release-1-0-12` was archived at `a0f54d47` and its
tag `v1.0.12` was created at 00:18:34 +08:00 on 2026-12-30. `publication/justfile`'s `edition_inputs`
reads a clean checkout of the tagged commit as the release edition dated by the tag's signature block
(`%(taggerdate:short)` = 2026-12-30), so the tag builds a PDF whose edition line reads 2026 年 12 月 30 日.

## Goals / Non-Goals

**Goals:**

- Make the release record, the Changelog, the Citation and the tag agree on the edition date 2026-12-30.

**Non-Goals:**

- Any change to the book text, the sample, or the contents layout.

## Decisions

- **The edition date is the tag's date (2026-12-30).** The repository dates the release edition by its
  signed tag; backdating the tag or keeping a 2026-12-29 edition would contradict the tag's own record.
- **Re-read the rebuilt PDF.** The release reading must name the PDF the tag builds (`07491528…`), so the
  rebuilt PDF's cover and colophon are read, and its body text is checked against the sampled PDF's.
- **Move the tag with `ethos land --retag`.** The tag already on GitHub names `a0f54d47`; after the new
  head lands and closes out, the tag is re-created at that head from the original tag object.

## Risks / Trade-offs

- The GitHub tag `v1.0.12` moves from `a0f54d47` to the new head before any release page exists; the tag
  push runs are re-read on the new head.
- The sample of pages 72-122 was read on a PDF built with 2026-12-29; only the cover and colophon date
  differ, and the body text is compared page by page.

## Review

The release PDF built with `--input edition=release --input date=2026-12-30` (SHA-256 `07491528…`, 216
pages, 0 warnings) was read on 2026-12-30: the cover prints 「1.0.12 版 · 2026 年 12 月 30 日」, the
colophon on page 216 prints the same edition, and its extracted text differs from the sampled PDF's only
on pages 1 and 216. `record-release` wrote the `[[release]]` entry for `07491528…` and dropped no review.
The sample of pages 72-122, the repairs at `ad0a7931` and the fresh review stand as recorded.
