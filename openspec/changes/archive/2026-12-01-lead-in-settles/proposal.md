## Why

The edition's compile can fail to settle: Typst ends with "document did not converge within five attempts", and the
PDF then carries the page numbers and the page count of an earlier pass. The cause is in the layout. The rule that
sets the space above a lead-in reads what was set before it through a context that holds the whole paragraph, and a
paragraph with a link or a chapter reference is read wrongly whenever the link's target is seen on another page than
in the pass before. Whether a text meets that condition depends on where its lines fall, so any edit can bring it out.

## What Changes

- The lead-in rule reads what was set before a paragraph through a context that holds the paragraph's text pieces
  only. The state, the lead-in's mark and its stickiness stay as they are; the space above a lead-in stands before its
  block as weak spacing instead of being the block's own.
- A specimen holds the case: under a heading, a lead-in that links to the block it introduces is set as the same
  lead-in without the link, and the compile gives no warning.
- No text of the book changes, and no text line of the edition moves.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `layout`: the requirement "Layout rules declared once" says that a lead-in is set alike with and without a link,
  and gains the scenario of a lead-in under a heading that links to the block it introduces.

## Impact

`publication/layout/style.typ`, `tests/test_layout.py`, `openspec/specs/layout/spec.md`, `CHANGELOG.md`. Out of scope:
the contexts that read the same state before a list, a code block and a table (see the design's non-goals).
