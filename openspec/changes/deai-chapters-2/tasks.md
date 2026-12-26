# Tasks: rewrite the rest of parts three and four for a human voice

Scope: `book/parts/agent.typ`, `memory.typ`, `delegate.typ`, `verify.typ`, `walkthrough.typ`, `run.typ`,
`diagnose.typ`, `evaluate.typ`, `publication/acceptance/reviews.toml` and the Unreleased entry of
`CHANGELOG.md`. Landing, publication and the lane's retirement follow the archive as workflow.

## 1. The eight chapters

- [x] 1.1 Rewrite `book/parts/agent.typ` (chapter 9) to the rules of `book-chinese-prose`, keeping every quoted
      line, figure and table; done when the fact-pillar script reports no unexplained difference and the prose
      gate passes on the file.
- [x] 1.2 Rewrite `book/parts/memory.typ` (chapter 14) the same way; done when the script reports no unexplained
      difference and the prose gate passes.
- [x] 1.3 Rewrite `book/parts/delegate.typ` (chapter 15) the same way; done when the script reports no
      unexplained difference and the prose gate passes.
- [x] 1.4 Rewrite `book/parts/verify.typ` (chapter 16) the same way; done when the script reports no unexplained
      difference and the prose gate passes.
- [x] 1.5 Rewrite `book/parts/walkthrough.typ` (chapter 17) the same way; done when the script reports no
      unexplained difference and the prose gate passes.
- [x] 1.6 Rewrite `book/parts/run.typ` (chapter 18) the same way; done when the script reports no unexplained
      difference and the prose gate passes.
- [x] 1.7 Rewrite `book/parts/diagnose.typ` (chapter 19) the same way; done when the script reports no
      unexplained difference and the prose gate passes.
- [x] 1.8 Rewrite `book/parts/evaluate.typ` (chapter 21) the same way; done when the script reports no
      unexplained difference and the prose gate passes.

## 2. Measure and check

- [ ] 2.1 Run the sentence and paragraph figures on the eight chapters before and after, and the page ledger of
      the rebuilt edition; done when both readings are saved under `build/evidence/deai-chapters-2/` and the
      page count is at or below 256.
- [ ] 2.2 Run `just --justfile publication/justfile check` on the lane's head; done when format, prose, lint and
      the tests pass.

## 3. Reviews and records

- [ ] 3.1 A reader who did not write the passages reads every changed passage against
      `references/reading-brief.md` and compares each claim with its subject, value, unit, conditions and owner
      against the old passage; done when every point is settled or declined with its reason and the
      `[[reading]]` and `[[commands]]` entries are recorded in `publication/acceptance/reviews.toml`.
- [x] 3.2 One independent review of the whole change (ocr) is answered in `design.md`; done when every finding
      has its answer.
- [ ] 3.3 Record the change under Unreleased in `CHANGELOG.md`; done when the light gates pass.
