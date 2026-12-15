# Proposal

## Why

On 2026-12-14 the owner asked that the book's account of how a tool behaves be anchored to the latest stable release: 「aigw 的行为，锚定最新版吧」, then 「其他书中的工具行为，都锚定最新稳定版」. The passages that answer this were written in lane `work/20261214-corrections-1-0-1` (commits 7949bc5, a1f4c3e), under `release-1-0-1-corrections`. That Change was archived on `dev` with sections 1–2 of its checklist only, so the four passages have no active Change. Meanwhile `dev` rewrote the same chapter-9 passage in 7bf612f and 8932bea, and its wording is newer in places; the two versions have to be joined, not one taken whole.

## What Changes

- The tool map's version cells move to the releases the host ran on 2026-12-14 — AIGW 0.18, Codex 0.177, semble 0.9, ripgrep 16.0, oasdiff 1.44, mcporter 0.18, RTK 1.3, Bitwarden 2026.11, Hindsight 1.3, Hermes 1.0, Multica 0.15, promptfoo 0.128, Phoenix 23.0, OpenSpec 2.4, Open Code Review 1.14, TeamAI 0.31 — and the header names the host versions of that day, says the remaining cells were checked against that day's latest stable releases, and points to the case records for the versions each run had.
- The agent chapter's `aigw status` excerpt becomes what AIGW 0.18.2 printed, and the paragraph under it reads the marks the excerpt shows. `dev`'s later sentences — `aigw config rollback --dry-run` and `--last-change`, `aigw check claude --depth client --json`, and the two figures `ollama list` and `ollama ps` print — stand as they are.
- The boundaries chapter says how Codex's sandbox decides the network row in `workspace-write`: refused by default, allowed when `sandbox_workspace_write.network_access` is set; the probe paragraph says the same.
- The run chapter's `hermes cron runs` block quotes a real run of 2026-12-14 (job `418c8ad5cc0b`), and the passage explains the `delivery=` column that run prints.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. `skip_specs` records why: each passage quotes a tool the book already describes, so no requirement or scenario changes.

## Impact

`book/back-matter.typ` for the tool map, `book/parts/agent.typ` for the excerpt and its paragraph, `book/parts/boundaries.typ` for the network sentence and its probe, `book/parts/run.typ` for the cron block; `publication/acceptance/reviews.toml` gains the records for the merged book tree. The page ceiling holds at 200. Out of scope: checking the other tools the map names again, and the version number, tag and release pages, which belong to the release lane.
