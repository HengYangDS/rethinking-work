# Design

## Context

The retest of group 1 on `cc33b2c` (two families, seven readers each, 2026-12-12 18:42 to 20:05) read the pages this
group had changed and the criteria they carry. Its findings, and where the cause lies:

| Criterion | Finding                                                                                                          | Pages       | Cause                                                                                 |
| --------- | ---------------------------------------------------------------------------------------------------------------- | ----------- | ------------------------------------------------------------------------------------- |
| 构4       | Two conclusions name a later chapter as their ground: 「效果见第十七章」, 「按第二十三章的说法，就必须有人验收」 | 45, 113     | Old text of the same root cause, not reported by the two baseline measurements        |
| 意1       | Part three's two points 「对应」 chapter 3's facts; a correspondence is not a derivation                         | 43          | The edit stated the link without the step                                             |
| 构6 ①     | The closing lists the six parts' questions, not their answers                                                    | 178         | Untouched text, judged present in five of six earlier readings; the objection stands  |
| 文3       | Five endings 「……，是第N部的问题」; four openings 「X讲……；这一部讲……」                                          | 16–175      | The edit gave every part ending one form; the openings repeat the ending and the page |
| 文1       | 「对应得出“分寸”的那件事实」; 「那一部所讲的那类工作」; 「问不到的地方」 after the inserted sentence             | 43, 93, 178 | New or newly ambiguous sentences of the edit                                          |

The readers also flagged page 15 (「前面那四个棘手的问题」 under the 「四类事」 just above) and page 16 (two kinds of
step joined by commas); both are old text on the chapter this group edits, and each takes a word to mend.

## Goals / Non-Goals

- Goal: the five criteria above are met, and none that the retest found met is disturbed: 意2, 意3, 意4, 意6, 意7,
  构1, 构2, 构5, 读5, 读6, 文4, and the gates 门2 to 门4.
- Goal: every new sentence restates what the book already says.
- Non-goal: the other eight groups' criteria, the layout, the tests and the exercises.

## Decisions

1. **Endings and openings each take their own form (文3, 构2).** 构2 asks each part to open on the previous part's
   conclusion and to end on the next part's question; 文3 counts a repeated sentence pattern once per use. The five
   endings keep the next part's question in its own words and vary the frame: a question the next part starts from
   (part one), 「由第三部回答」 (two), 「第四部接着问」 (three), 「怎样做到，第五部来讲」 (four), 「第六部回到一个人」
   (five). The first chapters of parts two to six state the previous part's conclusion in their own words and drop
   「这一部讲……」, which the part title page already asks: part one's conclusion with its citation (two), the work
   left to a person by part two's five questions (three), part three's two points (four), what one person with an
   agent can finish (five), the people a group's practice rests on (six). Parts two, three and four keep both sides of
   the tension in one paragraph (意3).
2. **Page 43 derives (意1, 文1).** Each point names the condition whose added fact it uses — 「“分寸”一条所补的事实」,
   「“显性”一条所补的事实」, chapter 3's own phrase for a fact (「各补充一件事实」) — and takes the step: an agent's
   doing is a doing, so its result is checked; handing work to it is a passing, so what it cannot look up is written
   out for it.
3. **Grounds before conclusions (构4).** Page 45 states 「第六条既然随事先给的规则而变」 — page 43 says the sixth
   tendency depends on the rules given beforehand — and calls chapter 17's run an example, the role page 43 gives to
   every run cited. Page 113 grounds acceptance in chapter 3's 着落 (someone understands and answers for it) and names
   chapter 23 for who accepts.
4. **The closing composes the answers (构6 ①).** The paragraph that listed six questions now states each part's
   answer in the words the book uses for it — four conditions; five questions before acting; what must hold is moved
   to checks the model does not judge; a delegation out, a check against the record back; division by problem domain,
   review, records and checks; one step in every task done in person — and calls them together the reshaped work.
5. **Small clarifications (文1).** Page 15 says 「本章开头那四个棘手的问题」; page 16 puts a semicolon between its two
   kinds of step; page 93's hint names the part it follows like the others; page 178 says 「没有人过问的地方」, the
   sense the sentence had before the next-step sentence was placed in front of it, and 「近年一项调查报告，对……」, which
   a reader took first as a noun, reads 「近年一项调查显示，知识工作者对……」.
6. **Pages.** Chapter 3's last text page and practice two's last page are full; the edits there keep their length.
   The closing fits one page only with its own lines: the second draft built at 201 pages, the closing two lines over.
   The composed paragraph was cut to three lines (part five's answer in the three words practice four's last paragraph
   uses for it: 分工、评审、沉淀), and the paragraph on the bottleneck gives back a line by words that add nothing
   (「这一环」「可以」「为它」). The build of the third draft has 200 pages, no compiler warning, every chapter its page
   count, and the closing one line under its base.

The replacements are kept as exact old/new pairs in the measuring session's evidence and applied with the repository
family's existing all-or-nothing replacement driver; no new tool is involved.

## Risks / Trade-offs

- [The varied frames may still be read as one pattern] → each frame is a different construction (a question, an
  agent, a verb of answering), and the openings no longer restate the endings; the retest's sample reader counts them.
- [The closing has about two lines to spare] → the composed paragraph keeps each answer to a clause; the build checks
  that the closing stays on one page.
- [构6 and 意4 move between readings] → spec section 8 item 3: a disagreement on an unstable item is first traced to
  the instrument or the edit before it counts as a miss.
- [A second miss stops all nine groups] → spec section 8 item 4; the author decides what follows.

## Predictions

- To met in both families: 构4, 意1, 文1, 文3; 构6 (unstable, spec section 8 item 3).
- To stay met: 意2, 意3, 意4 (unstable in the GPT family), 意6, 意7, 构1, 构2, 构5, 读5, 读6, 文4; gates 门2 to 门4
  (new sentences only).
- Not this group: 准1, 准3, 文2, 行4, 书2.
- Pages touched: 15, 16, 18, 40, 42, 43, 45, 92, 93, 94, 113, 135, 137, 173, 175, 178.
