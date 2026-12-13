# Design

## Context

`open-the-subject-pages` gave the four subject pages their opening grammar. Its independent review read the four
pages whole and returned eight points, sorted by the five judgements the review brief names. The proof then failed
`source-behavior`: `tests/test_acceptance.py` holds a head that changes `book/` or `exercises/` to a commands
review and a reading recorded in `publication/acceptance/reviews.toml`, keyed by the head's trees, and this head
has neither. The review's findings stay in its own evidence; the record holds only the declared fields.

## Goals / Non-Goals

**Goals:**

- Settle every point the review raised, the judgement calls included.
- Record the commands review and the reading so the head proves.

**Non-Goals:**

- Reopening the opening grammar or the pages' bodies beyond the points raised.
- A new outside walk of the subject layer.

## Decisions

| Finding                                                                                   | Decision                                                                                                       |
| ----------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------- |
| `publication/` **Supply** said every item is "pinned by a declaration and its checksum"   | The term says what a build or check reads and which of it is pinned; the page's Supply section owns the detail |
| `exercises/` **Applies to** named a document, not whom duties bind                        | It names the maintainer and anyone working in the directory; readers keep their starting point in the purpose  |
| `book/` **Part** carried an unsituated numbering fact                                     | The fact moves to `publication/`'s `front.typ` bullet, which owns how the contents are set                     |
| `book/` **Part** and the `parts/` folder could be taken for the same thing                | The **Module** term says the folder holds the chapter modules; the part groups them                            |
| `diagrams/` used "alternative descriptions" and "alternative text" for one field          | The page uses `alternative text` in both places                                                                |
| `diagrams/`'s caption-placement duty moved into the route, which states no rule           | The duty returns to the body paragraph; the route names only where the shared look lives                       |
| `publication/`'s list claimed every part of the directory and lacked `diagnostics/`       | The list gains the `diagnostics/` entry; the page diagnostics section still owns its detail                    |
| `exercises/` repeated the case composition and the model exception in two or three places | The **Case** term keeps the composition; the introduction states the exception once                            |

The review's point on `exercises/` **Ruler** ("one of the three can call a model") is settled the same way: the
term defines the ruler; the introduction states the exception once.

## Risks / Trade-offs

- Moving the numbering fact to `publication/` leaves `book/`'s **Part** term thin; the term's job is identity, and
  the contents' presentation belongs to the page that sets them.
- The record's counts are the ones the review states; a point added after the record is written would leave the
  record wrong, so the record follows the reviewer's verdict.
