// The helpers the page report's facts import from the edition's layout: the fixture has no layout
// helpers of its own, so it gives those facts their smallest reading.
#import "/layout/style.typ": *

#let plain-text(c) = repr(c)

#let chapter-label(nav) = if nav.value == none { "?" } else { repr(nav.value) }

#let book-part = state("book-part", (name: none, number: none))
