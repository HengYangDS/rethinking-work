## Why

The error-rate sample of the edition at `2039b35`, drawn from pp. 65–115, counts fifteen places under the acceptance
rule as it stands: 2.49 per 10,000 (25.1 points over 100,878 characters), above the bar of 1. Two were counted by
Codex's judges and checked with the tools; thirteen by Neon alone. The owner chose to keep the rule (2026-11-29,
「选 1」): every counted place and every place of its kind in the book is corrected, the changed passages are re-read,
and a second sample follows under a cap he sets.

## What Changes

- The bank's identifier is no longer called 库名 (`memory.typ`, three places): hindsight 1.2.1 names it Bank ID and
  calls the value of `-n` the bank name, which the book's own command passes.
- ast-grep's pattern is said to match a variable named `row` read at `"return_bps"`, not the exact text
  (`practice-agent.typ`).
- In `tools.typ`: the skill in `.claude/skills/` serves sessions started in the project's directory; the brief names
  the agent as the one who reverts the change; it is the address's domain that ends in `.invalid`.
- The memory figure draws the correction as written only when a record proves wrong (`diagrams/memory.typ`).
- In `verify.typ`: the first four defects of a report raise a doubt from the wording, not a verdict; history is
  recomputed, not run; an unchanged conclusion under a changed explanation shows that the report does not say which
  explanation it rests on, not that it rests on none.
- 谁 no longer asks about what is not a person: 什么触发它 (`run.typ`, twice) and 哪里调用了它 (`context.typ`, three
  places; the tool map in the back matter).
- In `run.typ`: the five items are met by the scheduled task, not by its script alone; 即时通信, the approved term
  (and in the back matter's tool map); a semicolon between clauses where the second holds a comma; and the check of
  the day's planned time is said to stop a run late on its day, not a catch-up landing near another day's time,
  so both safeguards are needed.
- No requirement of the book changes.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. The corrections apply the existing requirement "Chinese prose" and the acceptance document's readings; no
requirement's text changes, so `skip_specs: true` applies.

## Impact

Seven files under `book/` and the figure `diagrams/memory.typ`. Wording and punctuation change; the edition stays at
198 pages.
