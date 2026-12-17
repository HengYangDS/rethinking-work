# Repository Skills

Skills here guide agents that work on this repository; they route to the repository's own sources and add the
practice those sources leave open. `activation.toml` routes each one; it holds no authority over the book, the
tests, OpenSpec or evidence. Host directories such as `.claude/skills/` are projections, not sources.

- `book-chinese-prose`: writing, editing and reading the Chinese of the book, its figure text, the Chinese reader
  notes, `exercises/**/*.zh.md` and the Chinese release notes. Load it before editing any of them.
- `book-delivery`: opening a lane and committing, reviewing, archiving, proving, landing, publishing and retiring
  it here. Load it before opening a lane or the first commit of a Change.

The Skill in `exercises/cases/export-regression/agent/` is reader material that the book teaches readers to install;
it is not a Skill for agents working here.
