# Tasks: rewrite the pilot chapters for a human voice

Scope: `book/parts/invariants.typ`, `book/parts/context.typ`, `book/parts/leading.typ`,
`publication/acceptance/reviews.toml` and the Unreleased entry of `CHANGELOG.md`. Landing, publication and the
lane's retirement follow the archive as workflow.

## 1. The three chapters

- [x] 1.1 Rewrite `book/parts/invariants.typ` to the rules of `book-chinese-prose`; done when the fact-pillar
      script reports no unexplained difference against `dev` and the prose gate passes on the file.
- [x] 1.2 Rewrite `book/parts/context.typ` the same way, keeping every command, prompt and printed output;
      done when the script reports no unexplained difference and the prose gate passes.
- [x] 1.3 Rewrite `book/parts/leading.typ` the same way, folding the forty-character last section; done when
      the script reports no unexplained difference, the prose gate passes, and no other file names a section
      title that no longer exists.

## 2. Measure and check

- [x] 2.1 Run the sentence and paragraph figures on the three chapters before and after, and the page ledger
      of the rebuilt edition; done when both readings are saved under `build/evidence/pilot-chapters/` and the
      page count is at or below 256.
- [ ] 2.2 Run `just --justfile publication/justfile check` on the lane's head; done when format, prose, lint
      and the tests pass.

## 3. Reviews and records

- [x] 3.1 A reader who did not write the passages reads every changed passage against
      `references/reading-brief.md` and compares each claim with its subject, value, unit, conditions and owner
      against the old passage; done when every point is settled or declined with its reason and the
      `[[reading]]` and `[[commands]]` entries are recorded in `publication/acceptance/reviews.toml`.
- [x] 3.2 One independent review of the whole change (ocr) is answered in `design.md`; done when every finding
      has its answer.
- [x] 3.3 Record the change under Unreleased in `CHANGELOG.md`; done when the light gates pass.
