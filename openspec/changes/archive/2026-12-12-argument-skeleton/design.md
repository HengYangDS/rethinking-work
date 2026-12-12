# Design

## Context

The criteria specification (sixth draft) reads the book against 44 criteria. Each criterion states what counts and
what does not, with an example of each; two readers, one of each model family, judge it on the pages the criterion
names. The two measurements of 0.2.12 (m5 and m6) left the six criteria of this group unmet or split, and the readers'
verdicts name the pages:

| Criterion | What the readers found missing                                                                                             | Pages of 0.2.12               |
| --------- | -------------------------------------------------------------------------------------------------------------------------- | ----------------------------- |
| 意1       | Part three's chain ends at 「这六个性质的根源在模型」 and never reaches the definition or a fact of chapter 3              | 42–45                         |
| 意3       | Part three's 「其中动手的部分如今可以交给智能体」 has one side; part two (GPT, both runs) and part four (GPT, m5) likewise | 18, 42, 94                    |
| 构2       | No part's last sentence leads to the next part's question; parts three and six open with 「可以紧接」「可以单独读」        | 16, 40, 41, 92, 135, 173, 174 |
| 构4       | 「所以，工作可以交给它，责任却交不出去」 precedes, in another paragraph, the convention the page names as its ground       | 14                            |
| 读5       | No part's title page says what to know first and what the part lets the reader do                                          | 5, 17, 41, 93, 136, 174       |
| 构6       | The closing's 「今天每项工作都要留出一个步骤」 states a general practice, not the reader's next step (GPT, both runs)      | 178                           |

The six share one cause: the argument's skeleton is left for the reader to supply. The group is the first of nine in
the revision plan the author approved on 2026-12-12; each group is one Change, and only the criteria a group touches
are measured again.

## Goals / Non-Goals

- Goal: each of the six criteria is met as the specification states it, by text that a reader finds where the
  criterion looks: the part title pages, each part's first and last paragraph, part three's six properties, chapter
  3's responsibility section and the closing.
- Goal: every new sentence is derived from what the book already states. The hints name what the chapters and
  practice groups themselves teach; the transitions use the next part's own question; the links in part three name
  facts and conditions chapter 3 states.
- Non-goal: the other eight groups' criteria. Their pages are left alone even where this group passes them.
- Non-goal: any change to the criteria, the layout, the tests or the exercises.

## Decisions

1. **Part hints carry the reader's entry and exit (读5).** Each of the six `hint` entries in `book/manuscript.typ`
   states what the reader should know first and what the reader can do after the part, in verbs the part's chapters
   and practice group teach: the four conditions and the four kinds of matter (part one), the five questions as a test
   of one's own understanding (two), arranging context, tools, boundaries and memory and checking a report against
   the session record (three), a delegation, a checked crux, a long task finished, a failure diagnosed, an evaluation
   (four), division by problem domain, writing, review and disagreement, records and checks (five), one step done in
   person in every task and the four ways to practise (six).
2. **The openings of parts three and six take up the previous part (构2).** The hint of part three names part two as
   the part it follows and keeps the fact that a reader of part one alone can read it; the hint of part six names part
   five. The chapter openings that already take up the previous part (pages 18, 42, 94, 137, 175) stay.
3. **Each part ends with a sentence that leads to the next part's question (构2).** The four practice chapters gain a
   closing paragraph that states what the part has settled and asks the next part's question in that part's own words;
   it follows the last answer and opens with the part's subject, so that it reads as the part's close rather than as
   part of the answer. In chapter 3 the sentence joins the last paragraph, whose subject it continues (the twenty
   results left unresolved need someone to understand them), so that it takes one line where a paragraph of its own
   took two and the paragraph spacing. Rejected: a declared `bridge` field in
   `book/manuscript.typ` rendered by the layout after each part's last file. It would set the paragraph apart
   visually, but it adds a field and a layout function for what a paragraph already does.
