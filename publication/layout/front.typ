// The cover and the contents, set from the layout's faces and sizes. The front matter gives the cover its words and the
// contents their heading; the entries come from the chapters and parts.
#import "style.typ": *
// The cover: the English title in capitals above the title, the subtitle, a rule, the tagline, and at the foot the
// author and the edition line.
#let cover(title-en: none, title: none, subtitle: none, tagline: none, author: none, edition: none) = [
  #set page(header: none, footer: none, numbering: none)
  #set par(first-line-indent: 0pt, justify: false)
  #v(13mm)
  #text(size: type-size.cover.title-en, fill: ink, tracking: 1.6pt, upper(title-en))
  #v(17mm)
  #text(font: body-faces.chinese, size: type-size.cover.title, weight: "bold", title)
  #v(8mm)
  #text(size: type-size.cover.subtitle, fill: ink, subtitle)
  #v(14mm)
  #line(length: 32mm, stroke: 1.6pt + slate)
  #v(8mm)
  #text(size: type-size.cover.text, tagline)
  #v(1fr)
  #text(size: type-size.cover.text, author)
  #v(3mm)
  #small(edition)
]
// The row under the preface's heading: the link back to the contents, where a chapter's navigation line has it.
#let preface-row = block(above: 0pt, below: 2 * space)[#grid(columns: (1fr, auto), [], contents-return())]
// The contents: the first outlined opening, then one group a part, in reading order, from the parts the chapters
// declare (`book/manuscript.typ`). Each entry gives the chapter's number, its title and its page; under it, one
// entry a section gives the level-2 heading's text and its page.
#let contents-entry(number, target) = context {
  let page = counter(page).at(target.location()).first()
  block(above: contents-step.chapter-above, below: contents-step.chapter-below, link(target.location(), grid(columns: (contents-number-width, 1fr, auto), column-gutter: contents-gap,
    text(font: sans-face, size: type-size.contents, fill: muted, number),
    text(size: type-size.contents, target.body),
    text(size: type-size.contents, fill: muted, str(page)),
  )))
}
// A section under its chapter: indented to the chapter's title, in the section size, linked to its heading.
#let contents-section(target) = context {
  let page = counter(page).at(target.location()).first()
  block(above: 0pt, below: contents-step.section, link(target.location(), grid(columns: (contents-number-width, 1fr, auto), column-gutter: contents-gap,
    [],
    pad(left: contents-indent, text(size: type-size.contents-section, fill: muted, plain-text(target.body))),
    text(size: type-size.contents-section, fill: muted, str(page)),
  )))
}
// The sections of the chapter that opens at `mark`: the level-2 headings after its level-1 heading and before the
// next chapter's level-1 heading, or the end of the book.
#let contents-sections(mark) = {
  let marks = query(<chapter-navigation>)
  let pos = marks.position(it => it.location() == mark.location())
  let next = if pos == none or pos + 1 >= marks.len() { none } else { marks.at(pos + 1) }
  let opening = query(heading.where(level: 1).before(mark.location())).last()
  let sections = heading.where(level: 2).after(opening.location())
  if next == none { query(sections) } else {
    let limit = query(heading.where(level: 1).before(next.location())).last()
    query(sections.before(limit.location()))
  }
}
#let contents-group(title, marks, page: none) = {
  [#metadata(title)<contents-group>]
  block(above: contents-step.group-above, below: contents-step.group-below, sticky: true, grid(columns: (contents-number-width, 1fr, auto), column-gutter: contents-gap,
    [],
    text(font: sans-face, weight: "bold", size: type-size.contents, fill: muted, title),
    text(font: sans-face, weight: "bold", size: type-size.contents, fill: muted, if page == none { "" } else { str(page) }),
  ))
  for mark in marks {
    contents-entry(chapter-label(mark), query(heading.where(level: 1).before(mark.location())).last())
    for section in contents-sections(mark) { contents-section(section) }
  }
}
#let contents() = {
  v(2 * space)
  columns(contents-columns, gutter: contents-gutter, {
    context contents-entry("", query(heading.where(level: 1, outlined: true)).first())
    context {
      let marks = query(<chapter-navigation>)
      let part-of(mark) = book-part.at(mark.location())
      for part in marks.map(part-of).dedup() {
        let title = if part.number == none { part.name } else { "第" + part.number + "部　" + part.name }
        let group = marks.filter(mark => part-of(mark) == part)
        let opening = query(<part-opening>).find(it => it.value == part)
        let page = if opening != none { counter(page).at(opening.location()).first() }
          else { counter(page).at(group.first().location()).first() }
        contents-group(title, group, page: page)
      }
    }
  })
}
