## Why

A fifth audit of the whole repository at 0219016, by a reader that had not seen it, found four points; each was
checked against the code and a small specimen before this Change:

- The split-code check anchors a block at the first body line that holds its first 24 characters. A lead-in
  sentence that names the command holds them too, so the block is taken to start at the sentence and a thin split
  goes unreported: a six-line `ollama list` block split 2/4 returns `[(1, 2, 4)]` without a lead-in and nothing
  under a page whose lead-in names the command. Four blocks of the 6a6e77e build already anchor on a lead-in
  sentence. The parted-command scan matches the same way.
- The half-width-punctuation rule misses a half-width parenthesis pair around Latin words inside Chinese prose:
  智能体(Agent)的基础。 and 用(Agent)做这件事。 pass under Vale 3.30.0, though 体( and )的 are half-width marks
  against a Chinese character.
- The avoided-word rule for 大半 needs a character after the word, so 大半 ending a heading or a list item goes
  unseen (占了大半) while 占了大半。 is flagged.
- Two archived records, the `paid-review-fixes` proposal and the `third-audit-fixes` design, still say a 头一
  whose sense its characters do not tell is left to the reader, which the paid-review Change had replaced with
  the rule's own lists.

## What Changes

- The block and parted-command scans of the split-code check match a printed body line only where it starts the
  block's line and look for each block after the last line of the block before it on its page, with cases for a
  lead-in sentence naming the command, an earlier block opening with that line, and a command wrapped before its
  24th character.
- The half-width-punctuation rule flags a half-width opening parenthesis after a Chinese character and a
  half-width pair around a short phrase followed by a Chinese character, unless the pair follows a word character
  or `#`; its cases show 智能体(Agent)的基础。 and 用(Agent)做这件事。 and keep code, full-width punctuation and
  the colon pair passing.
- The 大半 rule matches where no 年 or 天 follows, with a case ending a heading and a list item.
- The two archived sentences state the rule the code holds.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. The change makes the existing requirements hold their cases; no requirement's text changes, so
`skip_specs: true` applies.

## Impact

`publication/diagnostics/page_diagnostics.py`, `tests/test_diagnostics.py`,
`.config/checks/vale/styles/book/half-width-punctuation.yml`, `.config/checks/vale/styles/book/avoided-words.yml`,
`openspec/changes/archive/2026-12-17-paid-review-fixes/proposal.md`,
`openspec/changes/archive/2026-12-17-third-audit-fixes/design.md`, `CHANGELOG.md`. The book's text is unchanged.
