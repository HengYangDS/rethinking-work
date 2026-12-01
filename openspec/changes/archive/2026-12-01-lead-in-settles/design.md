## Context

See [proposal.md](proposal.md). The rule in question is the `show par` rule of `publication/layout/style.typ`: a
paragraph that ends with a colon is a lead-in, set in a sticky block so that it moves with the block it introduces,
and the space above it depends on what was set before it, which the state `last-set` records ("block", "paragraph"
or "lead-in").

What is established, and how:

- Typst lays a document out in passes; an introspection (a state, a counter, a position) first gets a placeholder and
  is resolved in a later pass, and the compiler stops after five attempts with the warning quoted in the proposal
  (Typst's own page on convergence, which the warning points to).
- The specimen of `tests/test_layout.py` reproduces the fault with the rule as it was: a heading, a lead-in that
  links to a label in the block under it, and a block that fits the page only with the heading's space above the
  lead-in. The compiler names the link's page counter and the state `last-set` as the values that did not
  converge. The same specimen settles without the link, and it settles when the document ends on a heading.

What is inferred from these: the context of the rule held the paragraph; a paragraph with a link to a label is other
content in a pass that sees the target on another page; the context is then one the pass before did not know, and the
state is answered with its last value in the document. Under a heading the right value is "block" and the last value
is usually "paragraph", so the lead-in takes the paragraph step instead of the heading's smaller space, the block no
longer fits and moves to the next page, the target moves with it, and later passes move it back. The compiler's
source was not read.

## Goals / Non-Goals

**Goals:**

- The edition settles whether or not a lead-in holds a link, with no text line of the present edition moved.
- One specimen holds the case, so that a later change of the rule that brings the cause back fails a test, not a
  release build.

**Non-Goals:**

- A layout without the state. A lead-in under a heading or after a sample box takes that element's smaller space,
  and Typst takes the larger of two adjacent spaces, so the rule has to know what came before.
- The contexts that read the same state before a list, a code block and a table. Those before a code block and a
  table hold no content. Those before a list and an enumeration hold the list; a specimen with a link in the item of
  a list under a lead-in, swept through the same heights, settled, so they are left as they are.
- A lead-in whose visible text changes with the layout, such as a printed page number: its text pieces differ
  between passes, and the cause returns. The book prints chapter numbers, not page numbers, in its text, and
  `tests/test_publication.py` refuses any compiler warning.

## Decisions

1. **The state is read by a context that holds the paragraph's text pieces, not the paragraph.** A function of the
   pieces returns the space above: for a lead-in the paragraph step unless a block came before, for any other
   paragraph the paragraph step after a lead-in. The pieces (the strings and the elements that carry text, without
   the links around them) are the same in every pass, so the context is the one the pass before set. `plain-text`
   is derived from the same traversal, so the two cannot disagree about what a paragraph's text is.
2. **The space above a lead-in is weak spacing before its block, not the block's own.** The block that holds the
   paragraph cannot take a value from the context that reads the state without holding the paragraph again. A page
   start drops the weak spacing as it dropped the block's. The two are not the same in every surrounding: after an
   explicit weak spacing, and after a block that declares a space below larger than the paragraph step without
   recording itself in the state, a lead-in now stands at another distance than an ordinary paragraph would. Neither
   the book nor the layout holds such a construct; one that introduces it has to set the lead-in's place itself.
3. **The pieces, not the joined string and not a flag.** Inside content that the layout measures before it sets it
   whole or lets it continue (a sample box, a card, a table), contexts with equal content share the first one's
   reading. With the joined string, two paragraphs with the same words in one such block were measured a paragraph
   step off, and a sample box near the bound of six lines moved whole where it should have continued; with a flag
   every paragraph of a kind shared one reading. The pieces of two paragraphs written in two places differ, and the
   measure equals what is set.
4. **The specimen compares the linked lead-in with the unlinked one.** It sets the same cases twice, with and
   without the link, four points apart around the height at which the block stops fitting under its heading, and
   requires that each block stands on the same page in both and that both outcomes occur. The window in which a
   wrong reading shows is the paragraph step less the heading's space, wider than the four points between two
   cases; requiring both outcomes makes the test fail if a change of sizes takes the window out of the range. The
   specimen ends on a paragraph, since the wrong reading is the state as the document ends.

## Risks / Trade-offs

- **Equivalence is measured on the present text, not proved for every text.** The two surroundings in which the
  rules differ are named in decision 2.
- **The cause inside the compiler is inferred.** If a later Typst keeps a context's identity across such a change,
  the rule stays correct and the specimen stays green.
