## Context

The book carries seven figures: six in parts 1–3 and one in part 4 (`delegate.typ`). The goal for this Change is at least twelve, the second half included, with the book at no more than 200 pages, every changed page looked at, and the captions and descriptions read against the text by readers.

The five new figures were drawn on 2026-12-03 in a disposable clone at `ce03d1f` and saved as `build/evidence/committee-structure/second-half-figures/draft-on-ce03d1f.patch`; that draft built to 199 pages with no compiler warning, and `plan.md` in the same folder records it. This lane applies the patch to the current head. Two of its eleven files, `run.typ` and `verify.typ`, did not apply, because the de-AI pass had changed the lines around them; their two `reader-figure` calls were inserted by hand at the matching points. With the patch on the lane head, the scratch build has 200 pages and no compiler warning, and the early layout rules report nothing.

## Goals / Non-Goals

**Goals**

- Parts 4 and 5 carry a figure wherever a chapter builds a relationship that the reader has to hold across several paragraphs.
- Every figure is drawn once from an editable source in `diagrams/`, with a caption and an alternative text.
- The edition keeps its ceiling of 200 pages.

**Non-Goals**

- The seven existing figures and the wording of the body text stay as they are; the lane adds the five calls to the chapters and nothing else.
- No new figure style, package or layout rule: the five sources use `publication/layout/figures.typ`.

## Decisions

1. **Five relationships, one figure each.** Each is a relationship that a chapter states in several paragraphs and then relies on:
   - figure 8, `check-reuse`, in chapter 16 (`verify.typ`): a check covers the errors it already knows, and a new error has to be recognised by a person and then made into a check;
   - figure 9, `long-task`, in chapter 18 (`run.typ`): a long task is done in batches, with a checkpoint after each batch that compares the work with the goal written at the start;
   - figure 10, `helpers`, in chapter 20 (`orchestrate.typ`): what goes out is a commission, and what comes back is a relayed report that is a lead until it is checked against the original;
   - figure 11, `ruler`, in chapter 21 (`evaluate.typ`): the three parts of the ruler and the way a new method is compared with the old;
   - figure 12, `layers`, in chapter 26 (`standing.typ`): the four layers an experience can rest in, and the three levels of remedy that rest on them.

   Each call carries a caption and a description written from the paragraphs around it.

2. **Muted lines are broken by hand.** A box is measured before its text wraps, so a wrapped muted line overflows it (seen in figures 8, 9 and 11 of the first build). Each muted line is broken by hand and a column is as wide as its longest line, as `derivation.typ` already does.
3. **Figure 12 sits in chapter 26.** The draft first put it in chapter 25 (`disagreement`), where it redrew the four one-sentence paragraphs directly above it. The `layers` figure joins the four layers of chapter 26's first section with the three levels of its third. Variants with brackets cost the chapter a page, because its closing block moved; the kept form is one row with the level in each box.
4. **Figure 9 uses 5 mm row spacing.** At 8 mm, p. 114 of the draft ended 165 pt short before a block (allowance 128).
5. **No spec delta.** No specification states a figure count. `manuscript-structure` requires the source of each figure to be discoverable and each figure to stand centred in the column, and `tests/test_publication.py` requires every diagram source to be drawn once by a figure with an alternative text; the five new sources meet both.

## Risks / Trade-offs

- The edition is at its ceiling. Any later gain of text has to fold within a chapter's last page; the page numbers in `plan.md` are those of the 199-page draft and have moved.
- The boxes use short forms of the text (for example 「完成并验收」, 「事后很难找到」). Readers compare each with the passage it stands for before the archive.

## Independent review

A reviewer that had not seen the Change was given the five figures as printed at 600 dpi, the five sources, the five
call sites with the prose around them, and the diff; it built nothing and read nothing else. Figures 8 and 12 passed.
Three findings, each answered:

1. **Figure 11: two lines crossed at 新做法's corner** and read as a merge. The edge from 真实任务 now leaves the box
   downward, turns at the height of 新做法's middle and enters the box's left edge with its arrowhead. It still meets
   the 对错标准 line, now at a right angle in the open gap between the elbows: that line detours around 新做法 through
   the only gap there is, so any edge from 真实任务 to 新做法 must cross it. What the change removes is the corner
   collision that made a crossing look like a junction.
2. **Figure 9's alternative text has 目标和范围 where the figure says 目标**: no change. The chapter's checkpoint note
   asks 「这一批所做的，是否仍在任务记录中写下的目标和范围之内？」 (`book/parts/run.typ:40`), so the text states the
   criterion the figure abbreviates.
3. **Figure 10's alternative text says helpers read the instruction file by type**: no change. `book/parts/orchestrate.typ:21`
   and `:23` say some helper types read the project's instruction file and some do not (「派出的也可能是不读说明文件的
   类型」); the text paraphrases those lines.
