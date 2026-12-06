# Tasks

Scope: the statements the 0.2.11 re-run contradicted, and the appendix's record of that run, both under
`build/evidence/freeze-candidate-20261205/commands/rerun-20261206/`. New scope enters as a task here before it is
worked.

## 1. Text

- [ ] 1.1 The Change's files are valid; done when `openspec validate rerun-corrections --strict` passes.
- [ ] 1.2 `context.typ` no longer claims a user-level `CLAUDE.md` cannot suppress `AGENTS.md`, states the host
      difference in the `instructions` explanation, and builds its practice under `/tmp`; done when the rule and
      the probes P1–P5 and C1–C2 agree, and the practice block builds the same three-level structure the probes used.
- [ ] 1.3 `memory.typ` states the observation's delay as the two observed outcomes; done when no sentence claims a
      fixed two minutes.
- [ ] 1.4 `walkthrough.typ` builds its three practice directories under `/tmp`; done when the block runs, the rule
      file lands in `/tmp/snapshot-rule`, and the log glob still matches the session directory.
- [ ] 1.5 `back-matter.typ` follows the practice path, corrects the `AGENTS.md` tool-map row, adds the sixth kind,
      and records the eight probes in the `说明文件读取范围` row; done when no text contradicts the probes.
- [ ] 1.6 `CHANGELOG.md` records the change; done when the repository's light checks pass.

## 2. Verification

- [x] 2.1 The edition stays within its ceiling and its layout rules; done when it has at most 200 pages, no
      compiler warning, and `tests/test_layout.py` passes in a host ticket on this head. This head contains the
      text of `sample-corrections`, whose task 2.1 names this one, so one result serves both.
- [x] 2.2 The commands review and the reading of the changed passages are recorded in
      `publication/acceptance/reviews.toml`; done when `tests/test_acceptance.py` passes.
- [x] 2.3 The PDF is rebuilt from this head and the candidate re-frozen; done when its sha256 and page count are
      recorded under `build/evidence/freeze-candidate-20261205/`. The frozen candidate also covers the text of
      `sample-corrections`, whose task 2.3 names this one.
