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

The goal is that the checks measure and read what their rules state. The archived proposal, design and spec
delta of `third-audit-fixes` are corrected where their wording contradicts the code, at the owner's word of
2026-12-17; the corrections are listed under Archive corrections. Not in scope: the book's text, which the
corrected checks leave as it is.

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
  then stops at the first closing fence, and prose between two blocks is read. A probe showed that Vale accepts a
  lookahead in this pattern too; the whitespace alone ends the skip at the first fence.
- 头一 adds 下 to its lookbehind, as the design's list has it; the case adds 下头一段 and checks the message of a
  found 头一. The 从 that the regex holds and the design list omitted stays.
- The practice rule adds 点 to the 一 branch's exclusions (多练一点), adds the 回 verbs the book uses (测看查溯滚传)
  to the 回 lookahead, and factors the shared lookahead out of the two branches: 下 stays excluded only after 一
  (练二下方 is a reference), and 练 only after 一 (练一练).
- The chinese-prose scenario states what the rule tells: 能碰 standing alone and 头一 before a listed measure
  word (头一回, 头一份) are flagged unless a listed character precedes it, and a 头一 before any other word
  passes. The rule does not tell by sense a 头一 it flags: 点头一次 is flagged.

## Archive corrections

In `openspec/changes/archive/2026-12-17-third-audit-fixes/`:

- `proposal.md`: the split-code bullet says the check searched from the first line onward, not from a fixed
  offset; the practice bullet has 回 right, a count standing alone passing and a word beginning 回 flagged;
  page 114's sentence sets the line of output it names in brackets.
- `design.md`: the 头一 lookbehind names 从 with 下, and `not added` no longer names 从; the shared-prefix case
  is the seventh and last lines; the loose-line count is 1,116 more words (3,949 → 5,065) on the 6a6e77e build.
- `specs/chinese-prose/spec.md`: the scenario of a word holding a replaced word's characters states the rule's
  lists, the same wording as this Change's delta.

## Risks / Trade-offs

The 回 and 头一 lists stay heuristics in both directions: a 回 verb left out of the list passes after a practice
reference, while a count 回 followed by one of the listed verbs is flagged (练三回看结果); and a 头一 after a
word whose character is left out is flagged. The corrected loose-line check measures 134 more words on the
6a6e77e build; the closest is 0.404 pt against the 0.525 pt bound.

## Review

A reader that had not seen the Change reviewed 984734b and raised seven points, each answered in the Change:

1. The `parted` scan still searched every line of the first page, so the footer could match a block's next
   line and hide a command that ends in a continuation. It now scans the page's body lines like the rest of
   the check, with a case whose footer reads 1 as the block's next line does.
2. The chinese-prose scenario said an unclear 头一 is left to the reader, while the rule flags any 头一 before a
   listed measure word that no listed character precedes (点头一次). The scenario now states the rule's lists
   and claims no sense for it.
3. A page's body dropped its last non-empty line whether or not that line was a page number, against the
   module's own reading. The last line is dropped only when all digits, with a case for a page without one.
4. Adding the 回 verbs makes a count 回 followed by a listed verb be flagged (练三回看结果). The lists stay
   heuristics in both directions; the risk section states both.
5. The Go regular-expression sentence was wrong for this Vale; the design now records the probe and that the
   whitespace alone ends the skip.
6. Tasks 1.1–1.5 are checked as their cases and gates pass.
7. The comment on the parted rule said the opposite of what the code tests; it now says the line ends in a
   continuation.

## Migration

None.

## Authority

The owner's words of 2026-12-16 to fix every point the reviews and audits confirm until a fresh audit finds
none (O318), of 2026-12-17 to run the review with GPT 6.3 Astra and Gemini 4 Neon, and of 2026-12-17 to
correct the wrong wordings still in the archived record; this Change grants no publication, release or tag
authority.
