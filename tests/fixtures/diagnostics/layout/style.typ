// The page diagnostics' own fixture: the lengths and marks the reports read, and no rule of the edition's layout.
// A length here is the fixture's, not the book's; the reports must read every one of them from this file.

#let body-size = 10pt
#let body-line = 16pt
#let space = 4pt
#let open-most = 0.5em
#let split-least = 3 * body-line
#let whole-allowance = 2 * body-line
// Fewer than the seeded code block has, so its split is reported by the least part alone.
#let whole-lines = 4
#let closing-marks = "。，、；：？！）」』”’"
#let opening-marks = "“‘（"

// A chapter begins here: the report reads the mark after the chapter's heading, and the page's
// first body line names the row.
#let chapter(body) = [#body#metadata(none)<chapter-navigation>]

// A marked block: it may not be split below split-least on either page.
#let whole-block(body) = [#metadata(none)<block-start>#body#metadata(none)<block-end>]

// A block that opens the next page: the page before it may not be left short.
#let lead-in(body) = [#metadata("lead-in")<lead-in>#body]

// A part's title page, outside every chapter: no ledger row counts it.
#let part-page(body) = [#pagebreak()#metadata(none)<part-opening>#body]

// The colophon, a page outside every chapter after them all, as the book's is: no ledger row counts it.
#let colophon(body) = [#pagebreak()#metadata(none)<colophon>#body]

// The number pattern the table-alignment rule reads, the edition's own.
#let number-pattern = "^[−+\\-]?\\d[\\d,]*(\\.\\d+)?%?( ?/ ?\\d+)?$"
