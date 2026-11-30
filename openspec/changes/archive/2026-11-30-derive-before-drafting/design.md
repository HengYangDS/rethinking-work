## Context

The step must reach every agent that writes a factual text here, and be stated once. `AGENTS.md` sends every agent,
after `ethos status`, to `README.md` and `CONTRIBUTING.md` for the editing journey; `.agents/skills/README.md` has the
`book-delivery` Skill loaded before the first commit of a Change, and by its own account the Skill adds only what the
guides leave out and routes to them.

## Goals / Non-Goals

**Goals:** one statement of the step, read by every agent before it writes a factual text or proposes a change to a
file or setting; the delivery Skill pointing to it where it was missed.

**Non-Goals:** a tool that checks claims against sources; any change to the book, the exercises or the acceptance
guide; the rules of other repositories.

## Decisions

1. **The rule lives in the contributing guide.** It belongs to the editing journey the guide owns and that every agent
   is sent to. Putting it in the Skill alone would reach only agents that load the Skill, and would make the Skill
   state a rule the guide owns.
2. **The Skill routes to it at the points where it was missed.** A Change's proposal or design and a changelog entry
   are checked before they are committed, so one sentence joins the commit step; release notes are written on the
   forges at release, so one sentence joins the closeout and publication step. ETHOS refuses a Skill workflow of more
   than eight steps (`skill_quality_workflow_too_many_steps`), so neither is a step of its own. The release's steps
   and conditions are cited from the acceptance guide, not restated: the guide explains how the `editorial-acceptance`
   and `edition-delivery` specifications are carried out, and a restated condition is where one went wrong.
3. **The version named in the Skill moves to 0.2.0-beta.12.** Each refusal code it names was found in the installed
   beta.12 runtime's source (`rg`, 2026-11-30); the Skill's other facts are unchanged.
4. **The book's positions stay reasoned.** The `book-argument` specification lets the book rest on reasoning
   presented as reasoning and makes its principles its own positions; the step lists facts, not positions, and says
   so.

## Risks / Trade-offs

- A list of claims beside their sources costs time on every factual text. It is the check the readers did afterwards,
  moved before drafting; no tool enforces it, so it holds as far as an agent reads the guide.
