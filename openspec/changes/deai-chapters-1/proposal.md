# Rewrite the next five chapters for a human voice

## Why

The owner read 1.0.6 and found that the whole book still reads as AI-written (2026-12-25 05:59). The expert
committee traced it to predictable syntax and composition and recommended rewriting chapter by chapter, with
chapters 3, 11 and 30 as the pilot. The rule source landed in Change `deai-prose` (`f1446dfb`); the pilot
chapters landed in `pilot-chapters` (`54e8ccb7`). On 2026-12-25 at 21:4x the owner said 「继续全方位优化」: go on
with the rewrite across the whole book.

This Change is the first wave after the pilot: the high-density chapters the committee named, minus chapter 11
that the pilot already rewrote — chapters 10, 12, 13, 20 and 27.

## What Changes

- `book/parts/first.typ` (chapter 10, 「第一次会话」): the lead, the opening, the prose around every command,
  the hand-off, the approval prompts, the record checks, the Codex host section, resuming and non-interactive
  runs, and the look-back are rewritten; commands, prompts, printed output, file paths and setting names keep
  their exact form.
- `book/parts/tools.typ` (chapter 12, 「工具：它能操作什么」): the opening, the four ways of extending an agent,
  the calculation and lookup argument, MCP tools, seeing installed tools, skills, third-party skills, hooks,
  the two context tools, format output, the limit of format checks, when to add a tool, the hands-on section
  and the closing are rewritten; every table row, command and output stays.
- `book/parts/boundaries.typ` (chapter 13, 「边界：它能触及什么」): the opening scene, the three circles, the
  permission and sandbox settings, hooks before a tool call, credentials, data leaving, reading not being
  authorisation, irreversible actions, completion and cleanup, the cost of a boundary, the hands-on section
  and the closing are rewritten; every recorded run, command and output stays.
- `book/parts/orchestrate.typ` (chapter 20, 「多个智能体」): the opening case, when splitting pays, the
  delegations, the returned reports, concurrent writes, who answers, the five objects of orchestration, the
  workspace, the task board, the long-running agent, the organisation of agents, status not being delivery,
  the hands-on section and the closing are rewritten; every quoted line, command and output stays.
- `book/parts/shared.typ` (chapter 27, 「共用的环境」): the opening scene, the half on the machine, one set of
  commands per repository, how a rule reaches a host, branches first, a copy is not a second original, what
  the report branch records, the hands-on section and the closing are rewritten; every command and output
  stays.
- `publication/acceptance/reviews.toml`: the commands review and the reading of the changed passages by
  readers who did not write them.
- `CHANGELOG.md`: one Unreleased entry.

Numbers, commands and their parameters, quoted words, limits, who answers for what, and chapter and table
references stay as they are. No chapter is merged or renamed, no term is renamed, no name or quotation is
invented.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. The rewrite stays inside the requirements of `chinese-prose`, `book-argument`, `manuscript-structure` and
`reader-exercises`; `.openspec.yaml` sets `skip_specs: true`.

## Impact

Five chapter files of `book/`, `publication/acceptance/reviews.toml` and `CHANGELOG.md`. The edition's page
count is measured against the baseline of 211 pages and the ceiling of 256. No release, tag or publication of
`main` is authorized by this Change.
