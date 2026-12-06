## Why

The 0.2.11 re-run's declined reading point (review `79138ef`, point 10) names three passages that the new
instruction-file rule contradicts, and the re-run's probes prove the contradiction
(`build/evidence/freeze-candidate-20261205/commands/rerun-20261206/FINDING-instruction-files.md`, P2/P4/P5 vs C1):

- `context.typ:58` — "在仓库里任何一层启动，两个宿主都读得到" holds only when no user-level
  `~/.claude/CLAUDE.md` is on the chain. A reader who followed the tools chapter's `rtk init -g` has that file,
  and a terminal session started inside the home directory then does not read the repository's `AGENTS.md`.
- `context.typ:144–167` — the practice asks for a terminal session in `~/first-session` (inside the home
  directory) and says the agent answers the conventions. With `~/.claude/CLAUDE.md` present, that session does
  not read the `AGENTS.md` the practice just wrote.
- `orchestrate.typ:112–127` — "帮手如果回答没有收到项目说明，先看它是哪一种类型" attributes the miss only to
  agent type; a session started inside the home directory with `~/.claude/CLAUDE.md` present is a second cause.

## What Changes

- `book/parts/context.typ`: the closing sentence of the placement paragraph gains the condition under which the
  repository's file is not read; the practice's session step gains a parenthetical for readers who have
  `~/.claude/CLAUDE.md` (use the desktop app, or verify the instructions line).
- `book/parts/orchestrate.typ`: the helper-miss sentence names the second cause alongside the agent type.
- `CHANGELOG.md` records the change.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. The requirement that the book's prose keeps its decided wording covers these edits.

## Impact

Files under `book/parts/` (`context.typ`, `orchestrate.typ`) and `CHANGELOG.md`. The commands review and the
reading of the changed passages are recorded in `publication/acceptance/reviews.toml` before the archive. The
edition stays within its ceiling of 200 pages and its layout rules.
