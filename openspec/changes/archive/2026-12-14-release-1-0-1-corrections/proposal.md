# Proposal

## Why

1.0.0 shipped the book as it stood at commit 113bc9a. `dev` already carries the seven corrections the reader run produced (5d77763), and those reach readers in 1.0.1. What the run left open is recorded in `build/evidence/exercise-run-20261214/findings.md`: four prerequisite or version notes, two of which call for a sentence in the book, and twenty-three steps that only a host session or a model call can run, together with whatever those steps find. The owner placed this work in 1.0.1.

## What Changes

- The agent chapter gains one sentence naming the saved provider token as a prerequisite.
- The figures of 18 GB on disk and 29 GB in memory are qualified by quantization, or kept with the reason recorded.
- The twenty-three steps that were not run are run on the book's commands, by unit; every difference from the book's printed result is recorded with its evidence, and the defects they show are fixed in the passages they touch.

Nothing else changes: the seven fixes are already on `dev`, and the version number, tag and release pages belong to the release lane.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. These are corrections to text that the `reader-exercises` capability already requires; no requirement or scenario changes, and `skip_specs` records that.

## Impact

`book/parts/agent.typ` for the token sentence, and the chapters whose steps the run covers if it finds defects. The steps that call a model spend budget, so they start only with the owner's word; the tasks state that boundary. Out of scope: cutting, numbering or publishing 1.0.1 — the release lane owns the version, the tag and the release pages.
