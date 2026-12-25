# Design: rewrite the pilot chapters for a human voice

## Context

See [proposal.md](proposal.md). The committee's report, the verifier's corrections and the 1.0.6 page text are
at `build/evidence/deai-20261225/`; the rules the rewrite follows are `.agents/skills/book-chinese-prose/`
(`references/composition.md` after Change `deai-prose`, head `f1446dfb`). The baseline of this lane is `dev` at
`f1446dfb`: 211 pages, chapter 3 on pages 12–17, chapter 11 on pages 58–66, chapter 30 on pages 176–179
(`build/evidence/pilot-chapters/baseline-ledger.txt`).

## Goals / Non-Goals

**Goals:**

- Every paragraph of the three chapters reads as written by one person for colleagues: one assertion to a
  sentence, the doer as the subject, a paragraph that opens on what the reader needs and stops on the fact.
- The three chapters open and close in different ways from each other and from their neighbours.
- The facts, numbers, commands, quoted words, limits, owners and references are the same after the rewrite.

**Non-Goals:**

- Merging or renaming chapters, parts or terms; moving 「上手」; narrowing the type area.
- A new gate or threshold. The sentence and paragraph figures are measured before and after and read as
  evidence; no script refuses a chapter on them.
- Inventing a name, an hour, a quotation or an event.
- Release, tag, `main` or any paid run.

## Decisions

- **The whole chapter is rewritten, not the passages the committee quoted.** The owner asked for a more
  thorough removal of the AI flavour; a passage untouched keeps the template the rules no longer ask for.
- **The fact pillars are checked by a script and by a reader.** The script takes the old and the new text and
  compares, as multisets, the digits and number words, Latin identifiers, quoted strings, every Typst call and
  its label, and the index marks. A multiset cannot see a swapped subject and value, for instance 甲家 and 乙家
  exchanged, so the script is only a preliminary check. The independent reading compares each claim with its
  subject, value, unit, conditions and owner against the old passage, as `composition.md` requires of a
  rewrite. A difference the script reports is either a fact changed (a defect) or a deliberate removal of a
  repeated statement (which this design names).
- **Opening and closing kinds, against the neighbours.**
  - Chapter 3 keeps its case (the choice of a primary source for adjustment factors) and changes its lead to a
    statement that poses the question; chapter 2 before it and chapter 4 after it end their leads on a
    statement and on a question. It closes on the concrete result of dispatching twenty agents, then hands the
    question to the next part, as the last chapter of a part may.
  - Chapter 11 keeps its lead, the third hour and the zero, which the committee named as the book's own
    standard, and closes by returning to it: the answer is in the session record, not in its next reply. Its
    neighbour chapter 12 closes on three parallel clauses, so this one does not.
  - Chapter 30 keeps its statement lead and its opening case, the manager who let go too early. Its last
    section, forty characters that restate the chapter as a maxim, is folded away; the chapter ends on the
    paragraph that says culture cannot be written into a rule and can only be done.
- **What the rewrite removes by name.**
  - The road map 「下面依次分析……」 and the sentences that announce what a section or the chapter will do.
  - 「称为」 as the way every condition gets its name: each of the four conditions is named once, in a different
    sentence shape.
  - Paragraphs that open or close by stamping a judgment of fifteen characters or fewer, where the judgment
    only labels what the paragraph says.
  - Sentences that restate the previous one, and the closing that restates the chapter's points.
- **Sentences.** A colon that opens a list and semicolons between its items stay where the reader must hold
  the items side by side (the four kinds of thing that must be understood beforehand, the three criteria
  table); elsewhere a chain becomes two or three sentences of subject and verb. Quoted prompts, commands and
  output keep their exact form.
- **Register.** Standard written Chinese, not officialese: 应当、须、不得 without a doer are replaced by a
  person doing something or by a plain statement with its reason. No first person, no slogan, no ornament, no
  new four-character phrase that only sounds like style.
- **The hands-on section of chapter 11 and every printed command stay as they are in substance.** The steps,
  the commands, the prompts and the outputs are not edited; the prose around them is.
