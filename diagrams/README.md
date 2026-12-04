# Editable diagrams

These Typst sources draw the relationships used by the manuscript with the
fletcher package. Each source defines `body`, the figure's boxes, labels and
arrows. Captions and accessible descriptions live with each `reader-figure` call
in `book/`; the shared look (font, colours, box and arrow styles) lives in
[publication/layout/figures.typ](../publication/layout/figures.typ), and its
colours in [palette.typ](../publication/layout/palette.typ).

| Source                                 | Relationship                                                               |
| -------------------------------------- | -------------------------------------------------------------------------- |
| [work-chain.typ](work-chain.typ)       | The five judgments from a problem to feedback                              |
| [derivation.typ](derivation.typ)       | From the definition of work to four conditions and three criteria          |
| [collaboration.typ](collaboration.typ) | Switching between thinking together, doing together and bounded delegation |
| [work-loop.typ](work-loop.typ)         | Task, action, tool result, correction and stopping                         |
| [context.typ](context.typ)             | What one request to the model contains                                     |
| [memory.typ](memory.typ)               | Historical recall, current verification, action and correction             |
| [reconcile.typ](reconcile.typ)         | A snapshot rebuilt on two time axes and compared security by security      |
| [check-reuse.typ](check-reuse.typ)     | Errors a check covers, and how a new error becomes a check                 |
| [long-task.typ](long-task.typ)         | A long task in batches, each ending at a checkpoint against the goal       |
| [helpers.typ](helpers.typ)             | Helpers started from a brief; their reports checked at the source          |
| [ruler.typ](ruler.typ)                 | The ruler's three parts, and how a new way is compared with the old        |
| [layers.typ](layers.typ)               | Four layers an experience can rest in, and the level of remedy on each     |

There is no separate render step. `reader-figure` in
[style.typ](../publication/layout/style.typ) draws `diagrams/<name>.typ` inside
the book's own `typst compile`, so `pdf`, `build`, `render` and the tests always
draw the current sources; the tests also require each source to be drawn once,
by a figure with an alternative text. Read arrows, branch conditions and labels
on the figure's page; a successful compile does not verify their meaning.
