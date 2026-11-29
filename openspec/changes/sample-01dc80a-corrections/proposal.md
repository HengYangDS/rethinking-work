## Why

The whole-body error-rate sample of the edition at `01dc80a`, drawn from pp. 9–59, counts ten items at nine places
and one more place of a counted kind: 1.04 per 10,000 (10.5 points over 100,878 characters), above the bar of 1.
Neon counted nine of the ten items, Codex's second judge one. The sampler's result says they must be corrected, with
their kinds across the book, before any release.

## What Changes

- The counted places are rewritten: 撤回 takes the actions, not the deleted data (`invariants.typ`); the three
  criteria correspond to the conditions rather than derive from them, so 转述有损 no longer derives from the
  condition it supports (`invariants.typ`); the coverage figures of the question chapter's case are written as the
  formula writes them (50%, 10%, 80%); the report attributes the difference rather than the report's explanation
  claiming (`model.typ`); the rule, not the case, holds for most records (`bounds.typ`); 人手有限 replaces the blend
  受人手所限 (`choice.typ`); the third check after compaction asks 是否, like the first two (`context.typ`).
- The places of the same kinds are corrected too: those the sampler's search listed under its stricter reading (费用
  as the object of 撤回; two lists of alternatives under 写清 that read as choice questions), and those a search of
  the whole book and a free cold read found (无法撤回的损失 in `boundaries.typ`; counts written in words beside the same
  count in a formula in `evaluate.typ` and `run.typ`).
- No requirement of the book changes.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. The corrections apply the existing requirement "Chinese prose" and the acceptance document's readings; no
requirement's text changes, so `skip_specs: true` applies.

## Impact

Eleven files under `book/`. The edition stays at 198 pages, every page with the same number of lines. The full proof
of the lane's final head, carried over from `supply-latest-stable`, also runs that Change's tool moves.
