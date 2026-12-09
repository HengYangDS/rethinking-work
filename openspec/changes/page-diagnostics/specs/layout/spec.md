## ADDED Requirements

### Requirement: Page reports of a built edition

The repository SHALL report an edition's pages from the built PDF and the book's own chapter marks: one ledger row per
chapter, the free body lines a page has left, the paragraphs whose last line is short, and the five layout rules a
candidate must meet before a layout run.

#### Scenario: A chapter's pages are reported

- **WHEN** the report runs on a built edition
- **THEN** one row prints the chapter's ledger row, its title as the page opens, its first and last page, its page
  count and the body lines on its last page, with the practice chapters, the closing and the appendices counting as
  rows of their own.

#### Scenario: Pages move

- **WHEN** the report runs against a baseline ledger and a chapter's page count or last-page line count changed
- **THEN** it prints that row alone, with its pages and line count before and after and the pages it now occupies, and
  prints no row whose two counts held.

#### Scenario: A rule is broken

- **WHEN** a page carries a closing character alone on a line, a justified line opens past the bound, a code block or
  a marked block is split below the least part, or a page is left short before a block that opens the next page
- **THEN** the report names that page and the rule's figures on one line, and the edition's test holds the same rule.

### Requirement: Page reports read one evaluation and the declaration

The reports SHALL read one evaluation of the book and the built PDF's own pages, whatever an invocation reports, and
SHALL take every length and mark they measure with from the layout module's declaration.

#### Scenario: A layout number changes

- **WHEN** the layout module changes a length the reports measure with
- **THEN** the reports read the new length from the declaration without an edit in the module, and a test fails when
  the module names the length itself.

#### Scenario: An invocation reports several things

- **WHEN** one invocation prints the ledger and the five rules together
- **THEN** the book is evaluated once and the PDF is read no more than once for its page boxes and once for its text,
  and a test holds the reports to a fixture built for them.