- **Reviews.** A reader who did not write the passages reads every changed passage against
  `.agents/skills/book-chinese-prose/references/reading-brief.md`; the printed commands are reviewed against
  the run records. Both are recorded in `publication/acceptance/reviews.toml` through
  `just --justfile publication/justfile record-review`. The owner reads the result and decides.

## Risks / Trade-offs

- [A fact changes during the rewrite] → the fact-pillar script compares the old and the new text as
  multisets; a difference is read and either repaired or named in this design.
- [A good passage is flattened] → the committee's calibration passages are in chapter 11's opening and in the
  closing of chapter 30; they are rewritten only where the rules of `composition.md` apply, and the before and
  after text of the ten most changed passages is kept in `build/evidence/pilot-chapters/`.
- [The page count grows past the ceiling] → the ledger is taken after each chapter; the ceiling is 256 pages
  and the baseline 211.
- [The reading finds a point that needs the rules changed] → the rule is changed in the Skill first, then the
  passage; the rules own the standard, the passage follows.

## Review

One independent review (ocr, ucloud-gpt gpt-6.3-astra) read `f1446df..7da5ef6` on 2026-12-25
(`build/evidence/pilot-chapters/ocr-review-1.json`): complete, no file failed, 12 comments (six medium, six
low). Two readers who did not write the passages read the three chapters whole against `references/reading-brief.md`
(`build/evidence/pilot-chapters/reader-a.md`, `reader-b.md`): 20 and 17 points, B and C none. Every point was
checked against the old text and the repository; the answers are grouped here.

- **`不是……而是……` × 4** (invariants 48, 102; context 4; leading 62; readers A). Fixed: the four
  sentences state the positive claim first; the pattern count in the three files is zero.
- **Chapter 3 lead and closing** (ocr). The lead is a statement again ("总有一些要求无法回避"), and the
  final question `一个人该做什么？` has its question mark back.
- **Chapter 3 sentences** (ocr, readers A and B). Line 11 gets one governing verb ("两者为何分开……答案要先从
  一个人能弄明白多少里找"); line 33 says 这条线索; the parenthetical in line 86 becomes a following clause;
  line 89 restores 对……问题; line 91 is two sentences; line 117 reads 转述走样丢掉的; line 115 keeps the
  mapping to 分寸 and 着落 as two plain clauses.
- **Chapter 11 prose** (ocr, readers A and B). Line 45 opens on 原件; line 47 says 要让它完整读过; line 56
  states the one setup as a conditional and names 说明文件; line 172 runs the two `jq` commands in one
  sentence; line 174 states the condition in plain order; line 208 says 不能说明摘要里留着那句话; the closing
  names 智能体 and says which two kinds of evidence the record holds.
- **Chapter 30 prose** (ocr, readers A and B). The rule cascade at line 10 is two paragraphs: the rule for the
  four kinds, then the one case where a team already holds a check. Line 19 reads 能弄明白的以带宽为限; line
  25 reads 哪个职级; line 27 gives the leader as subject; line 37 drops the four-可 parallel; line 41 ends at
  复杂度并没有减少; line 49 maps the three conditions instead of repeating them; lines 51, 53, 60, 62, 68 and
  74 are reworded (the folded ending keeps 不必事事过问 and says 带领团队的人; 做出来 is no longer used for
  culture).
- **Design and proposal** (ocr). The proposal says short pointers stay; the design says the multiset script is
  a preliminary check and that the reading compares each claim with its subject, value, unit, conditions and
  owner.
- **Declined, with reason.** Reader A's 「四个条件」 as a number-name: it is the book's section title, index
  term and cross-chapter name, changed book-wide or not at all. Reader A's 可用时间 in leading: it is the term
  chapter 5 defines. Reader B's 说法 for 做法 in invariants 68: 做法 is the original author's word and carries
  the sense better than 说法.

The fact-pillar script after the fixes reports differences only where this design names them: the chapter 3
lead, the four quoted terms repeated in the four-condition paragraph, and removed restatements. No number,
command, quotation, limit, owner or reference changed.
