## Why

The edition's compile can fail to settle. While the committee's first corrections were being set, one paragraph that
grew by a line gave "document did not converge within five attempts", and the PDF then carried the page numbers and
the page count of an earlier pass (197 or 198 pages for a text that settles at 196). The text was reworded to avoid it.
The cause is in the layout: the rule that sets the space above a lead-in reads what was set before it through a
context that holds the whole paragraph, and a paragraph with a link or a chapter reference is read wrongly whenever
the link's target is seen on another page than in the pass before. The second batch of the committee's changes moves
many pages, and its trial build does not settle either.

## What Changes

- The lead-in rule reads what was set before a paragraph through a context that holds the paragraph's words only.
  The states, the lead-in's mark, its stickiness and the space every lead-in takes stay as they are; no line of the
  present edition moves.
- A specimen holds the case: a lead-in under a heading that links to the block it introduces, with blocks of heights
  around the page's, compiles without a warning.
- No text of the book changes.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `layout`: the requirement "Layout rules declared once" gains the scenario of a lead-in under a heading that links
  to another page.

## Impact

`publication/layout/style.typ`, `tests/test_layout.py`, `openspec/specs/layout/spec.md`, `CHANGELOG.md`. The built
edition is unchanged line for line. Out of scope: the other contexts that read the same state for lists, code blocks
and tables, which hold no content and settled in every build made for this Change.
