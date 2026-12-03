## Context

The author's question of 2026-12-03 named one word, 「做法卡」, and asked about 「**卡这种说法」 in general; by the
owner's rule that one instance brings in the others of its kind, every name the book gives itself was judged. An
inventory read at `b12f34f` listed them by kind: 16 box titles, 41 chapter titles, 259 section titles, 73 index
marks, 90 index keys, 30 note titles and 47 table titles (`build/evidence/committee-structure/terms/inventory-b12f34f.tsv`,
with each term's first use). Two readers, A and B, judged each against standard written Chinese (standard,
acceptable, not standard), each with a ground; where they differed, each answered the other's reason until one
verdict stood. Their reports and the agreed list are in `build/evidence/committee-structure/terms/`
(`reader-A.md`, `reader-B.md`, `agreed.md`).

## Goals / Non-Goals

**Goals**

- Every name the book gives itself is a standard Chinese word or phrase, or an ordinary word in a narrowed sense the
  book defines where it first uses it.
- A replaced word cannot come back unnoticed.

**Non-Goals**

- Rewording sentences beyond the word and its measure word: no sentence's meaning changes.
- Tool names, out of scope as their makers' names.

## Decisions

1. **做法卡 → 要点.** Both readers: the box is a list of points (the book introduces it as 「把其中的做法归结为几条」);
   「卡」 names a physical card, a word from product design and training material, and the measure word 张 showed it
   naming the object. 要点 does not take 张, so the three counted boxes take 份 (「每个练习都附一份“要点”」,
   「后三份」, 「那份要点上的第一条」). Considered: 卡片 (A's fallback if the box must keep a name of its own); 要点
   reads as the thing it is, and the box title 「要点：责任」 names it.
2. **冻结时刻 → 截止时点.** B's word, accepted by A against A's own 时点: the book already prints 截止时点 three times in
   chapter 17's quoted runs (`walkthrough.typ`), and the practice pack's recorded agent outputs say it; 时点 alone is
   used for another thing (`knowing.typ:3`). 冻结 in Chinese freezes funds or accounts. The verb form 「在冻结之前」 in
   the first practice's answer had no referent left and becomes 「在截止时点之前」. 「用同一份冻结的输入」 in chapter 16
   means frozen input, another sense, and stays. Two places already said 截止时刻 of the same thing —
   `context.typ:62` (table 15, 「未带时区的截止时刻视为错误」) and `practice-doing.typ:71` (「截止时刻要写明时区」) — and
   become 截止时点 too, so that one name stays for one thing; 截止时间, an ordinary time limit in four places, stays.
   The practice pack's `rule-6.txt` keeps 截止时刻, being a recorded agent's own words.
3. **转述有损 → 转述走样.** B found it against A's first pass; A accepted. 有损 takes an object (有损健康); 「X 有损」 is the
   syntax of English "lossy". The book says 走样 elsewhere, in seven files at `ca31bb8`. Figure 2 now reads 「意思每传一次都可能走样」
   pointing to 「转述走样」; the criterion takes its name from the fact it answers.
4. **Same words outside `book/`.** The readers counted uses in `book/`; the two figures and the transfer cases carry the
   same terms and change with them, so that the printed figures, the text and the practice pack agree.
5. **The decided-terms rule.** The three old words join the book style's substitutions with their replacements and a
   case that names each, so the prose check (`publication/justfile` `prose-check`, ETHOS's `book-prose` gate) refuses
   them, and so does 截止时刻. The rule's message no longer carries one date; its header gives each group's source.
6. **The index.** The keys follow the new words (要点 `yao4 dian3`, 截止时点 `jie2 zhi3 shi2 dian3`, 转述走样
   `zhuan3 shu4 zou3 yang4`); the entries move to their initial's group in the file, whose order the compile does not
   read (`book-index` sorts by key).
7. **p. 113.** The block that held the unattended task's script and the command that creates it is split at the end of
   the script, the command opening its own block; the page no longer ends in a piece of a block below the early
   layout rules' least height. The split was found by the readers of `second-half-figures` and is taken here because
   this Change lands first.

## Risks / Trade-offs

- 要点 is also an ordinary word elsewhere in the book (「要点随题公开」 in appendix A for the transfer cases' reference
  views). Read in context, both senses are the same thing: the points a reader checks against.
