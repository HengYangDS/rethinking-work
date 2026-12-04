## Why

The book carries seven figures: six in parts 1–3 and one in part 4 (`delegate.typ`). The rest of part 4 and all of
parts 5 and 6 carry none. A reader working through those chapters has no visual summary of the relationships they
build. Five relationships there are dense enough that a figure shortens the explanation and gives the reader something to return to: how a check
covers known errors while new ones require human recognition; how a long task is structured in batches against a goal;
how helpers are started and their reports checked; what the ruler's three parts are and how they are used to compare
approaches; and how four layers of experience relate to three levels of remedy.

## What Changes

- Five diagram sources are added to `diagrams/`: `check-reuse.typ`, `long-task.typ`, `helpers.typ`, `ruler.typ`,
  `layers.typ`. Each defines `body`; the shared look comes from `publication/layout/figures.typ`.
- Five `reader-figure` calls are added to the manuscript: one each in `verify.typ`, `run.typ`, `orchestrate.typ`,
  `evaluate.typ` and `standing.typ`.
- `diagrams/README.md` gains five rows, one per new source.
- A CHANGELOG entry records the addition.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. No specification states the figure count. `manuscript-structure` requires the source of each figure to be
discoverable and each figure to stand centred in the text column; `tests/test_publication.py` holds that every
diagram source is drawn once, by a figure with an alternative text. The five new calls meet both.

## Impact

`diagrams/` (five new files), `diagrams/README.md`, `book/parts/verify.typ`, `book/parts/run.typ`,
`book/parts/orchestrate.typ`, `book/parts/evaluate.typ`, `book/parts/standing.typ`, `CHANGELOG.md`. The edition stays
at 200 pages. Every page from each new figure to its chapter's end is looked at; the captions and descriptions are
read by readers before the archive.
