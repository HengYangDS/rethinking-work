## ADDED Requirements

### Requirement: The page ledger counts no page outside a chapter

A ledger row SHALL end on the page before the next chapter, part title page or colophon begins, so that a page that
stands outside every chapter is counted in no row, and a baseline whose row names another chapter than the build's row
of the same number SHALL be refused.

#### Scenario: A part opens on its own page

- **WHEN** a chapter is followed by a part's title page or by the colophon
- **THEN** the chapter's row ends on the page before it, with that page's body lines as its last-page lines.

#### Scenario: Chapters moved since the baseline

- **WHEN** a baseline's row names a chapter other than the one the build sets at that row
- **THEN** the report refuses the baseline and names the row and both chapters.
