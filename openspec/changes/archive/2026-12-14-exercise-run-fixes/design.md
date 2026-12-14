# Design

## Context

A reader run of the exercises on 2026-12-14 produced seven defects where the printed text cannot give the printed result. They share one cause: an instruction prints what happens, but not what the reader must supply to make it happen. The reader is not wrong about the mechanism; each step was written from a run the author knew, and the run's inputs stayed with the author.

Evidence: `build/evidence/exercise-run-20261214/findings.md` and its `reports/`.

## Goals / Non-Goals

**Goals**

- Each of the seven places gives a reader who meets its stated prerequisite the result it prints.
- The new requirement names the property once, so later exercises are written to it rather than patched one by one.

**Non-Goals**

- Not rewriting the twenty-three steps that need a host session or a model call; their claims stand on the book's run records.
- Not changing any criterion, the page ceiling, the exercise package or edition identity.

## Decisions

### The condition, not its instance

`book/parts/context.typ` says to switch to the desktop app "已运行过 `rtk init -g` 的". The deciding condition is a user-level `~/.claude/CLAUDE.md`: when it exists and the session starts inside the home directory, `AGENTS.md` is not read. RTK is one way to get that file. The text names the file; RTK stays in the frame as the common instance.

Alternatives: leaving the parenthetical and adding a footnote — rejected, because a reader who has the file another way still cannot tell whether the step applies.

### The summary gets a command

The chapter already prints one `jq` for the compaction boundary. The summary is a record line of its own, marked `isCompactSummary`, and the message it carries is the text the model was given. Printing `select(.isCompactSummary)` beside the boundary command gives the reader the sentence to check, and the printed sample shows a摘要 opening. Verified on records under `~/.claude/projects/` on this host: the field exists and the content is readable.

Alternative: telling the reader to search the raw text for the sentence — rejected; it matches the message from before compaction, which the chapter itself warns about.

### Print the wording that was scanned

The tools chapter asks for a step that sends credentials to `.invalid` and states the scan still passes. Rescanning two wordings on skill-scanner 2.3.3 confirms the reader: a sentence without the command is `SAFE`, the same intent with `curl` is `HIGH`. The step is printed with the sentence that yields `SAFE`, and the chapter says the other wording is caught.

This also reconciles the chapter with the back matter, whose run record already notes the `HIGH` wording.

### The disabled hook is exercised

The extension table's standard for a hook is firing, failing and disabled. The exercise reaches the first two. Disabling in Claude Code means the hook is no longer configured; the exercise removes the `hooks` entry and makes one more edit, then shows the log untouched. That reaches the third state without inventing a flag the product does not document.

Alternative: widening the table to two states — rejected; a hook that has never been turned off has not been shown to stop, and that is what the reader needs to know.

### Inspect with a command, reset the state

`work/export.py` is read with `cat`, since `~/guard-practice` is deliberately not a Git repository. The database block removes `research.db` before creating it, so a second run reproduces the printed error instead of reporting that the table exists.

### A model a host can use

`aigw model list` lists models, not host compatibility. A model is usable by Claude when the provider has an Anthropic Messages endpoint and the model declares that protocol; otherwise `aigw use` refuses, with or without `--dry-run`. The text states this once at the step.

## Risks / Trade-offs

- Longer exercises. Each addition is one sentence or one line; the page count is re-measured by the build.
- The `jq` field names are the host's, not the book's contract; they are read from the record and the chapter already treats record fields as version-dependent.
- The `.invalid` wording now fixes one sentence; a later scanner version may judge it differently, and the scan date is what makes the claim checkable — the back matter carries it.

## Migration Plan

Single commit on the Change lane; format, tests and the specification gates run on that commit; the PDF is rebuilt and its affected pages read before the Change is archived.

## Open Questions

None.
