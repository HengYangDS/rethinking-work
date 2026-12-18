## Context

`build/evidence/full-audit-20261217/ocr-summary.md` merges the whole-repository review of 2026-12-17; the
points that `manuscript-spec-fixes`, `check-fixes-2` and `audit-residual-fixes` did not answer and that lie
outside the paths `layout-book-ruler-fixes` reserves are the residual points this Change takes. Each is
probed in the lane on the current head before it is answered; a point that asks for a rule to be exercised
is probed by breaking the rule or its declaration and watching whether a test fails.

## Goals / Non-Goals

The goal is that every remaining live point of the review has an answer at its owner: the check, test or
document says what it does, or is corrected, and every confirmed defect is fixed with a test that fails on
the old code. Not in scope: the manuscript (`book/`, `exercises/`), `publication/layout/`,
`publication/notes/`, `tests/test_layout.py`, `tests/test_model_ruler.py`,
`publication/acceptance/reviews.toml`, and the specs `layout-book-ruler-fixes` reserves (`layout`,
`reader-exercises`, `manuscript-structure`, `editorial-acceptance`), which that lane owns; and any
publication, release or tag authority.

## Decisions

- Restated the spec requirements whose text differed from the check or the manuscript, keeping every scenario name: `book-argument` (six layers in the Agent part; the editorial-acceptance stages for a changed text; run-based and reasoned claims; a grade's range and a tier read at the member's grade; the two grounds that responsibility stays with people), `chinese-prose` (the marks the style covers and the decided form where the book has one; the exact lookarounds of 能碰 and 头一; a sense-dependent decision has no style rule; scope stated once and details in the back matter; the skill points to the writing chapter for the standard; the gate also refuses 的 and 中 before the name), `edition-identity` (no language claim in visible front matter; a draft's cover has no edition date; a draft names the version it leads to or follows; the release reading's dated build; the tag carries a signature), and `source-verification` (verification job and publication job separately; the age admits an exact version; the Mise toolchain verbs). `edition-delivery` was answered by `audit-residual-fixes`.

## Risks / Trade-offs

## Review

## Migration

None.

## Authority

The owner's goal of 2026-12-16 to fix every confirmed point (O318) and the instruction to continue with the
next item. This Change grants no publication, release or tag authority.
