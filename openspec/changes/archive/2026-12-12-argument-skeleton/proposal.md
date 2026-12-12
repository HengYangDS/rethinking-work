# Proposal

## Why

The edition is measured against 44 written criteria by readers of two model families (the criteria specification,
sixth draft, kept with the measurement's evidence). The two measurements of 0.2.12 left six criteria of one root cause
unmet or split:

- 意1: part three's answer stops at the model's six properties and does not lead back to the definition of work or to
  the four facts of chapter 3.
- 意3: parts two, three and four each return to the book's central tension with one side only (making is fast and
  cheap; understanding still takes time, no longer comes with the making, and stays with a person).
- 构2: no part ends with a sentence that leads to the next part's question, and the title pages of parts three and six
  say only that the part may be read early or alone.
- 构4: chapter 3 states 「工作可以交给它，责任却交不出去」 two paragraphs before the convention 「谁决定，谁负责」, which
  the same page names as one of that conclusion's two grounds.
- 读5: no part's title page says what the reader should know first and what the reader can do after it.
- 构6: the closing gives a general practice but never tells the reader what to do next; one family accepts it, the
  other does not.

The common cause is that the argument's skeleton is left for the reader to supply: how the parts join, what each part
equips the reader to do, how part three rests on chapter 3, and what the reader does after the last page. The author
decided on 2026-12-12 to revise the book by root-cause groups, one Change per group, and to retest only the criteria
each group touches; this is the first group.

## What Changes

- `book/manuscript.typ`: each of the six part hints states what the reader should know first and what the part lets
  the reader do; the hints of parts three and six also take up the previous part.
- The last chapter of each of parts one to five ends with a sentence that leads from the part's answer to the next
  part's question, in that question's own words: at the end of chapter 3's last paragraph, and as a closing
  paragraph of each of the four practice chapters.
- The openings of parts two, three and four state both sides of the central tension in one paragraph.
- Part three ties its two summary points to chapter 3's facts (分寸 and 显性) and its arrangement rule to the four
  conditions that a result must meet.
- Chapter 3 states the convention before the conclusion that rests on it.
- The closing tells the reader the next step, drawn from chapters 4 and 31.
- Chapter 3 and practice four give back the lines they gain by shortening paragraph tails, so that no chapter grows by
  a page.

Every new sentence is derived from definitions, facts and conclusions the book already states; nothing new is claimed.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. This is an editorial revision of the manuscript; it changes no requirement of `book-argument`,
`manuscript-structure` or `chinese-prose`.

## Impact

Ten manuscript files under `book/`, and the commands review and the reading recorded in
`publication/acceptance/reviews.toml`. The edition keeps at most 200 pages and no chapter gains a page. No layout, test
or exercise changes. The criteria the revision is predicted to turn, and the criteria it must not disturb, are listed in
the design; the retest is dispatched by the measuring session after this Change lands on dev.
