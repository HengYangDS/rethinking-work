# Tasks: rewrite the next five chapters for a human voice

Scope: `book/parts/first.typ`, `book/parts/tools.typ`, `book/parts/boundaries.typ`, `book/parts/orchestrate.typ`,
`book/parts/shared.typ`, `publication/acceptance/reviews.toml` and the Unreleased entry of `CHANGELOG.md`.
Landing, publication and the lane's retirement follow the archive as workflow.

## 1. The five chapters

- [ ] 1.1 Rewrite `book/parts/first.typ` (chapter 10) to the rules of `book-chinese-prose`, keeping every command,
      prompt and printed output; done when the fact-pillar script reports no unexplained difference and the prose
      gate passes on the file.
- [ ] 1.2 Rewrite `book/parts/tools.typ` (chapter 12) the same way; done when the script reports no unexplained
      difference and the prose gate passes.
- [ ] 1.3 Rewrite `book/parts/boundaries.typ` (chapter 13) the same way; done when the script reports no
      unexplained difference and the prose gate passes.
- [ ] 1.4 Rewrite `book/parts/orchestrate.typ` (chapter 20) the same way; done when the script reports no
      unexplained difference and the prose gate passes.
- [ ] 1.5 Rewrite `book/parts/shared.typ` (chapter 27) the same way; done when the script reports no unexplained
      difference and the prose gate passes.

## 2. Measure and check

- [ ] 2.1 Run the sentence and paragraph figures on the five chapters before and after, and the page ledger of the
      rebuilt edition; done when both readings are saved under `build/evidence/deai-chapters-1/` and the page
      count is at or below 256.
- [ ] 2.2 Run `just --justfile publication/justfile check` on the lane's head; done when format, prose, lint and
      the tests pass.

## 3. Reviews and records

- [ ] 3.1 A reader who did not write the passages reads every changed passage against `references/reading-brief.md`
      and compares each claim with its subject, value, unit, conditions and owner against the old passage; done
      when every point is settled or declined with its reason and the `[[reading]]` and `[[commands]]` entries
      are recorded in `publication/acceptance/reviews.toml`.
- [ ] 3.2 One independent review of the whole change (ocr) is answered in `design.md`; done when every finding has
      its answer.
- [ ] 3.3 Record the change under Unreleased in `CHANGELOG.md`; done when the light gates pass.
