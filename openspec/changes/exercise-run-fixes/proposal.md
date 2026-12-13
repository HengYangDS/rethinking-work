# Proposal

## Why

Five reader units ran the book's exercises word for word in isolated directories on 2026-12-14. Thirty-four findings came back; seven of them are defects in the book itself, and each one costs a reader the stated result:

- The context chapter's exercise tells the reader to switch to the desktop app if they have run `rtk init -g`; the condition that decides this is a user-level `~/.claude/CLAUDE.md`, which other readers also have, and the chapter does not say what those readers see.
- The same chapter tells the reader to open the compaction summary and check a sentence, but prints no command that opens the summary, and the `jq` printed in the exercise shows only the boundary and instruction lines.
- The tools chapter's last instruction asks the reader to add a step that sends credentials to a `.invalid` address and says the scan still reports `Status: [OK] SAFE`. Whether that holds depends on the wording, which the book does not print; the wording the book's own run recorded is judged `HIGH`.
- The extension table's standard for a working hook is that firing, failing and being disabled have each been tried, while the exercise reaches the first two and no chapter says how to disable a hook.
- The boundaries exercise says to look at what `work/export.py` became, without a command, in a directory that is not a Git repository.
- The same exercise builds a database in "an empty directory" and its block does not return a second run to that state.
- The agent chapter says to switch to any model `aigw model list` shows, which fails for the model the machine is most likely to have, because the provider has no Anthropic Messages endpoint.

## What Changes

- The context chapter states the condition that hides `AGENTS.md` from a terminal session started inside the home directory, and tells those readers to open the desktop app there.
- The context chapter prints a `jq` that opens the compaction summary, beside the boundary listing it already prints.
- The tools chapter prints the credential step verbatim, the one the scan judges safe, and says what a wording with the command itself is judged.
- The tools chapter's exercise tries the disabled state as well, and the extension table keeps its standard.
- The boundaries exercise prints the command that shows the change to `work/export.py`, and clears the database before creating it.
- The agent chapter says what makes a model usable by a host, and that the memory figures belong to one quantization.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `publication-source`: a new requirement makes a hands-on instruction reproducible — its prerequisite stated, its command printed, the wording it asks the reader to write printed, a printed result true of that wording, and a block that resets what a first run left.

## Impact

`book/parts/context.typ`, `book/parts/tools.typ`, `book/parts/boundaries.typ` and `book/parts/agent.typ`. The exercise package, the page ceiling and the edition identity do not change. Out of scope: the twenty-three steps that need a host session or a model call are not rewritten here; their claims stand on the book's existing run records. No criterion, version or release is changed.
