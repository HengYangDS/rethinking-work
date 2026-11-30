## Why

The whole-body error-rate sample of the edition at `e3982fd`, drawn from pp. 96–146, passes: 5.2 points over 100,878
characters, 0.52 per 10,000, below the bar of 1. It counts five items at five places, all by Neon. The acceptance
document has every error found, and its kind across the book, corrected before the release the owner has agreed to.

## What Changes

- The counted places are corrected: two colons' explanations in the walkthrough end with a full stop, and the sentence
  after the second names the comparison it speaks of (`walkthrough.typ`); the checklist is ticked with 打钩, and the
  failure row reads 认证失败或权限不足 (`run.typ`); the first error of the diagnose chapter says what it shows and what
  it cannot support (`diagnose.typ`).
- The same punctuation kind elsewhere: eleven clauses that followed a colon's explanation after a comma or semicolon
  without answering the colon's lead now begin sentences of their own (`agent.typ`, `boundaries.typ`, `choice.typ`,
  `diagnose.typ`, `evaluate.typ`, `growth.typ`, `leading.typ`, `memory.typ`, `orchestrate.typ`).
- No requirement of the book changes.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. The corrections apply the existing requirement "Chinese prose" and the acceptance document's readings; no
requirement's text changes, so `skip_specs: true` applies.

## Impact

Eleven files under `book/`, and `CHANGELOG.md`. The edition stays at 196 pages and every chapter on its pages. The
commands review, the paid re-read of the changed passages and the full proof run on the lane's final head.
