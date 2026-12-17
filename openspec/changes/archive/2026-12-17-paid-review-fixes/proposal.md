## Why

A paid review of the third audit's change at 225ab1f (64a3197..225ab1f1) with GPT 6.3 Astra and Gemini 4 Neon
raised 7 and 15 points; each was checked against the code, the 6a6e77e build or a specimen before this Change:

- The split-code check reads the page number and the running head as lines of a block: a block that ends in `1`
  alone on the next page matches the first page's footer and passes as whole, and a healthy 4/4 heredoc split
  whose continuation page begins `echo EOF` is reported as 1 line below instead of 4. The page report's check
  prints the `thin` list only and drops the `parted` list, so a block split inside a command reads clean there.
- The split-code check's command scan still reads every line of the first page, so a footer that equals the
  block's next line hides a command that ends in a continuation; and a page's body drops its last non-empty
  line whether or not that line is a page number, against the module's own reading.
- The loose-line check keeps `len(text) > 2`, so a two-ideograph word set between two inline commands is not
  measured, against the rule's comment that a word is measured once it holds more than one ideograph. The
  6a6e77e build holds 134 such words; none opens past the bound (the largest 0.404 pt against 0.525 pt).
- The prose check's `#pack-code` skip runs past a first closing fence that has a space before its parenthesis to
  the next block's, hiding the prose between them.
- 头一's lookbehind lacks 下, which the design names, and 多练一点 is flagged; 回 verbs the book uses (回测, 回看,
  回查) are read as the count 回, and the practice rule repeats its shared lookahead in both branches.
- The chinese-prose scenario says the rule flags a replaced word standing alone; 头一 is flagged only before the
  measure words the rule names.
- Comments and tests: the shared-prefix case says the sixth line shares a prefix where it is the seventh; the
  loose-line cases lack a two-ideograph word, a one-ideograph word with marks and a word in two runs; the
  split-code cases lack the whole-block counterpart and the next-page cases; the pack-code case does not show
  code inside the call skipped.

The archived proposal, design and spec delta of `third-audit-fixes` also drew wording points that contradict
the code; they are corrected in place, at the owner's word of 2026-12-17.

## What Changes

- The split-code check reads a page's body as its lines after the running head with a final all-digit page
  number dropped, follows a split block's lines in order onto the next page, scans a parted command among
  those lines, and the page report prints both its `thin` and its `parted` list.
- The loose-line check measures a word of two ideographs among the words of more than one ideograph.
- The pack-code skip stops at the first closing fence, whatever whitespace stands around the fence, with a case
  that prose between two blocks is read and code inside a call is not.
- 头一 passes after 下; the practice rule passes 多练一点 and reads words beginning 回 (回测, 回看, 回查) as
  references.
- The chinese-prose scenario names the contexts the rule distinguishes.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `chinese-prose`: the scenario of an ordinary word holding a replaced word's characters names what the rule
  flags (能碰 standing alone, and 头一 before a listed measure word, unless a listed character precedes it; a
  头一 before any other word passes) and claims no sense for it.

## Impact

`publication/diagnostics/page_diagnostics.py`, `tests/test_diagnostics.py`, `.config/checks/vale/vale.ini`,
`.config/checks/vale/tests/book.test.yml`, `.config/checks/vale/styles/book/decided-terms.yml`,
`.config/checks/vale/styles/book/derived-practice-references.yml`, `openspec/specs/chinese-prose/spec.md` (at
archive), the archived `openspec/changes/archive/2026-12-17-third-audit-fixes/` (`proposal.md`, `design.md`,
`specs/chinese-prose/spec.md`) and `CHANGELOG.md`. The built edition does not change: the new measurements find
nothing on the current book.
