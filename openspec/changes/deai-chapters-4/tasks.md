# Tasks: rewrite the remaining chapters of parts one and two for a human voice

Scope: `book/parts/work.typ`, `change.typ`, `question.typ`, `knowing.typ`, `model.typ`, `bounds.typ`,
`choice.typ`, `publication/acceptance/reviews.toml` and the Unreleased entry of `CHANGELOG.md`. Landing,
publication and the lane's retirement follow the archive as workflow.

## 1. The seven chapters

- [x] 1.1 Rewrite `book/parts/work.typ` (chapter 1) to the rules of `book-chinese-prose`, keeping every
      quoted line, figure and reference; done when the fact-pillar script reports no unexplained difference
      and the prose gate passes on the file.
- [x] 1.2 Rewrite `book/parts/change.typ` (chapter 2) the same way; done when the script reports no
      unexplained difference, every table is byte-identical and the prose gate passes.
- [x] 1.3 Rewrite `book/parts/question.typ` (chapter 4) the same way; done when the script reports no
      unexplained difference, every table and the sample commission are byte-identical and the prose gate
      passes.
- [x] 1.4 Rewrite `book/parts/knowing.typ` (chapter 5) the same way; done when the script reports no
      unexplained difference, the sample commission is byte-identical and the prose gate passes.
- [x] 1.5 Rewrite `book/parts/model.typ` (chapter 6) the same way; done when the script reports no
      unexplained difference, the list of five causes is byte-identical and the prose gate passes.
- [x] 1.6 Rewrite `book/parts/bounds.typ` (chapter 7) the same way; done when the script reports no
      unexplained difference, every table is byte-identical and the prose gate passes.
- [x] 1.7 Rewrite `book/parts/choice.typ` (chapter 8) the same way; done when the script reports no
      unexplained difference and the prose gate passes.

## 2. Measure and check

- [x] 2.1 Run the sentence and paragraph figures on the seven chapters before and after, and the page ledger
      of the rebuilt edition; done when both readings are saved under `build/evidence/deai-chapters-4/` and
      the page count is at or below 256.
- [ ] 2.2 Run `just --justfile publication/justfile check` on the lane's head; done when format, prose, lint
      and the tests pass.

## 3. Reviews and records

- [x] 3.1 A reader who did not write the passages reads every changed passage against
      `references/reading-brief.md` and compares each claim with its subject, value, unit, conditions and
      owner against the old passage; done when every point is settled or declined with its reason and the
      `[[reading]]` and `[[commands]]` entries are recorded in `publication/acceptance/reviews.toml`.
- [x] 3.2 One independent review of the whole change (ocr) is answered in `design.md`; done when every
      finding has its answer.
- [x] 3.3 Record the change under Unreleased in `CHANGELOG.md`; done when the light gates pass.
