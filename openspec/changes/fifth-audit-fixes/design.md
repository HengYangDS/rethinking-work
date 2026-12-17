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
  parted-command scan, which takes the whole command line rather than its 24-character prefix. A case adds a
  lead-in sentence naming `ollama list` above a six-line block split 2/4.
- The half-width-punctuation rule adds two patterns: `\p{Han}\(` for a half-width opening parenthesis after a
  Chinese character, and `(?<![\w#])\([^()\n]{1,60}\)\p{Han}` for a half-width pair around a short phrase
  followed by a Chinese character. The lookbehind keeps a Typst inline expression such as `#(book-pack)中` from
  being flagged. The existing case's `见(路径)` now reports `见(` instead of `(路`; the cases add the two
  sentences the audit ran.
- The 大半 rule becomes `"大半(?![年天])"`: the negative lookahead lets the word end a block while 大半年 and
  大半天 still pass. Its case's message becomes `'大半'`.
- The archived `paid-review-fixes` proposal and `third-audit-fixes` design say what the paid-review Change
  made the scenario say: 头一 before a listed measure word is flagged unless a listed character precedes it, and
  a 头一 before any other word passes.

## Risks / Trade-offs

A very short printed body line that starts a block line could match an earlier line of the page; the anchor is
the first such line. A half-width pair around a phrase of more than 60 characters is not matched by the second
pattern, though a Chinese character before its `(` is still flagged by the first.

## Migration

None.

## Authority

The owner's goal of 2026-12-16 to fix every confirmed point until a fresh audit finds none (O318); the
audit's brief is `build/evidence/full-audit-20261217/brief-fifth.md`. This Change grants no publication,
release or tag authority.
