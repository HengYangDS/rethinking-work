# Design

## Context

The reader run finished on 2026-12-14 with thirty-four findings: seven defects, fixed in 5d77763; four prerequisite or version notes; twenty-three steps that need a host session or a model call. The evidence sits in `build/evidence/exercise-run-20261214`, with a hash-matched copy in the canonical checkout, and is not repeated here.

## Goals / Non-Goals

**Goals:**

- One checklist that says what 1.0.1 still owes readers, in the order the units can be run.
- Each unit's completion is observable: every difference between the book's printed result and what the step produced is written down with its evidence.

**Non-Goals:**

- Reading the book again: the seven fixes were read when they landed.
- Any version number, tag or release act.

## Decisions

- **Run by unit, not by finding.** A unit is one chapter's exercise package; running it end to end is how the run found its seven defects.
- **Model work waits for the owner's word.** The run measured each unit at 26–31 minutes, 31–49 tool calls and about 300–350 thousand subagent tokens; spending that without a stated cap would break the budget rule.
- **No spec delta.** The corrections change text, not the obligation the `reader-exercises` capability states.
- **The book anchors to each tool's latest stable release.** The owner's words of 2026-12-14: 「aigw 的行为，锚定最新版吧」, then 「其他书中的工具行为，都锚定最新稳定版」. This replaces the earlier decision, taken with the reader run, that a version difference is recorded as such and left unrepaired. Every claim about how a tool behaves is read against the release installed on the host, and each difference is repaired in the passage it touches: the tool map's version cells and the versions its prose header names, the `aigw status` excerpt, the `aigw use --dry-run` excerpt, and the `hermes cron runs` block. A claim the host cannot check stays as it is, with the gap recorded in the run's notes rather than repaired by guesswork.

## Risks / Trade-offs

- A unit may find a defect in a chapter this Change did not name. The task for that unit then covers the chapter it touches, and the changed passages are read again before landing.
- Anchoring to the latest stable release moves the book with the tools. A release that changes only wording can still change an excerpt, so the version cells and the quoted outputs age at different rates; the tool map states the date of its check, and the case records state each run's own versions, so a reader can tell which claim rests on which release.
