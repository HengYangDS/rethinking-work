## Context

The paid review of the third audit's change (GPT 6.3 Astra and Gemini 4 Neon through open-code-review over
64a3197..225ab1f1) raised 7 and 15 points. Each point was reproduced before this Change: the two split-code
cases on a synthetic page text, the two-ideograph word and the 0.404 pt gap on the 6a6e77e build, the two-block
`#pack-code` file under Vale, and the Vale cases for 头一 and the practice rule. The review's evidence is
`build/evidence/full-audit-20261217/ocr-third-astra.json` and `ocr-third-neon.json`.

The fourth whole-repository audit, of 225ab1f, found the same loose-line length floor and one more gap: the page
report's `check` printed the split-code rule's `thin` list only and dropped `parted`, so a block split inside a
command read clean while the layout test fails it. Its report is `build/evidence/full-audit-20261217/audit-225ab1f.md`.

## Goals / Non-Goals

The goal is that the checks measure and read what their rules state. Not in scope: the archived proposal and
design of `third-audit-fixes`, whose wording slips are recorded here and not rewritten in the record, and the
book's text, which the corrected checks leave as it is.

## Decisions

- `split_code` takes a page's body as its non-empty lines between the running head and the page number. The
  block's lines are matched in order on the first page's body; where that stops, the lines left are matched in
  order on the next page's body, and the last of them is the block's last line. `above` and `below` count body
  lines. The old scan read the page number as a possible last line and searched the next page from the top, so
  `1` matched the first page's footer and `echo EOF` matched before the block's own `EOF`. The page report's
  `check` prints both lists `split_code` returns, `thin` and `parted`, so a rule it reports clean is one the
  layout test finds clean.
- `opened()` measures a word once it holds more than one ideograph, with no length floor: two ideographs give
  the denominator one, and a word of one ideograph with marks is still left out by the ideograph count.
- The pack-code skip allows whitespace around its fence: `(?s)#pack-code\(\s*```.*?```\s*\)`. The lazy `.*?`
  then stops at the first closing fence, and prose between two blocks is read. Vale reads configuration
  patterns as Go's regular expressions, so no lookahead is used.
- 头一 adds 下 to its lookbehind, as the design's list has it; the case adds 下头一段 and checks the message of a
  found 头一. The 从 that the regex holds and the design list omitted stays.
- The practice rule adds 点 to the 一 branch's exclusions (多练一点), adds the 回 verbs the book uses (测看查溯滚传)
  to the 回 lookahead, and factors the shared lookahead out of the two branches: 下 stays excluded only after 一
  (练二下方 is a reference), and 练 only after 一 (练一练).
- The chinese-prose scenario states what the rule tells: 能碰 standing alone and 头一 before a listed measure
  word (头一回, 头一份) are flagged, and an unclear 头一 is left to the reader, as the scenario before it says.

## Risks / Trade-offs

The 回 and 头一 lists stay heuristics: a 回 verb left out of the list passes after a practice reference, and a
头一 after a word whose character is left out is flagged. The corrected loose-line check measures 134 more
words on the 6a6e77e build; the closest is 0.404 pt against the 0.525 pt bound.

## Migration

None.

## Authority

The owner's words of 2026-12-16 to fix every point the reviews and audits confirm until a fresh audit finds
none (O318), and of 2026-12-17 to run the review with GPT 6.3 Astra and Gemini 4 Neon; this Change grants no
publication, release or tag authority.
