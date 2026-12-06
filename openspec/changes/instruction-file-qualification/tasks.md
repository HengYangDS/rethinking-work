# Tasks

Scope: the three passages named in re-run review `79138ef` point 10 that contradict the new instruction-file
rule, proved by probes P2/P4/P5 vs C1 in
`build/evidence/freeze-candidate-20261205/commands/rerun-20261206/FINDING-instruction-files.md`.
New scope enters as a task here before it is worked.

## 1. Text

- [ ] 1.1 The Change's files are valid; done when `openspec validate instruction-file-qualification --strict`
      passes.
- [ ] 1.2 `context.typ:58` — the placement paragraph's closing sentence gains the condition under which the
      repository file is not read (terminal session inside home directory with `~/.claude/CLAUDE.md` present);
      done when no sentence in that paragraph claims the two-host guarantee without that condition.
- [ ] 1.3 `context.typ:144–167` — the practice's terminal-session step gains a parenthetical for readers with
      `~/.claude/CLAUDE.md`; done when a reader following the step could reach a working agent.
- [ ] 1.4 `orchestrate.typ:112–127` — the helper-miss sentence names the second cause (session inside home
      directory, `~/.claude/CLAUDE.md` present) alongside the agent-type cause; done when both causes appear.
- [ ] 1.5 `CHANGELOG.md` records the change; done when the repository's light checks pass.

## 2. Verification

- [ ] 2.1 The edition stays within its ceiling and its layout rules; done when it has at most 200 pages, no
      compiler warning, and `tests/test_layout.py` passes in a host ticket on this head.
- [ ] 2.2 The commands review and the reading of the changed passages are recorded in
      `publication/acceptance/reviews.toml`; done when `tests/test_acceptance.py` passes.
- [ ] 2.3 The PDF is rebuilt from this head and the candidate re-frozen; done when its sha256 and page count are
      recorded under `build/evidence/freeze-candidate-20261205/`.
