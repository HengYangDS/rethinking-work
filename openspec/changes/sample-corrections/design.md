# Design

## Context

The pre-release sample of the 0.2.12 edition at `bb54480` counted 22 entries at 21 places, 28.3 points over 100,878
layout characters — 2.81 per 10,000 against a bar of 1.0 (`build/evidence/error-rate-sample/run-bb54480/RESULT.md`).
An item counts when any judge outside the family that raised it finds an error; two-point classes take a second blind
judge, at the higher figure. The count stands whatever the editor thinks of an item; correction is the editor's
separate judgement.

## Goals / Non-Goals

Goals: correct the counted places, and the kinds they belong to, so that a fresh draw of the corrected text can be read
against the bar; keep the edition within 200 pages; leave every other sentence as it stands.

Non-Goals: redesigning the passages, moving any figure beyond what its kind requires, and reading the new draw inside
this Change (its result is task 2.3, in this Change or a named successor).

## Decisions

- **Nineteen counted places are corrected, and the figure-placement kind is corrected across the book.** The pair
  counted at p.56 and p.84 (figures 5 and 6) stood immediately before the sentence that first names them; this record
  first declined to move them, arguing the section around each sets it up. The acceptance document settles it the other
  way: a figure stands after the text that introduces it, and "correct every error found, and its kind across the book"
  is a release step. A search of every figure found five more in the same order — figures 1, 2, 3, 8 and 11 on pp. 7,
  13, 38, 100 and 151 — and all seven now follow the paragraph that first links them, each inside its section. Neon
  judged the pair an error; the Claude judges JC1 and JD1, with the page in view, did not; the count stands at the
  sampled figure, and the correction is the editor's, taken on the document's requirement.
- p.48: 「也要核对」 names no actor after two objects; 「这两处也要核对」 does.
- p.51: the prefix option stops asking for commands that start with the text before `*`; the sentence gains the clause
  that deny rules and ask rules still decide, which chapter 13 states.
- p.51: the accept-edits option applies within the working directory; 「在这个目录里」 makes the scope it already has
  explicit.
- p.51: `git status --short` does not list every file of a new untracked directory; 「按目录或文件列出有变化之处」 says
  what it does.
- p.55: `LSP` is glossed with its protocol name, not with the word 插件 twice.
- p.58, p.59: the claim that both hosts read the same instruction file holds for the repository's file at any level
  inside the repository; the user-level `CLAUDE.md` exception from page 58 is named in the table cell, and the sentence
  says which file it means.
- p.60: a quoted question used as a name takes no question mark before 的答案.
- p.62: the code block writes `subdirectory`, one word.
- p.63: 「两份」 becomes 「两类说明文件」 — the line lists `CLAUDE.md` and two `AGENTS.md`.
- p.69: RTK returns the exit code; the hook acts on it.
- p.71: one of the six runs reported that the hook seemed not to fire; 「报告多称」 keeps that.
- p.75: two adverbial conditions of different kinds take no 顿号.
- p.78: the verb that pairs with 修改 here is 撤销, not 退回.
- p.84: the figure 6 label 「记错时写入纠正」 sets on one line as 「记错写入纠正」; the four boxes keep one width.
- p.84: `25 kB` — lower-case k with a space, as GB 3100 requires.
- p.85: each record has one author; what a search returns may draw on several.
- p.88: the table lists the five steps; the report stands in the box below it.
- p.96: the third way of working is chosen when three conditions hold; the figure's when-line names all three.

## Risks / Trade-offs

- Two wording changes lengthen table cells and a figure detail line; the rebuild must still hold 200 pages or fewer, and
  a page that moves is compared against the ledger.
- Moving seven figures changes how three of the sampled pages (56, 84, 100) break and may shift later pages; the
  rebuild must stay within 200 pages, and the fresh draw of the final text, not this record, decides the edition.
- The new draw (task 2.3) may find new errors at other pages; that result, not this Change, decides whether the edition
  qualifies.

## Round 2: the counted places of the sample at `b24d648`

The fresh draw of the figure-moved text (run `build/evidence/error-rate-sample/run-b24d648/`, pages 54-104, 100,878
layout characters) counted 11 entries at 14.4 points, 1.43 per 10,000, and the edition does not qualify. Each counted
place is corrected here:

- p.58: the two cache-read fractions are written `1/20` and `1/10`, the form the other multipliers in the sentence take
  (1-18, counted from Neon's reading).
- p.58 and p.60: a 顿号 between two conditional clauses becomes a comma (2-1); the same construction in the chapter 10
  passage takes the comma too, as its kind.
- p.63: the compaction check says to open the summary and look; answering the question does not show the summary kept it
  (1-11).
- p.72: the lead-in says to take the record file first, then list the tool calls with chapter 10's `jq` (1-11).
- p.84: 「更早的会话」 replaces 「几个月前的一次会话」, which the same chapter's own account of how the bank fills
  contradicts (1-11).
- p.92: `plan` (a host mode) and Codex's `read-only` (a sandbox the operating system enforces) are stated separately
  (1-11).
- p.98: the probe sentence says what it is about — this query's probe record — so the claim is scoped (1-11).
- p.100: the sentence no longer points at figure 8 as showing all three items; the figure draws the first two (1-12).
- p.102: a colon that names a question ends with ？ (2-1).
- p.104: 「只有委托不同」 becomes 「除委托外，另有本章开头所说的两处不同」 (1-11; one entry for the two raisers, under the
  repeat cap).

## Round 3: the counted places of the sample at `9c0070d`

The fresh draw of the corrected text (run `build/evidence/error-rate-sample/run-9c0070d5a8fc/`, pages 70-120, 100,878
layout characters) counted four places at 8.1 points, 0.80 per 10,000, and the edition qualifies. The third judge
(Neon) is not evidence this round: against the round of `b24d648` it judged five unchanged inputs both ways, and the
acceptance document's instrument rule retires a judge that reverses itself until it is repaired or replaced. The count
therefore rests on the two model families. Each counted place is corrected here:

- pp.74 and 75: the `default` row of table 23 and the sentence that repeats it say every write asks, without the
  allowlist condition chapter 10 states; both now say 放行清单未放行时 (1-10). The same statement in the walkthrough
  (p.81) takes the condition too, as its kind.
- p.106: 「每组只改一处」 becomes 「各组比较时只改一处，甲、乙两组的第一次运行另有两处不同（见本章开头）」, the
  record the chapter opening and pp.101, 104 keep (1-11).
- p.106: the printed `cd` line drops the quotes around the pack path, so the tilde expands when a reader copies it
  (1-10).
- p.111: the parenthetical 「（告诉谁见下文）」 takes the comma between its two clauses (2-1).
