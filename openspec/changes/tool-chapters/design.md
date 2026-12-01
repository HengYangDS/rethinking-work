## Context

The committee's suggestions 7, 9 and 12 (report of 2026-11-30, `build/evidence/expert-committee-20261130/report.md`;
consensus items 1, 2, 3 and 8). The whole Change was drafted on a scratch export of the head of Change `structure`
as an ordered chain of edit specs, each a list of exact replacements
(`build/evidence/committee-structure/tool-chapters/chain.txt`); applied to that head one after another, the chain
gives the scratch tree byte for byte, and the tree compiles without a warning at 191 pages with the early layout
rules clean.
A sub-agent's plan (`plan-58da01e.md`) proposed the cuts; every page effect was then measured on a build.

## Goals / Non-Goals

**Goals**

- A reader meets what the host itself provides before any product the team adds, in every layer the parts teach.
- What the hosts provide and the book did not say is said: own memory, deny rules, the structure of prices, who
  settles whether data may leave.
- Parts 3 and 4 lose pages although they gain these passages: from the first page of chapter 9 to the last of
  part 4's exercises, 95 pages at the head of `structure` and 93 here.
- Chapter 19 has an exercise on data that a reader can run without a model.

**Non-Goals**

- No new tool, no new chapter, and no change to the practice chapters.
- Appendix D's narrative of how its runs were revised is not rewritten here (decision 9).
- The practice pack is unchanged; the third-party walkthroughs stay in the book in their shortened form.

## Decisions

1. **Host first is an order, not a ranking.** Sections move whole; the team's tools keep their commands. Where a
   chapter's hands-on needed a product to show a mechanism (the hook), the chapter now shows it with its own.
2. **Every new statement about a host rests on a probe or on the vendor's page, and says which.** The deny rules
   were probed in seven runs (`tool-chapters/probes/README.md`); the order in which the three groups of rules are
   read is the vendor's statement and is marked as such. The host's memory, the prices, the cache's lifetime and
   the five rows of appendix C cite the vendor pages read on 2026-12-01, named in each spec's header; prices carry
   their date in the text.
3. **Chapter 13's two sentences are the book's rule.** They say what a department should settle in advance and
   list, written with 应当; they do not report what any department does.
4. **A trial is told once.** The chapter keeps the step, its command and one decisive line of output; the variants,
   versions and second runs stand in appendix D's row for that run, which a reader looks up by the chapter's
   pointer. The appendix's rows keep their results: its table is the record of conditions and results, so
   de-duplication cuts on the text's side only.
5. **Closings restate, they do not add.** Each clause of a closing is a sentence the chapter already makes, named in
   the spec's comments; the form follows the closings chapters 9 and 13 already had.
6. **Chapter 19's exercise builds on chapter 12's.** Chapter 12 shows that DuckDB creates an empty database when the
   path holds none; chapter 19 uses that cause to practise its own method: two explanations for one error, one
   observation that separates them, one condition changed at a time, then `-readonly` to make the silent case fail
   at the entrance. Commands and outputs were run as printed (`probes/db-demo-20261201.txt`, DuckDB 2.0.1).
7. **Compression buys reserve, not pages, in four chapters.** Four editors each proposed cuts for one chapter
   (`compress/`); the items taken and declined, with reasons, are in `compress/README.md`. The cuts change no
   chapter's page count; they free lines for the readers' wordings.
8. **Review before the first commit.** The scratch tree goes to the reviewer with the hash of its `book/` tree; the
   readers' agreed text comes back as a patch, and the lane's first commit takes the chain and that patch. A wording
   that readers agree on is read in its paragraph before it is committed, as the review of `structure` showed. As
   done: the reviewer returned one patch against the base that holds the chain and the agreed changes together
   (`book/` tree `add0db3c`, thirteen files, 191 pages); the first commit applies it unchanged.
9. **Appendix D grows by a page and waits for the evidence batch.** It takes the details the chapters give up
   (seven pages before, eight here). The committee also asks that its narrative of revisions give way to a
   statement of the day and the passages this edition was checked on; that statement needs the rerun of the
   edition's commands, which is a later Change, so the narrative stays until then. Where it joins: the paragraphs on
   the fourth and fifth kinds of run.

## Risks / Trade-offs

- A reader who uses only the team's tools reaches them later in each chapter. The sections keep their headings, so
  the contents still lead there.
- A chapter with one line of output for a step shows less than a transcript. The line kept is the one the next
  sentence reads; the rest is in appendix D.
- Prices and vendor behaviour date quickly. Each carries its date, and the closings say what holds without them.
- The probes and the scenario were run on one machine (macOS), like the book's other commands.
