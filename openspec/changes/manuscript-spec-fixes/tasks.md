## 1. Manuscript and exercises

- [x] 1.1 Reset the practice directories each block writes (§ Findings: paths under home and `/tmp`), in
      `book/parts/` (`boundaries`, `context`, `diagnose`, `evaluate`, `first`, `shared`, `tools`,
      `walkthrough`). Complete when each block's text states the reset or the created path, and a second run
      starts from the same state.
- [x] 1.2 Make `reconcile.sh` and the scheduled-check practice state each outcome, and `check.sh` report an
      absent project directory. Complete when the script's branches cover a CRLF calendar, a missing date, a
      non-trading day, a missing or failing query, a missing brief and a failed model run.
- [x] 1.3 Correct the exercise queries (`historical-snapshot`, `two-source-differences`, `keyed-reconciliation`,
      `templates/eval/queries`) and the snapshot README's query. Complete when `tests/test_exercises.py` and
      `tests/test_model_ruler.py` pass and each query matches its expected file.
- [x] 1.4 Rewrite the export skill in `exercises/cases/export-regression/agent/SKILL.md` and its printed copy
      in `book/parts/tools.typ`, and change `test_export.py` to expect the zero return. Complete when the
      printed copy is character for character the package's.
- [x] 1.5 Correct the prose and fact points in `book/parts/` and `book/back-matter.typ` (growth, choice,
      evaluate, improve, talent, run, standing, model, knowing, verify, work, memory, roles, leading, agent,
      delegate, orchestrate, tools, practice-doing, practice-agent, practice-thinking, context, boundaries,
      front-matter, metadata). Complete when each point's text matches the cited evidence.
- [x] 1.6 Fix the three figures (`diagrams/reconcile.typ`, `ruler.typ`, `work-loop.typ`) and the index tones and
      chapter route lines. Complete when the book compiles and the index check passes.
- [x] 1.7 Harden `exercises/templates/eval/model_ruler.py` and update the exercise documentation
      (`exercises/README.md`, `exercises/AGENTS.md`, `exercises/assessment/`, `exercises/templates/`). Complete
      when both exercise test modules pass.

## 2. Specification

- [x] 2.1 Write the seven specification deltas (`book-argument`, `chinese-prose`, `edition-identity`, `layout`,
      `manuscript-structure`, `editorial-acceptance`, `source-verification`). Complete when
      `openspec validate manuscript-spec-fixes --strict` reports no error.

## 3. Verify

- [ ] 3.1 Have the whole change read by a reader who did not write it, and answer each finding. Complete when
      every finding has its answer.
- [ ] 3.2 Have the changed passages read and the new trees' commands reviewed, and record both in
      `publication/acceptance/reviews.toml`. Complete when `tests/test_acceptance.py` passes.
- [ ] 3.3 Build the edition and pass the full proof on the head through host admission. Complete when the PDF
      holds no more than the ceiling, the compile has no warning, and every gate passes.
