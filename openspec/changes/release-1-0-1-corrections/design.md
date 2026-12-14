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

## Risks / Trade-offs

- A unit may find a defect in a chapter this Change did not name. The task for that unit then covers the chapter it touches, and the changed passages are read again before landing.
- The steps depend on installed versions (Claude Code 2.1.337, Codex 0.174, AIGW 0.8). A version difference is recorded as such and is not repaired as a defect; two such notes are already in the findings.
