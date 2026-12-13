# Design

## Context

`CONTRIBUTING.md#the-guide-layers` names four layers and gives the subject layer one row: each directory's
`README.md` owns its own facts and the terms local to it. The three guides that carry rules now open in one
grammar; the four subject pages do not. The second outside reader's walk read only the entries and the guides, so
this layer has not been walked; the trial's design deferred it to this Change.

## Goals / Non-Goals

**Goals:**

- The four subject pages open in the grammar: **When to use**, **Applies to** only where narrower, a route
  paragraph, one purpose paragraph that states no rule.
- Each page holds a **Terms** block only for the terms it introduces locally.

**Non-Goals:**

- Reorganising the pages' bodies; every fact, rule, table and path stays where it is.
- A new outside walk of the subject layer.

## Decisions

| Page                    | Opening                                                                                                                                                                                                                                | Local terms  |
| ----------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------ |
| `book/README.md`        | When to use: changing what the reader learns; Applies to: none narrower than the guides; route to parts, manuscript, metadata and publication; purpose: what the directory owns and what it does not                                   | part, module |
| `publication/README.md` | When to use: changing presentation, tasks, supply, reader notes, review records or rights; route to the directory map, tasks and Source CI; purpose: presentation only, never claims or identity                                       | supply       |
| `exercises/README.md`   | When to use: adding or changing an exercise or checking the printed examples; Applies to: the maintainer's reference, while readers start from the book's appendix; route to the layout and the check; purpose: the synthetic examples | case, ruler  |
| `diagrams/README.md`    | When to use: drawing, changing or reviewing a figure; route to captions in `book/` and the shared look in publication; purpose: the Typst sources that draw relationships                                                              | none         |

Each page's present opening sentence is kept as its purpose paragraph, so no fact moves; the new sentences state
why the page is read and where its work starts. The terms are the ones the page uses before defining them
elsewhere: `book/`'s part and module, `exercises/`' case and ruler, and `publication/`'s supply, which its Source
CI section explains.

## Risks / Trade-offs

- An opening sentence could become a second copy of a body fact; each purpose paragraph is the page's existing
  first sentence, kept verbatim where it still holds.
- The terms blocks could grow into a glossary; each holds only the terms the page itself introduces.
