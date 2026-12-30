## Context

See [proposal.md](proposal.md). The 1.0.12 content — the `contents-spacing` layout and the two repairs the
1.0.12 sample counted (`ad0a7931`) — is on `dev` and `main` at `eff424f1`, whose release record names the
2026-12-30 PDF (`07491528…`, 216 pages). The tag `v1.0.12` at `a0f54d47` cannot build that record; ETHOS
release tags are immutable (`land --release`, `land --retag`, the reference-transaction hook and
`publish --retire` all refuse to move or delete one). The release date is the tag's date, so the tag must
be made on the day the CHANGELOG, CITATION and reading name: 2026-12-30.

## Goals / Non-Goals

**Goals:**

- Publish the 1.0.12 content as the 1.0.13 edition dated 2026-12-30, with a tag whose own tree carries a
  record that the tag builds.

**Non-Goals:**

- Any change to the book text, the sample, or the contents layout.
- Moving or deleting `v1.0.12`.

## Decisions

- **Version 1.0.13.** The owner said 「发 1.0.13」 on 2026-12-30 at 09:05; the `v1.0.12` tag cannot be
  repaired.
- **The Changelog section.** The `[1.0.12]` section becomes `[1.0.13] - 2026-12-30` with the same entry:
  1.0.12 had no release page, and the edition that ships is 1.0.13.
- **No new sample.** The book tree is unchanged since `ad0a7931` (`9b85beeb…`); the sample of pages
  72–122, its two repairs and the fresh review stand. Only `VERSION` changes the PDF's edition line.
- **The release reading.** The release PDF built at this head with `--input edition=release --input
date=2026-12-30` is read on its cover, edition line, colophon and printed blocks, and compared with the
  recorded 2026-12-30 PDF (`07491528…`), whose text differs only in the version.
- **One peer.** GitHub alone; the release page carries `rethinking-work-1.0.13.tgz` and its
  `SHA256SUMS`; 1.0.11's notes gain the supersede line pointing to 1.0.13 (2026-12-30).

## Risks / Trade-offs

- The tag must be signed on 2026-12-30; a tag made after midnight would need another dated Change.
- The tag `v1.0.12` stays on GitHub without a release page.

## Review

The release PDF built at this head with `--input edition=release --input date=2026-12-30` (SHA-256
`543d69cf…`, 216 pages, 0 warnings) was read on 2026-12-30: the cover prints 「1.0.13 版 · 2026 年 12 月 30 日」,
the colophon on page 216 prints the same edition, its extracted text differs from the 1.0.12 PDF built on the
same day (`07491528…`) only on pages 1 and 216 (the version number), and all 121 fenced blocks (307 lines)
appear whole. `record-release` wrote the `[[release]]` entry for `543d69cf…` and dropped no review. The sample
of pages 72–122, the repairs at `ad0a7931` and the fresh review stand as recorded.