4. **Three openings state both sides of the tension (意3).** Parts two, three and four each state, in one paragraph,
   that making is now fast and cheap or can be handed over, and that understanding still takes time, no longer comes
   with the making, or stays with a person. The wording differs in each so that the page turn does not repeat itself.
5. **Part three's answer leads back to chapter 3 (意1).** The paragraph that sums the six properties into two points
   names, for each point, the fact in chapter 3 from which a condition is derived, as chapter 3 derives each condition
   from a fact: it errs and errs plausibly (the fact behind 分寸: the work can go wrong, and the error may not show); it
   knows only what is sent (the fact behind 显性: meaning may be lost each time it passes, and handing work to it is a
   passing). The rule that moves what must hold to the side the model does not judge is tied to the four conditions,
   which do not relax because the doer is a model. The chain then runs from page 12–13 through the properties to the
   arrangement, every step written.
6. **The convention stands before its conclusion (构4).** In chapter 3's section on responsibility the convention
   「谁决定，谁负责」 closes the paragraph on permissions, and the conclusion 「所以，工作可以交给它，责任却交不出去」
   opens the paragraph that names its two grounds. No sentence is added; one moves and one shortens.
7. **The closing gives the reader a next step (构6).** One sentence in the second person: before acting, settle the
   matter at hand with the five questions; do in person the step kept for oneself; leave a reason and a check. Each
   comes from chapters 4 and 31, and the closing's last sentence still ends the book. The `chinese-prose` scenario
   「The reader is told what to do」 lets a hands-on passage address the reader when it names the actor, the
   prerequisites, the action and the observable result, while the rest of the book describes rather than instructs.
   This sentence is written as such a passage: the reader is the actor, the matter at hand is the prerequisite, the
   three steps are the action, and the reason and the check left behind are the result. The chapters that teach
   operating an agent already address the reader; the closing does so in this one sentence, because the criterion asks
   it to tell the reader what to do next. The reader of 14b9d36 proposed dropping 你; that would leave an instruction with no actor named, which the
   same scenario does not allow either.
8. **Pages.** The first build of these edits had 202 pages: chapter 3 and practice four each spilled their new closing
   onto a page of its own. Each gives the lines back within itself by shortening paragraphs whose last line held three
   to ten characters, by words that add nothing to the meaning: two paragraphs on chapter 3's last page (表 3's lead-in
   and the paragraph on procedure), and four in practice four (question 4, the self-check after the request exercise,
   and two answers). The build then has 200 pages, every chapter begins on the page it began on in 0.2.12, and the
   page numbers of 0.2.12 still point at the same pages.

## Predictions

Stated before the retest, as the specification's eighth section requires.

- Turn from unmet to met: 意1, 意3, 构2, 构4, 读5. 构6 turns from split to met in both families.
- Pages changed (0.2.12 numbering): 5, 14, 16–18, 40–45, 92–94, 135–136, 173–175, 178, and the chapter 3 pages where
  lines are cut (11–16).
- Criteria these pages also bear on, all to be read again: 意2, 意4, 意6, 意7, 构1, 构5, 文1, 文3, 文4 and 门3 (met in
  both runs); 准3 (met in m5, unmet in m6); 行4 (unmet in both, owned by group 6): no row practice one carries may turn
  from present to missing; 门2 and 门4 (the families disagreed on the count; only sentences added here are read for a
  new instance); 门10 by the existing tests.
- Unstable criteria: 构6 here, and 准3 among those the pages bear on. A disagreement on either is first checked as a
  matter of the instrument before the edit is changed.
- The edition stays at 200 pages and no chapter gains a page.

## Risks / Trade-offs

- A transition after a practice chapter's last answer may still be read as part of the answer. The paragraph names
  the part's subject first to mark it; the reading recorded for this Change checks that it reads as a close.
- The second person in the closing departs from the closing's third-person register; it is the register of the
  hands-on chapters, and the criterion asks for a sentence addressed to the reader.
- The hints lengthen the part title pages. Each page keeps its layout; the build is read page by page.

## Migration Plan

None.

## Open Questions

None.
