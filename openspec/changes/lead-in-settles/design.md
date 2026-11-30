## Context

See [proposal.md](proposal.md). The rule in question is the `show par` rule of `publication/layout/style.typ`: a
paragraph that ends with a colon is a lead-in, set in a sticky block so that it moves with the block it introduces,
and the space above it depends on what was set before it, which the state `last-set` records ("block", "paragraph"
or "lead-in").

What is established, and how:

- Typst lays a document out in passes; an introspection (a state, a counter, a position) first gets a placeholder and
  is resolved in a later pass, and the compiler stops after five attempts with the warning quoted in the proposal
  (Typst's own page on convergence, which the warning points to).
- In the failing build the compiler names a link's target ("value of the page counter did not converge", at the
  `link` of a chapter reference) and the state itself ("value of `state("last-set")` did not converge", at the
  rule's `last-set.get()`).
- A minimal document outside the book reproduces it with the same rule: a heading, a lead-in that links to a label
  in the block under it, and a block that fits the page only with the heading's space above the lead-in. The link's
  target is seen on pages 1, 2, 3, 3, 2, 3 in the six passes and the state as block, paragraph, block, paragraph,
  paragraph. Without the link, or with a document that ends on a block, it settles.
- A probe in that document shows what the lead-in's context saw in the last pass: the state "paragraph" and its own
  place as page 1 at the origin, the answer for a context the pass before had not set.

What is inferred from these: the context of the rule holds the paragraph; a paragraph with a link to a label is other
content in a pass that sees the target on another page; the context is then one the pass before did not know, and the
state is answered with its last value in the document. Under a heading the right value is "block" and the last value
is usually "paragraph", so the lead-in takes the paragraph step instead of the heading's smaller space, the heading,
the lead-in and the block no longer fit and move to the next page, the target moves with them, and two passes later
everything moves back. The compiler's source was not read; the inference rests on the three observations above,
which were made independently of each other.

## Goals / Non-Goals

**Goals:**

- The edition settles whatever a lead-in holds, with no line of the present edition moved.
- One specimen holds the case, so that a later change of the rule that brings the cause back fails a test, not a
  release build.

**Non-Goals:**

- A layout without the state. A lead-in under a heading or after a sample box takes that element's smaller space,
  and Typst takes the larger of two adjacent spaces, so the rule has to know what came before.
- The contexts that read the same state before a list, a code block and a table. They hold no content, so their
  identity does not change between passes.

## Decisions

1. **The state is read by a context that holds the paragraph's words, not the paragraph.** A function of the
   paragraph's plain text returns the space above: for a lead-in the paragraph step unless a block came before, for
   any other paragraph the paragraph step after a lead-in. The words are the same in every pass, so the context is
   the one the pass before set. The lead-in's block keeps its mark and its stickiness and takes no space of its own;
   the space stands before it as weak spacing, which a page start drops as it dropped the block's own.
2. **The words, not a flag.** A context that holds only whether the paragraph is a lead-in would be simpler. Inside
   content that the layout measures (a sample box, a card or a table, measured before it is set whole or split),
   contexts with the same content all read the first one's value: with such a rule a lead-in and three paragraphs
   measured 149.5 pt against 106.5 pt set, since the second and third paragraphs read what the first had read. With
   the words the two are equal.
3. **The rule's words about itself stay in the file.** The comment above the function says why the context holds
   only words, since nothing else in the file shows it.
4. **The specimen sweeps the block's height.** A single height would have to sit inside a window of one paragraph
   step less the heading's space (13.5 pt) whose place depends on the heading's size. The specimen sets its cases
   four points apart around the height at which the block stops fitting under its heading, and requires that both
   outcomes occur (the block on the heading's page, and on the next), so that it fails if a change of sizes takes
   the window out of its range. With the rule as it was, the specimen gives the convergence warning.

## Risks / Trade-offs

- **A lead-in whose visible words change with the layout** (a printed page number) would bring the cause back,
  since its words would differ between passes. The book prints chapter numbers, not page numbers, in its text;
  `tests/test_publication.py` refuses any compiler warning, so such a case fails the proof.
- **Paragraphs with the same words in one measured block** still share one reading there, as they did when the
  context held the paragraph. Two such paragraphs of which only one follows a lead-in would be measured wrongly; the
  block is then set whole or split on a height off by one paragraph step, and its text is set rightly either way.
- **Equivalence is measured, not proved.** The present edition and the first corrections' head were each built
  with both rules, and every text line of every page stands at the same place; a text that neither build holds
  could differ where the old rule read a wrong value and happened to settle.
- **The cause inside the compiler is inferred.** If a later Typst keeps a context's identity across such a change,
  the rule stays correct and the specimen stays green.
