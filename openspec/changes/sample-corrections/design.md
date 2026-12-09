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
