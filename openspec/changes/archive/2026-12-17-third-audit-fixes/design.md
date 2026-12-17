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
- 头一 is replaced as an ordinal (头一回 for 第一回), so the rule finds 头一 before the measure words it lists and not
  after the characters it lists that end a word in 头 (开, 里, 前, 外, 从, 上, 下, 后, 尽, 念, 势, 镜, 心). Both lists are
  heuristics: 头一 before a measure word left out of the list passes (头一两天), and 头一 after a word whose character
  is left out is flagged (点头一次). Adding each character in turn (开, 里, 前, 外, then 回, 点, 抬) never ends,
  since any word ending in 头 can precede 一; a 头一 whose sense is not told by its characters is left to the reader.
  担着 keeps a lookbehind for the few words that hold it (承担, 分担, 负担, 重担). The practice rule keeps 练 from
  counting where it is a word: after 一 or another number come the measure words and spans of time the rule names, 回
  is a count where it stands alone (练一回) and not where it begins a word (回到, 回头), and 下 is left out only after
  一, since 练二下方 is a reference.
- The loose-line check measured words of ideographs alone until a7e3463 (2026-11-24), which narrowed it to words that
  hold two runs of ideographs so that a word holding one ideograph and marks was not measured; the narrowing also
  dropped the plainest case. The rule now measures a word once it holds more than one ideograph, in one run or in
  several, `sum(len(run) for run in ideographs.findall(text)) > 1`: words of ideographs alone and words with marks in
  one run are measured again, and a word of one ideograph with marks stays unmeasured.
- Page 114's sentence now sets the line of output it names in brackets, after 第二次记为失败. Set alone in the book's
  layout, the paragraph opens no line; the four other wordings tried either kept the opened line or read as two colon
  clauses.
- The split-code check takes a block as whole on its first page only when its lines follow in order there. The last
  line is not looked for from a fixed offset below the first: a heredoc's first line names its closing word too, and
  the printed page sets a blank line between the code's lines, so a line at that offset can be another line whose
  first 24 characters agree with the last one's.
- `[build-system]` and `[tool.hatch.version]` go. uv never builds the project (`package = false`); ETHOS reads
  `[build-system].requires` only as a list of distribution names and reads no hatch version table. The `dynamic` list
  stays: uv refuses a `[project]` table that neither states a version nor names it dynamic (checked).
- The 第 rule stays as it is. The specification asks that a number keep 第 before it, and gives 第 2～3 周; the 17
  lines that end with 第 before a Chinese numeral are mostly `chapref` output, which the specification does not name.
  Boxing Chinese numerals with 第 too changes line breaks across the book, and the week rule alone once moved it past
  its ceiling of 200 pages; the audit gave it as a nicety, and it needs its own decision with a build.

## Risks / Trade-offs

头一 is a heuristic in both directions; the cases hold 头一件, 头一回 and 头一份, and 念头一次次 passes. The corrected
loose-line check measures 1,116 more words (3,949 → 5,065) on the 6a6e77e build; none opens there, and future text
set between two commands or holding marks may need a rewording as page 114's did. A measure word left out of the practice rule's
lists is read as a reference, and 练 before a word that is neither a measure word nor a reference is flagged.

## Review

A reader that had not seen the Change reviewed 6a6e77e and raised six points, each answered in the Change:

1. The measure words and the lookbehind for 头一 were incomplete, and the text claimed 头一 is not found after a word
   ending in 头. The lists now hold 周张篇种趟遭部 and 念势镜心; the comment, this design and the cases say what the
   lists hold, with 头一份 and 念头一次次.
2. `会` and `回` in the practice rule let 练一会用到这个文件 and 练二回到上一章 pass. `会` is excluded only as 会儿, 回
   only where it is a count and not where it begins a word; 道套场轮些身 join the measure words, with cases.
3. Printed code lines are set apart by blank lines, so the last line looked for from `first + len(wanted) - 1` could
   be another line sharing its first 24 characters. The whole block is now told by its lines following in order; the
   cases set blank lines between code lines and add a split whose seventh and last lines agree in their start.
4. A word with marks and one run of ideographs went unmeasured, against the scenario the specification states. The
   condition is now more than one ideograph, in one run or several; 1,116 more words are measured on the 6a6e77e
   build, and none opens.
5. The layout requirement's SHALL named a table and a sample box but not a code block. It now names the code block.
6. 担着 was still flagged in 这个重担着实不轻. The lookbehind now excludes 重, with a case.

## Migration

None.

## Authority

The owner's words of 2026-12-16 to fix every point the reviews and audits confirm until a fresh audit finds none
(O318); this Change grants no publication, release or tag authority.
