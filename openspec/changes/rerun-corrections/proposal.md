## Why

The 0.2.11 re-run could not reproduce three statements of the book, and found one timing claim that a second run
contradicts. On Claude Code 2.1.337, the user-level `~/.claude/CLAUDE.md` sits on the same chain as a project's
`CLAUDE.md`: a terminal session started under the home directory reads it and does not read `AGENTS.md`
(probes P2, P4, P5, `NONE`), while the same three-level structure outside the home directory reads all three
`AGENTS.md` files (C1), and moving the user file away restores them (P3). The desktop app loads both kinds in this
repository. The chapter's `instructions` line explanation rests on the same wrong sentence. The walkthrough's
practice directories sit under the home directory, so its fourth group cannot read the one rule it places there.
The memory chapter's fixed "two minutes later, both return" is contradicted by a second run in which the
observation was still absent after about 130 seconds. The record is
`build/evidence/freeze-candidate-20261205/commands/rerun-20261206/FINDING-instruction-files.md` and
`TABLE-sections.md`.

## What Changes

- `book/parts/context.typ`: the rule states the terminal default (one of the two kinds is read), that the
  user-level file counts when the session starts under the home directory, and that the desktop app loads both;
  the "same file" sentence gains that condition; the three-directory practice builds under `/tmp` with a
  one-clause reason; the `instructions` line explanation names the host difference instead of the wrong claim.
- `book/parts/walkthrough.typ`: the practice's three directories move from `~` to `/tmp`, with a one-clause
  reason and its purpose link; the steps and the log glob follow.
- `book/parts/memory.typ`: the observation's delay is stated as the two observed outcomes instead of a fixed two
  minutes.
- `book/back-matter.typ`: the practice-directory reference follows to `/tmp/discover`; the `AGENTS.md` tool-map
  row's parenthetical is corrected; 运行的条件 gains a sixth kind recording the 0.2.11 re-run, and the
  `说明文件读取范围` row records the eight further probes.
- `CHANGELOG.md` records the change.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. The requirement that the book's prose keeps its decided wording covers these edits.

## Impact

Files under `book/parts/` (`context.typ`, `memory.typ`, `walkthrough.typ`), `book/back-matter.typ` and
`CHANGELOG.md`. The commands review and the reading of the changed passages are recorded in
`publication/acceptance/reviews.toml` before the archive. The edition stays within its ceiling of 200 pages and
its layout rules.
