# Book

**When to use:** You are changing what the reader learns — a chapter's argument, a teaching case, its order, or
the words the edition shows on its cover and contents.

The route: [parts/](parts/README.md) indexes one module per chapter and [manuscript.typ](manuscript.typ) declares
the reading order; [metadata.typ](metadata.typ) and [front-matter.typ](front-matter.typ) own the edition's words;
[publication](../publication/README.md) owns how the book is set.

This directory owns what the reader learns, in the order the reader encounters it.

- [main.typ](main.typ) is the sole document entrypoint. It applies the publisher
  package and edition metadata before including the manuscript.
- [metadata.typ](metadata.typ) owns title, subtitle, author and keywords, and
  names the edition from the build's identity: the version's edition dated by
  its tag, or a draft named by its commit. Front matter and PDF metadata consume it.
- [manuscript.typ](manuscript.typ) owns reading order, not duplicate prose.
- [front-matter.typ](front-matter.typ) gives the cover its words and holds the
  preface and the contents' heading;
  [publication/layout/front.typ](../publication/layout/front.typ) sets the cover
  and lists the contents from the chapters and parts.
- [parts](parts/README.md) contains one module per chapter.
- [back-matter.typ](back-matter.typ) holds the appendices: the index of the
  companion exercises, a quick reference, the map of tools by layer, and the
  conditions of the runs the book cites with the basis of its conclusions.

Change a subject in its module. Change the ordering only when the argument
requires it. Preserve labels used by cross-references and check the complete
rendered navigation after moving a chapter.

**Terms**

- **Part** means one named group of chapters that `manuscript.typ` declares; the `parts/` folder holds one module
  per chapter, not one file per part.
- **Module** means one chapter's Typst file under `parts/`, named in the `files` of the part that groups it.
