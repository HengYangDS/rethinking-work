# Tasks

Scope: the `agents-entry` paragraph in `AGENTS.md`, from the 0.2.0-beta.14 paradigm. Evidence paths are under the
canonical checkout's `build/evidence/agents-entry-paragraph/`; a lane has no `build/` of its own. The light gates are
light work; the full proof runs as the child of one host ticket.

## 1. Entry

- [x] 1.1 Replace the paragraph that opens `AGENTS.md` with the paradigm's declared paragraph, word for word,
      keeping the heading and the repository's own three paragraphs below it; done when the runtime's audit reports
      no `agents-entry` gap. Done 2026-12-10 00:28: the audit on the lane's working tree reports verdict `pass` and
      no gaps, `required` or `reported` (`paradigm-audit.json`); the file opens with the heading, the declared
      paragraph, then the three paragraphs the repository wrote.
- [x] 1.2 Record the move under Changed in the Changelog's Unreleased section; done when the format check passes.
      Done 2026-12-10 00:35: one Changed entry after the beta.14 bind; the repository's format check passes
      (`light-gates.txt`).

## 2. Qualification

- [x] 2.1 The light gates pass on the committed head, and the audit there reports no `agents-entry` gap; done when
      each gate's own reading and that audit are recorded. Done 2026-12-10 02:20: all 12 readiness gates pass on
      `18f4290`, the whole check 35.9 s at 1.14 cores (`light-gates/check-18f4290.txt`); the audit there reports
      verdict `pass` with no paradigm gap and no required gap (`paradigm-audit-18f4290.json`).
- [x] 2.2 One reviewer that has not seen the change reviews its whole diff; done when each finding is answered in the
      change or declined here with its reason. Done 2026-12-10 01:36: nine findings, five should-fix and four nits,
      each answered in the change, none declined (`build/evidence/agents-entry-paragraph/review-07a866f.md`).
