## Why

The expert committee that read edition 0.2.10 found the book's frame hard to keep in mind: chapter 3 derives four
conditions of work, two of them without a name, in six pages that also hold four facts, four kinds of work and three
criteria, and no figure shows how one follows from another. It also found pages nearly empty where a chapter ends on
five or six lines, and exercises whose answers stand directly under their questions. The first batch corrected what a
reader would copy; this Change gives the frame its names and its figure and frees the pages that later Changes need.

## What Changes

- Chapter 3: the third and fourth conditions are named 分寸 and 着落; a derivation figure replaces the list of four
  items and the sentence that left two of them unnamed; the section on criteria says why 求实 needs none of its own.
  The places that cite the conditions use the names (`bounds.typ`, `verify.typ`, the checklist table of the quick
  reference and the basis table of appendix D in `back-matter.typ`).
- Three chapters whose last page held five or six lines are rewritten more concisely and give that page up: 第一次会话,
  把事交出去 and 谁来做，谁负责.
- The four exercise chapters number their questions and set every answer in a closing section 参考答案; a question
  links to its answer and the answer back to its question.
- The layout gains the two helpers that pair a question with its answer and loses the declared page turn, which no
  page uses once the answers have moved.
- The edition goes from 196 to 192 pages.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `layout`: the requirement on page feet no longer provides for a page that the manuscript ends on purpose.
- `manuscript-structure`: a practice question and its answer are numbered and linked as a pair, and the build fails
  when one of them is missing.

## Impact

Files under `book/`, `diagrams/` (one new figure and its row in `diagrams/README.md`), `publication/layout/style.typ`
and `figures.typ`, `tests/test_layout.py`, `tests/edition.py`, `tests/README.md`, `publication/acceptance/reviews.toml` and
`CHANGELOG.md`. The practice pack is unchanged. The commands review, the reading of the
changed passages by a reader who did not write them, and the full proof run on the lane's final head. No release
follows from this Change.
