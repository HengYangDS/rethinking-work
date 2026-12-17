## Context

The fifth whole-repository audit, of 0219016, by a reader that had not seen the repository
(`build/evidence/full-audit-20261217/audit-0219016.md`), found four points. Each was reproduced before this
Change: the split-code anchor on a synthetic page text, the punctuation pair and the 大半 at a block end under
Vale 3.30.0, and the two archived sentences in the repository.

## Goals / Non-Goals

The goal is that each check finds what its rule states and the archived record describes the rule the code
holds. Not in scope: the book's text, which the checks leave as it is, and the archived record's own history.

## Decisions

- `split_code` matches a printed body line to a block line only when the body line starts the block line
  (`raw_line.startswith(printed_line)`), not when the block line's first 24 characters occur anywhere in it. A
  printed line starts its block line because a long line wraps; a lead-in sentence that names the command is not.
  The same match is used for the lines in order on the first page, the lines left on the next page, and the
  parted-command scan, which takes the whole command line rather than its 24-character prefix. A block's first
  line is looked for only after the last line found for the block before it on the same page, and a split
  block's last line bounds the blocks on the next page; before this, a block above that opens with a prefix of
  the next block's first line, or with the same line, anchored the next block on its own page. Cases add a
  lead-in sentence naming `ollama list` above a six-line block split 2/4, a one-line block `ollama list` above a
  block opening `ollama list --verbose`, two blocks opening `def export_rows(rows):`, and a command whose
  printed line wraps before its 24th character.
- The half-width-punctuation rule adds two patterns: `\p{Han}\(` for a half-width opening parenthesis after a
  Chinese character, and `(?<![\w#])\([^()\n]{1,60}\)\p{Han}` for a half-width pair around a short phrase
  followed by a Chinese character. The lookbehind keeps a Typst inline expression such as `#(book-pack)中` from
  being flagged; it also passes a pair right after a letter, digit or underscore (`用Python(3.12)跑一遍。`),
  which the rule comment, the cases and the risk section state, because an exclusion of `#word(` alone would
  flag `#(book-pack)中` and `#(book-author)所` (probed under Vale 3.30.0). The existing case's `见(路径)` now
  reports `见(` instead of `(路`; the cases add the two sentences the audit ran and `使用 (Agent)的接口。`.
- The 大半 rule becomes `"大半(?![年天])"`: the negative lookahead lets the word end a block while 大半年 and
  大半天 still pass. Its case's message becomes `'大半'`.
- The archived `paid-review-fixes` proposal and `third-audit-fixes` design say what the paid-review Change
  made the scenario say: 头一 before a listed measure word is flagged unless a listed character precedes it, and
  a 头一 before any other word passes.

## Risks / Trade-offs

A block's first line is anchored on the first body line after the block before it that starts it; a block whose
first page holds none of its lines, a block out of raw order with another on its page, or a block spanning three
pages is not examined. A half-width pair around a phrase of more than 60 characters is not matched by the second
pattern, though a Chinese character before its `(` is still flagged by the first; a pair after a Latin word
(`Smith(2020)的研究`) passes with it.

## Review

A reader that had not seen the Change reviewed e693e7d and raised six points, each answered in the Change:

1. `starts(want, printed) = want.startswith(printed)` let an earlier body line that is a strict prefix of a
   block's first line serve as its anchor: a one-line block `ollama list` above a six-line block opening
   `ollama list --verbose` split 2/4 returned no split. A block now starts only after the last line of the block
   before it on its page, with a case.
2. Two blocks opening with the same line (as `def export_rows(rows):` in `book/parts/practice-doing.typ`) let
   the second block anchor on the first, still returning no split, and the CHANGELOG claimed more than the diff
   gave. The same cursor answers it; a case is added and the entry is narrowed.
3. The wrap and parted scan had no case: reverting the parted line to its 24-character prefix, or replacing the
   prefix test with equality, left the cases passing. A case adds a command wrapped before its 24th character and
   ending in a continuation, and the CHANGELOG says only what is shown.
4. The second new Vale pattern had no positive case. One adds `使用 (Agent)的接口。` reporting `'(Agent)的'`.
5. The lookbehind `(?<![\w#])` also passes a pair after a letter or digit (`用Python(3.12)跑一遍。`), while the
   rule comment stated decidability without that limit. A narrower exclusion of `#word(` alone would flag
   `#(book-pack)中` and `#(book-author)所`; the lookbehind stays, and the comment, the decision above, a passing
   case and the risk section state the exemption.
6. The comment on the lead-in case said the block's lines are matched where they start the printed line; it now
   says where the printed line starts them.

## Migration

None.

## Authority

The owner's goal of 2026-12-16 to fix every confirmed point until a fresh audit finds none (O318); the
audit's brief is `build/evidence/full-audit-20261217/brief-fifth.md`. This Change grants no publication,
release or tag authority.
