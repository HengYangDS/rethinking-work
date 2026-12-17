## Context

The audit's report is local evidence (`build/evidence/full-audit-20261217/audit-1b4ce5b.md`). Each point was checked
before this Change: the `#pack-code` skip with a probe file under the current and the corrected configuration; the
loose-line rule with and without the change over the 8f501c3 build (none before, page 114 alone after); the word rules
with Vale 3.30.0 on correct and wrong sentences; the split-code rule on a synthetic heredoc and a plain block split
seven and one; the build tables with `uv lock --check` and `uv sync --locked --offline --no-build --dry-run` on a copy
without them.

The second audit's design named five lines with a `<label>` that Vale read as HTML. That cause was wrong: those five
lines follow a `#pack-code` block, and a one-line `#tabref(<table-runs>, …)` holding a replaced word is found.

## Goals / Non-Goals

The goal is that the checks read and measure what the specifications say they do. Not in scope: the book's text
beyond the one sentence that the corrected loose-line check finds, and the exercises.

## Decisions

- `BlockIgnores = (?s)#pack-code\(```.*?```\)` skips the whole call. Vale already skips the code inside it; the point is
  that the closing ` ```) ` no longer opens a fence. Markdown's reading of a fence is Vale's, not the repository's,
  so the case that proves it reads prose after a `#pack-code` block, which fails under the old configuration.
- 头一 is replaced as an ordinal (头一回 for 第一回), so the rule now names that: it finds 头一 before a measure word
  and not after a word ending in 头. Adding the characters before it one at a time (开, 里, 前, 外, then 回, 从, 点, 抬)
  would never end: any word ending in 头 can precede 一. The lookbehind keeps 开里前外从上后尽 for the cases where such a
  word is followed by a measure word (开头一段). 担着 keeps a lookbehind, as the words that hold it are few (承担, 分担,
  负担). The practice rule adds 练 and spans of time after 一, and spans of time after the other numbers.
- The loose-line check measured words of ideographs alone until a7e3463 (2026-11-24), which narrowed it to words that
  hold two runs so that a word of marks and one ideograph was not measured; the narrowing also dropped the plainest
  case. A word of ideographs alone is one run and is measured again; a word holding marks still needs two runs.
- Page 114's sentence now sets the line of output it names in brackets, after 第二次记为失败. Set alone in the book's
  layout, the paragraph opens no line; the four other wordings tried either kept the opened line or read as two colon
  clauses.
- The split-code check looks for the last line from the place it can first stand, `first + len(wanted) - 1`. A block
  cannot end above its own length.
- `[build-system]` and `[tool.hatch.version]` go. uv never builds the project (`package = false`); ETHOS reads
  `[build-system].requires` only as a list of distribution names and reads no hatch version table. The `dynamic` list
  stays: uv refuses a `[project]` table that neither states a version nor names it dynamic (checked).
- The 第 rule stays as it is. The specification asks that a number keep 第 before it, and gives 第 2～3 周; the 17
  lines that end with 第 before a Chinese numeral are mostly `chapref` output, which the specification does not name.
  Boxing Chinese numerals with 第 too changes line breaks across the book, and the week rule alone once moved it past
  its ceiling of 200 pages; the audit gave it as a nicety, and it needs its own decision with a build.

## Risks / Trade-offs

头一 is now found only before a measure word, so 头一 set before another word passes; the book used it as an ordinal
before a measure word, and the cases hold 头一件, 头一回 and 头一份. The corrected loose-line check measures 450 words it
skipped; one of them opened, and future text set between two commands may need a rewording as page 114's did.

## Migration

None.

## Authority

The owner's words of 2026-12-16 to fix every point the reviews and audits confirm until a fresh audit finds none
(O318); this Change grants no publication, release or tag authority.
