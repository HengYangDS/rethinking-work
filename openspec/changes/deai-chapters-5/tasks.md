# Tasks: rewrite the practice chapters and the closing for a human voice

Scope: `book/parts/practice-thinking.typ`, `practice-agent.typ`, `practice-doing.typ`,
`practice-collaborating.typ`, `closing.typ`, `publication/acceptance/reviews.toml` and the Unreleased entry of
`CHANGELOG.md`. Landing, publication and the lane's retirement follow the archive as workflow.

## 1. The five files

- [ ] 1.1 Rewrite `book/parts/practice-thinking.typ` (「思考的练习」) to the rules of `book-chinese-prose`,
      keeping every table, figure, question, answer label, command and code block; done when the fact-pillar
      script reports no unexplained difference and the prose gate passes on the file.
- [ ] 1.2 Rewrite `book/parts/practice-agent.typ` (「智能体的练习」) the same way; done when the script
      reports no unexplained difference, the tables, notes and commands are byte-identical and the prose
      gate passes.
- [ ] 1.3 Rewrite `book/parts/practice-doing.typ` (「交与收的练习」) the same way; done when the script
      reports no unexplained difference, the notes and code blocks are byte-identical and the prose gate
      passes.
- [ ] 1.4 Rewrite `book/parts/practice-collaborating.typ` (「协作的练习」) the same way; done when the script
      reports no unexplained difference, the notes and SQL blocks are byte-identical and the prose gate
      passes.
- [ ] 1.5 Rewrite `book/parts/closing.typ` (「结语」 and 「后记」) the same way; done when the script reports
      no unexplained difference, the references and index marks are byte-identical and the prose gate
      passes.

## 2. Measure and check

- [ ] 2.1 Run the sentence and paragraph figures on the five files before and after, and the page ledger
      of the rebuilt edition; done when both readings are saved under `build/evidence/deai-chapters-5/` and
      the page count is at or below 256.
- [ ] 2.2 Run `just --justfile publication/justfile check` on the lane's head; done when format, prose, lint
      and the tests pass.

## 3. Reviews and records

- [ ] 3.1 A reader who did not write the passages reads every changed passage against
      `references/reading-brief.md` and compares each claim with its subject, value, unit, conditions and
      owner against the old passage; done when every point is settled or declined with its reason and the
      `[[reading]]` and `[[commands]]` entries are recorded in `publication/acceptance/reviews.toml`.
- [ ] 3.2 One independent review of the whole change (ocr) is answered in `design.md`; done when every
      finding has its answer.
- [ ] 3.3 Record the change under Unreleased in `CHANGELOG.md`; done when the light gates pass.
