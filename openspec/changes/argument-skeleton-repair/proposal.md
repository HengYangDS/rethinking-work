# Proposal

## Why

Group 1 of the book revision (Change `argument-skeleton`, archived 2026-12-12) was retested on its dev head `cc33b2c`
by fresh readers of both model families. The Change missed (criteria specification, sixth draft, section 8 item 4):

- 构4 stayed unmet. The convention on page 14 now precedes its conclusion, but two other conclusions name a later
  chapter as their ground: page 45 (「效果见第十七章」) and page 113 (「按第二十三章的说法，就必须有人验收」).
- 意1 split: one family found part three's chain still stopping at the model's properties, because page 43 says each
  point 「对应」 a fact of chapter 3 instead of deriving it.
- 构6 split on its first item: the closing lists the six parts' questions, not their answers.
- 文3 turned to unmet: the five new part endings share one pattern (「……，是第N部的问题」), and four first chapters open
  with another (「X讲……；这一部讲……」).
- 文1 turned to unmet: three new sentences need a second reading (page 43 「对应得出“分寸”的那件事实」, page 93
  「那一部所讲的那类工作」, page 178 「问不到的地方」 after the sentence inserted before it).

The section requires the cause to be found before anything is added. It was found in the edit for all of these except
构6's first item, which five of six earlier readings judged present; the objection still has substance, and the
paragraph is rewritten. This Change repairs group 1; a second miss stops all groups.

## What Changes

- The five part endings and the five first-chapter openings each take their own sentence form. The openings state the
  previous part's conclusion and no longer say 「这一部讲……」, which the part title page already asks.
- Page 43 derives each of part three's two points from the fact chapter 3 adds for 分寸 and for 显性.
- Page 45 states its ground (the sixth property varies with the rules given beforehand, said on page 43) before the
  remedy and calls chapter 17's run an example; page 113 grounds 「必须有人验收」 in chapter 3's 着落 and points to
  chapter 23 for who accepts.
- The closing composes the six answers into one picture of the reshaped work.
- Page 15 names where the four hard problems were listed, page 16 separates its two kinds of step, page 93's hint
  drops 「那一部所讲的那类工作」, and page 178 says 「没有人过问的地方」.

Every new sentence restates what the book already says; nothing new is claimed.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. This is an editorial revision of the manuscript; it changes no requirement of `book-argument`,
`manuscript-structure` or `chinese-prose`.

## Impact

Thirteen files under `book/`, and the commands review and the reading recorded in
`publication/acceptance/reviews.toml`. The edition keeps at most 200 pages and no chapter gains a page. No layout, test
or exercise changes. The retest covers 意1, 构4, 构6, 文1 and 文3 and the criteria these pages carry; it is dispatched by
the measuring session after this Change lands on dev.
