// Document-level style over the unchanged publisher package.
#import "packages.typ": codly
#import "palette.typ": *
#let body-size = 10.5pt
// The text block holds a whole number of characters, so that a line of Chinese fills it without squeezing its
// punctuation: W3C clreq takes a line length of whole characters as the ground for adjusting punctuation.
#let measure-chars = 43
#let text-width = measure-chars * body-size
#let body-line = 16pt
#let body-edges = body-size
#let space = 4pt
// The space between paragraphs, which also separates a list, a code block, a table or a practice card
// from the text around it; a sample box (`note`) keeps less.
#let par-space = 2 * body-line - body-edges
// Horizontal alignment, one rule per kind of element (W3C clreq 2.1.3; CY/T 170—2019 7.2):
// - body paragraphs are justified, their last line flush left, and a justified line opens its characters by at most
//   `open-most`;
// - text set in a narrow measure (sample boxes, cards, table cells) is flush left, not justified, so that no line is
//   spread;
// - headings, captions inside boxes, list items and code are flush left;
// - a table's first column and its text columns are flush left, a column of numbers flush right on its units digit,
//   each heading over its column; nothing in a table is centred (`column-align`);
// - a figure is centred in the column and its caption centred under it, as a book sets them;
// - the contents set titles flush left and page numbers flush right; the running head sets the title left and the
//   chapter right; the folio is centred.
// What is read as one piece stays on one page while it is short: a block of at most this many
// body lines moves to the next page whole, and a taller one continues there.
#let whole-lines = 6
#let whole-height = whole-lines * body-line
// The most a page is left short when such a block moves whole: the block and the step from the
// paragraph above it. Layout checks read the bound from here.
#let whole-allowance = whole-height + par-space + body-edges
// A section heading stays on a page while this many body lines fit under it.
#let heading-lines = 3
// A table or sample box that continues on the next page leaves at least this much of itself on
// each page: a header with one row, or a box's last two lines, is less. Layout checks read it here.
#let split-least = 3 * body-line
// Justification opens the space between two Chinese characters of a line by at most this much;
// past it the line reads as letter-spaced. A Latin word or a command too long for the rest of a
// line leaves its room to be spread; the wording is changed there. Layout checks read it here.
#let open-most = 0.05em
// The most pages the edition holds, cover and back matter included (owner, 2026-11-22; raised to 210, 2026-12-17; raised to 256, 2026-12-19).
#let page-ceiling = 256
// The pieces of some content that carry its text, in order: strings and elements with a `text` field.
#let text-pieces(c) = {
  if type(c) == str { (c,) }
  else if c.has("text") { (c,) }
  else if c.has("children") { c.children.map(text-pieces).flatten() }
  else if c.has("body") { text-pieces(c.body) }
  else if c.has("child") { text-pieces(c.child) }
  else { () }
}
#let joined(pieces) = pieces.map(piece => if type(piece) == str { piece } else { piece.text }).join("") + ""
// The text a piece of content shows, as far as it can be read without layout: enough to see how a
// paragraph ends.
#let plain-text(c) = joined(text-pieces(c))
// The faces the edition uses, each declared once: the body's Chinese and Latin faces, the sans face of headings,
// tables and figures, and the code faces. The PDF embeds no other (tests/test_publication.py).
#let body-faces = (chinese: "Noto Serif CJK SC", latin: "Charis")
#let sans-face = "Noto Sans CJK SC"
// The face of commands and outputs; a paragraph set in it is a line of code.
#let code-face = ("DejaVu Sans Mono", sans-face, "Libertinus Serif")
#let declared-faces = (body-faces.chinese, body-faces.latin, sans-face, ..code-face).dedup()
// The type sizes, by the role a reader sees; the body's is `body-size`. Texts that stand together as one kind share a
// role: the navigation line under a chapter's title and its link back to the contents; a figure's detail and an
// arrow's label. Texts that only happen to share a size keep their own role.
#let type-size = (
  chapter: 25pt, section: 14pt, subsection: 11pt, lead: 11pt,
  box-title: 10pt, table: 9.5pt, table-head: 9pt, caption: 8.5pt, small: 8.5pt, navigation: 8pt,
  figure: 9.5pt, figure-detail: 8.5pt, contents: 9pt, contents-section: 8.5pt,
  cover: (title-en: 9pt, title: 39pt, subtitle: 15pt, text: 12pt),
)
// The language of the text, for hyphenation, line breaking and the PDF's metadata; the checks read it here.
#let language = (lang: "zh", region: "CN")
// What the edition asks of the publisher: language, paper, margins, faces and size. The entrypoint
// passes it with the edition's identity. The text block is centred: a side margin relative to the page is resolved
// against its width, so the paper's width is not written here.
#let publisher-design = (
  lang: language.lang, paper: "a4", cover: false, toc: false,
  margin: (x: 50% - text-width / 2, y: 22mm),
  fonts: (chinese: body-faces.chinese, english: body-faces.latin, japanese: body-faces.chinese, sans: sans-face, mono: code-face.first()),
  accent: ink, cjk-oblique: none, font-size: body-size,
)
// Punctuation marks around a curly quotation mark, set in cells. The body face's own quotation marks are narrow, so
// each mark of a run takes a full cell, as the other Chinese marks do, and two marks side by side take one and a half
// (clreq, adjacent punctuation): the half between them is dropped where one of them leaves it blank. Closing marks
// sit at the left of their cell and opening marks at the right. A run is joined to its neighbours where a line may not
// break: before a closing mark, after an opening one, and nowhere inside it (GB/T 15834—2011 5.1.1, 5.1.3).
#let opening-marks = "“‘（"
// Closing marks, with which no line may begin (GB/T 15834—2011 5.1.3); the checks find any line that does.
#let closing-marks = "，。、；：？！）」』”’》"
#let quote-run(run) = {
  let marks = run.clusters()
  let opens(c) = opening-marks.contains(c)
  // Each adjacent pair drops one half cell, from the mark that leaves that half blank: the left mark if it is a
  // closing one, else the right mark if it is an opening one.
  let widths = marks.map(_ => 1em)
  for i in range(marks.len() - 1) {
    if not opens(marks.at(i)) { widths.at(i) -= 0.5em }
    else if opens(marks.at(i + 1)) { widths.at(i + 1) -= 0.5em }
  }
  // At the start of a line the blank half before an opening mark is dropped, and at the end of a line the blank half
  // after a closing mark (clreq 6.3.2.3), as the body face's own marks hang there: that half is weak spacing, which a
  // line break or the edge of a paragraph removes.
  let lead = if opens(marks.first()) { widths.at(0) -= 0.5em; h(0.5em, weak: true) }
  let trail = if not opens(marks.last()) { widths.at(-1) -= 0.5em; sym.wj + h(0.5em, weak: true) }
  // The marks of a run never part: a line may not break inside it.
  let cells = marks.zip(widths).map(((c, w)) => box(width: w, align(if opens(c) { right } else { left }, c))).join(sym.wj)
  let body = (if opens(marks.first()) { none } else { sym.wj }) + cells + (if opens(marks.last()) { sym.wj } else { none })
  lead + body + trail
}
// What was set last in the text: a paragraph, a lead-in (below), or another block, which every other
// block records after itself.
#let last-set = state("last-set", "block")
// The widest inline command, in display width, that is kept on one line.
#let inline-command-width = 44
#let display-width(text) = text.clusters().map(c => if c.match(regex("[\\p{Han}\\p{Hiragana}\\p{Katakana}\\p{Hangul}\u{3000}-\u{303F}\u{FF00}-\u{FFEF}]")) != none { 2 } else { 1 }).sum(default: 0)
#let zh-number(n) = {
  let digits = ("零", "一", "二", "三", "四", "五", "六", "七", "八", "九")
  let (tens, ones) = (calc.div-euclid(n, 10), calc.rem(n, 10))
  let unit = if ones > 0 { digits.at(ones) } else { "" }
  if tens == 0 { digits.at(ones) } else if tens == 1 { "十" + unit } else { digits.at(tens) + "十" + unit }
}
// A chapter's number comes from its place in the reading order (`book/manuscript.typ`), counted within its kind: a
// chapter is 01, 02…, a practice 练一, 练二…, an appendix A, B…. The closing and the afterword are not counted; each
// gives its `mark` and its head. The index gives an empty mark: it is not counted and has no label. An opening's navigation mark holds its kind and mark; its number is read here.
#let chapter-kinds = (
  chapter: (count: n => if n < 10 { "0" + str(n) } else { str(n) }, head: auto),
  practice: (count: n => "练" + zh-number(n), head: auto),
  appendix: (count: n => numbering("A", n), head: "附录"),
)
#let chapter-label(nav) = if nav.value.mark != none { nav.value.mark } else {
  (chapter-kinds.at(nav.value.kind).count)(counter("book-" + nav.value.kind).at(nav.location()).first())
}
#let publication-design(body) = {
  set text(..language, top-edge: .8em, bottom-edge: -.2em)
  // The running head: the book's title on the left; on the right the chapter the page belongs to, with the number the
  // contents give it (01, 练一, A, 终), and before the first chapter the last top-level heading (序, 目录). It replaces
  // Neat Book's head (src/book.typ), which names the chapter without its number, and keeps that head's size, colour
  // and rule.
  set page(header: context {
    let before(it) = it.location().page() <= here().page()
    let marks = query(<chapter-navigation>).filter(before)
    let openings = query(<part-opening>).filter(before)
    let headings = query(heading.where(level: 1)).filter(before)
    // A part's title page heads with the part, not with the chapter it follows.
    let open = if openings.len() > 0 { openings.last() }
    let mark = if marks.len() > 0 { marks.last() }
    // The colophon closes the book and belongs to no chapter: its head carries the book's title alone.
    let colophon = query(<colophon>).filter(before)
    let current = if colophon.len() > 0 { "" } else if open != none and (mark == none or open.location().page() >= mark.location().page()) {
      [#open.value.number#h(1em)#open.value.name]
    } else if mark != none {
      let label = chapter-label(mark)
      // A section that starts after the chapter's opening page names the page it runs on.
      let sections = query(heading.where(level: 2)).filter(it => it.location().page() <= here().page() and it.location().page() > mark.location().page())
      let section = if sections.len() > 0 { plain-text(sections.last().body) }
      [#if label != "" [#label#h(1em)]#query(heading.where(level: 1).before(mark.location())).last().body#if section != none [#h(0.8em)#sym.dot.c#h(0.8em)#section]]
    } else if headings.len() > 0 { headings.last().body }
    set text(size: 8pt, fill: muted)
    set par(first-line-indent: 0pt)
    block(width: 100%, inset: (bottom: 5pt), stroke: (bottom: .35pt + rule))[#document.title #h(1fr) #current]
  })
  // Chinese inside commands and outputs takes the sans face, not the serif body face. A symbol that
  // neither face holds, such as ℹ, takes Typst's own Libertinus Serif, declared as a fallback here
  // rather than reached by accident.
  // Inline code sets on the body baseline, where the mono face puts its glyphs about half a point low
  // against Chinese. Raise it and give the lift back to the edges, so the line box keeps its height.
  show raw.where(block: false): set text(baseline: -0.08em, top-edge: .88em, bottom-edge: -.12em)
  // The rule reads no context: spacing inside `context` survives the edge of a paragraph, and a line may not break
  // between it and its neighbours. Curly marks in code are Chinese text in comments and take the same cells.
  show regex("[，。：；、？！（）]*[“”‘’][，。：；、？！（）“”‘’]*"): it => quote-run(it.text)
  // A number keeps the date, week or time unit after it on its line: 2026 年 11 月, 4 周, 45 秒. A number in Chinese
  // numerals is not broken between its characters, as one in Arabic numerals is not: 十一, 四百四十.
  show regex("\d [年月日周时分秒]"): it => it.text.replace(" ", "\u{a0}")
  // A number keeps 第 before it, and a range its wave line and its unit: 第 2～3 周 and 2～3 周 each stay one piece,
  // and a line neither ends with 第 nor begins inside the range.
  show regex("第\\s*[0-9]+(～[0-9]+)?( [年月日周时分秒])?"): box
  show regex("[0-9]+～[0-9]+( [年月日周时分秒])?"): box
  show regex("[零一二两三四五六七八九十百千万亿]{2,}"): box
  // A paragraph does not end with a character alone on its last line: the line breaker weighs such
  // a runt heavily against the other breaks it can choose.
  set text(costs: (runt: 200%))
  set heading(numbering: none)
  show heading.where(level: 1): it => {
    block(above: 6 * space, below: 3 * space, sticky: true)[
      #text(font: sans-face, weight: "bold", size: type-size.chapter, it.body)
      #v(2 * space)
      #line(length: 100%, stroke: .6pt + rule)
    ]
  }
  set figure(numbering: "1")
  set par(first-line-indent: 0pt, leading: body-line - body-edges, spacing: par-space)
  show heading.where(level: 2): set block(above: 6 * space, below: 2 * space)
  show heading.where(level: 2): set text(size: type-size.section)
  show heading.where(level: 3): set block(above: 4 * space, below: 2 * space)
  show heading.where(level: 3): set text(size: type-size.subsection)
  // A section heading starts the next page unless `heading-lines` body lines fit under it; the
  // reserved space is taken back afterwards, so spacing on the page is unchanged.
  show heading.where(level: 2).or(heading.where(level: 3)): it => {
    let reserve = heading-lines * body-line
    block(breakable: false, sticky: true, it + v(reserve))
    v(-reserve)
  }
  // A command is copied from one place, so a code block stays whole up to `whole-lines` lines;
  // a longer one may continue on the next page, between two commands, never inside a command continued
  // with `\`, which a test of the whole book holds. Its frame has no space of its own: like a list, it
  // takes the paragraph step after a lead-in and counts as a paragraph for what follows it.
  show raw.where(block: true): it => {
    context if last-set.get() == "lead-in" { v(par.spacing) }
    show: codly.set_(breakable: it.lines.len() > whole-lines)
    it
    last-set.update("paragraph")
  }
  // A run of marks ends with a word joiner (`quote-run`), which trim keeps.
  let introduces(words) = words.replace(sym.wj, "").trim().ends-with("：")
  // The step above a paragraph, from what was set before it. The context that reads that state holds the
  // paragraph's text pieces and not the paragraph: a paragraph with a link is other content in a layout pass that
  // sees the link's target on another page, and the state would then be read as it stands where the book ends.
  let step-above(pieces) = context {
    let before = last-set.get()
    if introduces(joined(pieces)) { if before != "block" { v(par.spacing, weak: true) } }
    else if before == "lead-in" { v(par.spacing) }
  }
  // A paragraph that ends with a colon introduces what follows it: a command, a box, a table or a
  // list. It stays with that block, so that it never ends a page whose next page holds what it
  // introduces. Set after a paragraph, it takes the paragraph step above it; after any other block it
  // takes none, so that block's own step below applies, as it does for any paragraph; below it, the
  // next block's own step applies. Its mark lets layout checks bound the room it leaves when it moves.
  // A paragraph directly before a chapter's closing block sticks to it, so that a closing that follows a
  // paragraph is not set on a page of its own. `sticky` holds a block to the block after it; the closing itself
  // cannot hold to the block before it. Only the last locatable block-level element before the closing sticks: a
  // paragraph, table, list, enumeration, code block, heading or figure, a paragraph inside a quote, grid or block
  // included. When one of these stands between, the paragraph stays where it is.
  // shortcut: a bare spacing or page break is not locatable in Typst 0.15, so it does not break the stick;
  // upgrade when Typst can locate them or a chapter puts one before its closing.
  // Locations are compared, not positions: here() moves with a sticky block as it shifts, so a position
  // comparison never settles.
  let stick-to-closing(body, own) = {
    let closing-block = query(selector(<closing-block>).after(own)).at(0, default: none)
    if closing-block == none { return body }
    let before = query(
      selector(par)
        .or(selector(table))
        .or(selector(list))
        .or(selector(enum))
        .or(selector(raw.where(block: true)))
        .or(selector(heading))
        .or(selector(figure))
        .before(closing-block.location())
    ).last(default: none)
    if before != none and before.location() == own { block(sticky: true, body) } else { body }
  }
  // Codly sets each line of code as a paragraph of its own; such a paragraph is left as it is.
  show par: it => context {
    let first = if it.body.has("children") { it.body.children.at(0, default: none) } else { it.body }
    let second = if it.body.has("children") { it.body.children.at(1, default: none) } else { none }
    if text.font.first() == lower(code-face.first()) {
      it
    } else if (first != none and repr(first.func()) == "h"
      and first.at("amount", default: none) == -0.5em
      and second != none and repr(second.func()) == "metadata"
      and second.at("value", default: none) == "shifted-par") {
      // The paragraph shifted by the opening-mark branch below, shown again: the half cell is already taken,
      // and this is the paragraph the layout places, so it is the one compared with the closing's neighbour.
      stick-to-closing(it, it.location())
    } else {
      let pieces = text-pieces(it.body)
      let words = joined(pieces)
      // A paragraph that opens inside an element (bold, emphasis, a link) with an opening mark: the element's
      // boundary keeps the weak half cell before the mark from going at the start, so the paragraph takes it
      // back, and then runs the same lead-in and state logic as any other paragraph.
      let shown = if (first != none and repr(first.func()) == "tag"
        and opening-marks.contains(words.clusters().at(0, default: " "))) {
        par(h(-0.5em) + metadata("shifted-par") + it.body)
      } else {
        stick-to-closing(it, it.location())
      }
      if introduces(words) {
        step-above(pieces)
        block(sticky: true, above: 0pt, below: 0pt, [#metadata(none)<lead-in>#shown])
        last-set.update("lead-in")
      } else {
        step-above(pieces)
        shown
        last-set.update("paragraph")
      }
    }
  }
  // A block records itself before what it holds as well as after, so that its own first paragraph
  // is not read as following a lead-in.
  show heading: it => { last-set.update("block"); it; last-set.update("block") }
  show figure: it => { last-set.update("block"); it; last-set.update("block") }
  // A list is spaced like a paragraph: it has no space of its own, takes the paragraph step after a
  // lead-in, and counts as a paragraph for what follows it.
  // A list item's text starts on the character grid, two cells in, so a full line of an item holds whole characters,
  // as a body line does: a bullet sits centred in the first cell, a number with its point starts at the margin.
  set list(indent: 0pt, body-indent: 0pt, marker: box(width: 2em, align(left, box(width: 1em, align(center, sym.bullet)))))
  set enum(indent: 0pt, body-indent: 0pt, number-align: start + top, numbering: n => box(width: 2em, [#n.]))
  show list: it => context {
    if last-set.get() == "lead-in" { v(par.spacing) }
    last-set.update("block"); it; last-set.update("paragraph")
  }
  show enum: it => context {
    if last-set.get() == "lead-in" { v(par.spacing) }
    last-set.update("block"); it; last-set.update("paragraph")
  }
  show figure.caption: set text(size: type-size.caption, fill: muted)
  // Commands are meant to be copied: no line-number gutter in the text layer, and a short inline command never breaks
  // across lines. A box may break on either side, so the word joiner keeps a closing mark that follows the command on
  // its line: no line opens with one. Short is measured in display width: a Chinese character is set about twice as
  // wide as a code letter.
  show: codly.set_(gutters: ())
  show raw.where(block: false): it => if display-width(it.text) <= inline-command-width { box(it) + sym.wj } else { it }
  body
}
#let small(body) = text(size: type-size.small, fill: muted, body)
// Sets a block whole when it is short and lets it continue on the next page when it is tall. Its
// height is measured in the width it will take. Its spacing, unless given, is the paragraph spacing
// in force where it is called. `mark` labels the block for layout checks; `most` is the tallest it sets whole.
#let flow-block(body, above: auto, below: auto, mark: none, most: whole-height, ..args) = block(
  above: above, below: below, width: 100%,
  layout(size => {
    let whole = measure(width: size.width, block(..args, body)).height <= most
    // Zero-size marks at the start and end of the content let layout checks see where it splits.
    [#block(breakable: not whole, ..args, [#last-set.update("block")#metadata(none)<block-start>#body#metadata(none)<block-end>])#mark]
  }),
) + last-set.update("block")
// A practice question and its answer. A question takes the next number in its chapter (every chapter opening
// starts the count again); its answer, set in the chapter's closing section, reads the number from the question's
// label, and each links to the other, so the two cannot disagree. The compile fails on a question without an
// answer, an answer without a question, a second answer to one question, and an answer whose label marks
// something that is not a question. Further arguments of a question name a variation, as in 第 3 题，换一个条件。
#let question-number = counter("question")
#let answer-label(tag) = label(str(tag) + "-answer")
#let question-title(number, ..variation) = strong[第 #number 题#variation.pos().map(v => [，#v]).join()。]
#let question(tag, ..variation) = [#question-number.step()#metadata("question")#tag#context link(
  answer-label(tag), question-title(question-number.get().first(), ..variation))]
#let answer(tag) = [#metadata("answer")#answer-label(tag)#context {
  // A label that exists but marks no question is refused here; a label that does not exist is refused by the link.
  let marked = query(tag)
  if marked.len() > 0 and marked.first().at("value", default: none) != "question" {
    panic("answer: " + repr(tag) + " does not mark a question")
  }
  link(tag, question-title(question-number.at(tag).first()))
}]
// A reference in the prose to a question, 第 2 题, reads its number from the question's label, as `answer` does.
#let question-ref(tag) = context link(tag, [第 #question-number.at(tag).first() 题])
// A reference to a chapter, a practice or an appendix is derived from the number its opening
// takes from the reading order, so a reordering changes every reference with it. `chapref` writes 第三章, 练一 or
// 附录 D, linked unless `link: false`, and names one target; `chaprun` writes several targets as 第九、十章.
// `chapnum` writes the opening's number, linked, as the tables list it.
#let chapter-number(target) = {
  let page = locate(target).page()
  let mark = query(<chapter-navigation>).find(it => it.location().page() == page)
  if mark == none { panic("chapref: " + repr(target) + " is not on a chapter's opening page") }
  chapter-label(mark)
}
// Only chapters, practices and appendices are cited by name; the closing, the afterword and the index are not, and
// a citation of one fails the compile rather than print 「附录 终」.
#let chapter-name(number) = {
  if number.match(regex("^\d+$")) != none { "第" + zh-number(int(number)) + "章" }
  else if number.starts-with("练") { number }
  else if number.match(regex("^[A-Z]$")) != none { "附录 " + number }
  else { panic("no name to cite the opening " + repr(number) + " by") }
}
#let chapref(target, link: true) = context {
  let text = chapter-name(chapter-number(target))
  if link { std.link(target, text) } else { text }
}
#let chapnum(target) = context std.link(target, chapter-number(target))
// A range of chapters, 第十八至二十一章, one chapter alone, 第三十一章, and a list, 第十、十一、十二章;
// each prints as the book writes it, from the openings' numbers, and links to its first chapter.
#let chapspan(first, last, link: true) = context {
  let (a, b) = (chapter-number(first), chapter-number(last))
  let text = if a == b { [第#zh-number(int(a))章] } else { [第#zh-number(int(a))至#zh-number(int(b))章] }
  if link { std.link(first, text) } else { text }
}
#let chaprun(..targets, link: true) = context {
  let numbers = targets.pos().map(chapter-number)
  let text = [第#numbers.map(n => zh-number(int(n))).join("、")章]
  if link { std.link(targets.pos().first(), text) } else { text }
}
#let contents-return() = link(<contents>, text(font: sans-face, size: type-size.navigation, fill: muted)[返回目录 ↗])
// The part a chapter belongs to, declared once for its chapters in `book/manuscript.typ`: its number and name head
// each chapter and group the contents. A part's number is its place among the numbered parts; the back group has
// none, and its chapters name their own heads.
#let book-part = state("book-part", none)
// A reference to a part is derived in the same way, by the part's name, from the parts the chapters stand in.
// `partref` writes 第三部, or 第三、四部 for several; `partspan` writes 第二至第五部; `part-chapters` writes how many
// chapters a part has, 三, practices and appendices not counted; `partrel` checks a relative one. A part has no
// opening of its own to link to.
#let part-number(name) = {
  let part = query(<chapter-navigation>).map(it => book-part.at(it.location())).find(it => it.name == name)
  if part == none or part.number == none { panic("partref: no numbered part is named " + repr(name)) }
  part.number
}
#let partref(..names) = context [第#names.pos().map(part-number).join("、")部]
#let partspan(first, last) = context [第#part-number(first)至第#part-number(last)部]
// A relative reference to a part, 上一部 or 下一部, names the part it means, so that a reordering that makes it point
// elsewhere stops the build instead of printing a wrong word.
#let partrel(word, name) = context {
  let numbered = query(<chapter-navigation>).map(it => book-part.at(it.location())).filter(it => it.number != none)
  let names = numbered.map(it => it.name).dedup()
  let here = names.position(it => it == book-part.get().name)
  let step = ("上一部": -1, "下一部": 1).at(word, default: none)
  if step == none { panic("partrel: " + repr(word) + " is neither 上一部 nor 下一部") }
  let at = if here == none { -1 } else { here + step }
  if at < 0 or names.at(at, default: none) != name {
    panic("partrel: " + word + " of " + repr(book-part.get().name) + " is not " + repr(name))
  }
  word
}
#let part-chapters(name) = context {
  let _ = part-number(name)
  let marks = query(<chapter-navigation>).filter(it => it.value.kind == "chapter")
  zh-number(marks.filter(it => book-part.at(it.location()).name == name).len())
}
#let chapter(title, lead, kind: "chapter", mark: none, head: auto) = {
  set heading(numbering: none)
  pagebreak(weak: true)
  heading(level: 1)[#title]
  question-number.update(0)
  let counted = counter("book-" + kind)
  if mark == none { counted.step() }
  let head = if head == auto and mark == none { chapter-kinds.at(kind).head } else { head }
  block(above: 0pt, below: 2 * space, sticky: true)[
    #set par(first-line-indent: 0pt, leading: 5.5pt, spacing: 2 * space)
    #metadata((kind: kind, mark: mark))<chapter-navigation>
    #grid(columns: (1fr, auto),
      text(font: sans-face, size: type-size.navigation, fill: muted)[#context {
        let n = if mark == none { (chapter-kinds.at(kind).count)(counted.get().first()) } else { mark }
        if head == auto { let part = book-part.get(); [#part.number / #part.name / #n] } else if n == "" [#head] else [#head / #n]
      }],
      contents-return(),
    )
    #parbreak()
    #text(size: type-size.lead, fill: ink)[#lead]
  ]
  last-set.update("block")
}
// A part opens on a page of its own: its number and name, a rule, one sentence on what the part asks, where the part
// sits in the book, and, where the part answers questions it lists, the question and the chapter that answers it. It is
// the part's opening: the running head names it and the contents give its page. No chapter numbering counts it and
// nothing cites it.
#let part-page(asks, hint: none, map: none, span: none) = context {
  let part = book-part.get()
  pagebreak(weak: false)
  [#metadata((number: part.number, name: part.name))<part-opening>]
  block(above: 30mm, below: 0pt)[
    #set par(first-line-indent: 0pt, justify: false)
    #text(font: sans-face, size: type-size.section, fill: muted)[第#(part.number)部]
    #v(7mm)
    #text(size: type-size.chapter, weight: "bold")[#part.name]
    #v(11mm)
    #line(length: 34mm, stroke: 1.2pt + slate)
    #v(11mm)
    #block(width: 80%, text(size: type-size.lead, fill: ink, asks))
  ]
  if map != none {
    v(12mm)
    block(width: 80%)[
      #set par(first-line-indent: 0pt, justify: false, leading: 7pt)
      #for (question, answer) in map {
        grid(columns: (1fr, auto),
          text(size: type-size.small, fill: ink)[#question],
          text(font: sans-face, size: type-size.small, fill: muted)[#answer])
        v(2mm)
      }
    ]
  }
  v(1fr)
  if span != none or hint != none {
    block(width: 80%)[
      #set par(first-line-indent: 0pt, justify: false, leading: 7pt)
      #if span != none { text(font: sans-face, size: type-size.small, fill: muted)[本部#span] }
      #if span != none and hint != none { v(3mm) }
      #if hint != none { text(font: sans-face, size: type-size.small, fill: muted, hint) }
    ]
  }
}
// Keep a chapter's closing lines with the paragraph before them, so that one
// or two lines are not stranded on a page of their own.
// The label lets layout checks find a chapter's closing block, whose lone paragraph Typst does not
// report as a `par`.
#let closing(body) = [#block(breakable: false, [#last-set.update("block")#body]) <closing-block>#last-set.update("block")]
// A practice card is read as one piece, like a sample box: its title and items stay on one page while
// they are short, and a taller card continues on the next page with the declared least part on each.
// The step under its title is not a line of the card, so a card of `whole-lines` lines and a title
// still moves whole.
// The title's label lets layout checks treat it as a break, since its lone line is not reported as a
// `par`; the card's mark lets them see where it splits.
// An index mark: the passage it stands in explains the entry, and the index prints the page. It prints nothing. An
// entry may stand under another (`sub`): a practice card stands under 要点, and `card` marks it from its title.
#let idx(entry, sub: none) = [#metadata((entry: entry, sub: sub))<index-mark>]
#let card(title, body, number: none) = flow-block(mark: <card>, above: par-space, below: par-space, most: whole-height + par-space)[
  #block(sticky: true, above: 0pt, below: par-space,
    strong(if number == none { title } else { [做法清单 #number#h(0.4em)：#title] })) <card-title>
  #metadata(plain-text(title))<card-name>
  #{ if number != none { idx("做法清单", sub: plain-text(title)) } else {
    let (kind, ..name) = plain-text(title).split("："); if name.len() > 0 { idx(kind, sub: name.join("：")) } } }
  #body
]
// A 做法清单 card takes its number from its place in the reading order: inserting, removing or moving a card renumbers
// every later one, with no number written at a card. The mark gives the checks each card's name; the count gives the
// back matter the number of cards.
#let checklist-count = counter("checklist")
#let checklist(name, body) = {
  checklist-count.step()
  [#metadata((name: plain-text(name)))<checklist>]
  card(name, body, number: context checklist-count.get().first())
}
// A practice group's plan: roughly how long the group takes and the mark by which a reader knows it is done. The goal
// is the chapter's lead. Declared here, printed as one paragraph, and read by the checks from the mark.
#let practice-plan(time: none, done: none) = {
  if time == none or done == none { panic("practice-plan: time and done are both required") }
  [#metadata((time: plain-text(time), done: plain-text(done)))<practice-plan>#time。做完的标准是#done。]
}
#let note(title, body) = flow-block(width: 100%, fill: tint, mark: <sample-box>,
  stroke: (left: 1.5pt + slate), inset: (x: 3 * space, y: 2.5 * space), above: 3 * space, below: 3 * space)[
  #set par(first-line-indent: 0pt, justify: false, leading: 5.5pt, spacing: 13.5pt)
  #block(sticky: true, above: 0pt, below: 2 * space)[#text(font: sans-face, weight: "bold", size: type-size.box-title, title)]
  #body
]
// Whether a cell holds a number alone: digits with their separators, sign and percent, or a count of a total such as
// 5 / 6 (CY/T 170—2019 7.2.2.4 aligns such a column on its units digit; the book's numbers have no decimals within a
// column, so the units digit is the right edge). A cell of words, a range, a unit or a mixed value is not a number.
// The pattern reads alike in Typst and Python; the checks read it here.
#let number-pattern = "^[−+\\-]?\\d[\\d,]*(\\.\\d+)?%?( ?/ ?\\d+)?$"
#let number-cell(c) = plain-text(c).trim().match(regex(number-pattern)) != none
// How a table's columns are set, after CY/T 170—2019 7.2.2: the first column names its rows and is set flush left
// (7.2.2.2), whatever it holds, so a step or request number stays a label; any other column whose body cells all hold
// numbers is set flush right on the units digit (7.2.2.4), its header with it so that each heading stands over its
// column; every other column, its header included, is set flush left, as text is read (7.2.2.5). Nothing in a table is
// centred or justified.
#let column-align(cells, n) = {
  let body = cells.slice(n)
  range(n).map(i => if i == 0 { left } else {
    let column = body.enumerate().filter(((k, _)) => calc.rem(k, n) == i).map(((_, c)) => c)
    let filled = column.filter(c => plain-text(c).trim() != "")
    if filled.len() > 0 and filled.all(number-cell) { right } else { left }
  })
}
// A table takes the next number in reading order and a title (CY/T 170—2019 4.2.1, 4.2.2), numbered through the book
// as the figures are (4.2.1.6). Number and title stand centred over the table's top line, one character's space apart,
// in the sans face, bold, at the table's size (7.2.1, 7.3.2), and stay on the page where the table starts. A table that
// continues on the next page repeats its header there under 表 N（续） (7.4.2.2): the header's first row is empty on the
// table's first page. The compile fails on a table without a title. A table that the text cites from elsewhere carries
// a label, and `tabref` prints its number. A table taken from another (`source`, that table's label) says so after its
// title, 「（取自表 N）」, with the number read from the label.
#let table-number = counter("book-table")
#let matrix(title: none, tag: none, source: none, columns: (1.05fr, 1.4fr, 1.55fr), ..args) = {
  let cells = args.pos()
  if title == none { panic("matrix: the table headed " + repr(plain-text(cells.first())) + " has no title") }
  // A table that continues on the next page repeats its header and keeps each row whole. Its title
  // stands two units under the text above, whether that text is a lead-in or not, and the table
  // counts as a paragraph for what follows it. Its cells are ragged but broken by the optimizing
  // line breaker, under which alone the cost of a runt holds there.
  set par(justify: false, first-line-indent: 0pt, leading: 4.5pt, spacing: 2 * space, linebreaks: "optimized")
  set text(size: type-size.table)
  set table.cell(breakable: false)
  // The column heads: the table's first row, under the row that carries 「表 N（续）」 on a later page.
  show table.cell.where(y: 1): set text(font: sans-face, weight: "bold", size: type-size.table-head)
  let n = columns.len()
  let aligns = column-align(cells, n)
  let heading = table.cell(colspan: n, align: center, stroke: (top: none, x: none), inset: 0pt, context {
    let first = query(selector(<table-start>).before(here())).last().location().page()
    if here().page() != first {
      block(inset: (bottom: 1.5 * space), text(font: sans-face, weight: "bold")[表 #table-number.get().first()（续）])
    }
  })
  let titled(linked) = if source == none { title } else {
    let number = [表 #table-number.at(source).first()]
    [#title（取自#if linked { link(source, number) } else { number }）]
  }
  table-number.step()
  block(above: 2 * space, below: 1.5 * space, sticky: true, width: 100%, align(center, text(font: sans-face, weight: "bold",
    [表 #context table-number.get().first()#h(1em)#context titled(true)])))
  flow-block(width: 100%, above: 0pt, [#context [#metadata(titled(false))<table-start>]#if tag != none [#metadata("table")#tag]#table(
    columns: columns, align: (x, _) => aligns.at(x) + top, inset: (x: 2 * space, y: 1.5 * space),
    stroke: (x: none, y: .4pt + rule),
    table.header(heading, ..cells.slice(0, n)), ..cells.slice(n))])
  last-set.update("paragraph")
}
// A citation of a table in another chapter, practice or appendix names that place every time, as `chapref` writes it
// and without 的: 附录 D 表 46, 第十九章表 30; a table of the same opening is cited by its number alone. `place: false`
// leaves the place out where the sentence has just named it (附录 D 的第二种运行和表 46).
// A pointer to a row names a cell of that row as the table prints it, without a bracketed gloss that follows the name
// (“歧义先问” for 歧义先问（丙组、丁组）): 表 N 中“歧义先问”一行. The compile fails when no cell of the table reads so.
#let tabref(tag, row: none, place: true) = context {
  let marked = query(tag)
  if marked.len() == 0 or marked.first().at("value", default: none) != "table" {
    panic("tabref: " + repr(tag) + " does not mark a table")
  }
  let opening(at) = query(selector(<chapter-navigation>).before(at)).last()
  let home = opening(marked.first().location())
  let named = if place and home.location() != opening(here()).location() { chapter-name(chapter-label(home)) }
  let number = link(tag)[#(named)表~#table-number.at(tag).first()]
  if row == none { return number }
  // Only the body cells take part: a column heading or footer is not a row.
  let cells = query(selector(table).after(tag)).first().children.filter(c => c.func() == table.cell)
  let name = plain-text(row).trim()
  if not cells.any(c => { let cell = plain-text(c.body).trim(); cell == name or cell.starts-with(name + "（") }) {
    panic("tabref: no cell of the table " + repr(tag) + " reads " + repr(name))
  }
  [#(number)中“#row”一行]
}
// A citation of a figure in another chapter names that place every time, as `tabref` writes it; a figure of the
// same opening is cited by its number alone. `place: false` leaves the place out where the sentence has just named it.
#let figref(tag, place: true) = context {
  let marked = query(tag)
  if (marked.len() != 1 or marked.first().func() != figure
    or marked.first().at("kind", default: none) != image) {
    panic("figref: " + repr(tag) + " does not mark an image figure")
  }
  let opening(at) = query(selector(<chapter-navigation>).before(at)).last()
  let home = opening(marked.first().location())
  let named = if place and home.location() != opening(here()).location() { chapter-name(chapter-label(home)) }
  link(tag)[#(named)图~#counter(figure.where(kind: image)).at(tag).first()]
}
// The index: each entry once, in the order of the sort key declared for it (Hanyu Pinyin with tone numbers for a
// Chinese entry, the name for a Latin one), under the initial letter of its key, with the pages of its marks, each page
// linked to its mark; the entries under one stand below it. A key is named `entry` or `entry/sub`. The compile fails on
// a mark whose entry has no key, and on a key that no mark uses.
// The index's columns: how many stand across the text block, and the gap between two of them, which
// the checks read to place a reader's entry in the column it stands in.
#let index-columns = 3
#let index-gutter = 4 * space
// The contents' columns: how many stand across the text block, and the gap between two of them.
#let contents-columns = 2
#let contents-gutter = 8 * space
// The contents' steps: the space under a section entry, above and under a chapter entry, above and under a
// part's row, and the gap between an entry's title and its page number. Neighbouring blocks take the larger of
// the two steps, so a chapter stands nearer its own first section than to the chapter above it, and a part's row
// stands farthest from what is above it. The checks read them here.
#let contents-step = (
  section: 0.75 * space,
  chapter-above: 3 * space,
  chapter-below: 1.5 * space,
  group-above: 4 * space,
  group-below: 2 * space,
)
// The contents' gap before its page numbers, the width of its number column, and how far a section entry
// stands in from its chapter's title. The checks read them here.
#let contents-gap = 2 * space
#let contents-number-width = 11mm
#let contents-indent = 7mm
#let book-index(keys) = context {
  let marks = query(<index-mark>)
  let name(m) = if m.value.sub == none { m.value.entry } else { m.value.entry + "/" + m.value.sub }
  let named = marks.map(name).dedup()
  for n in named { if n not in keys { panic("index: no sort key for " + repr(n)) } }
  for m in marks {
    if m.value.sub != none and m.value.entry not in keys {
      panic("index: no parent sort key for " + repr(m.value.entry))
    }
  }
  for n in keys.keys() {
    if n not in named and not named.any(it => it.starts-with(n + "/")) { panic("index: no mark for " + repr(n)) }
  }
  let pages(n) = {
    let seen = ()
    let found = ()
    for m in marks.filter(m => name(m) == n) {
      let folio = counter(page).at(m.location()).first()
      if folio not in seen { seen.push(folio); found.push(link(m.location(), str(folio))) }
    }
    found.join("，")
  }
  let order(names) = names.sorted(key: n => keys.at(n))
  let top = order(keys.keys().filter(n => "/" not in n))
  set text(size: type-size.contents)
  // Each entry is a block, not a paragraph: the index is a list set in its own size, and the checks of body
  // paragraphs (their steps and indents) pass it by.
  set par(first-line-indent: 0pt, justify: false, leading: 4.0pt, hanging-indent: 2em)
  set block(spacing: 3.2pt)
  // An entry stands whole in its column: a break inside one sets its name and its pages in
  // different columns, and a reader looking one up finds half of it.
  columns(index-columns, gutter: index-gutter, {
    for letter in top.map(n => upper(keys.at(n).first())).dedup() {
      block(above: 3 * space, below: 1 * space, sticky: true, text(font: sans-face, weight: "bold", letter))
      for n in top.filter(n => upper(keys.at(n).first()) == letter) {
        block(breakable: false)[#n#h(1em)#pages(n)]
        for sub in order(keys.keys().filter(it => it.starts-with(n + "/"))) {
          // The indent is the block's, not a space in its text, so a sub-entry too wide for one
          // line sits its continuation at its own indent instead of at the parent's.
          block(breakable: false, inset: (left: 1em))[#sub.slice(n.len() + 1)#h(1em)#pages(sub)]
        }
      }
    }
  })
}
// A figure is set where it is called, after the text that introduces it and inside its own section: a
// float would stand above the section's heading at the top of a page, or below the next section's at
// the foot. It is drawn from `diagrams/<name>.typ` in this compile (figures.typ declares its look), and
// its description is the figure's alternative text.
// It stands a paragraph step clear of the text above and below, in a block as wide as the column:
// a block of automatic width holding a figure shrinks to the figure and sets it flush left.
// The figure is labelled `diagram-<name>`, for the check that every diagram is drawn once.
#let reader-figure(name, caption, description) = block(width: 100%, above: par-space, below: par-space, [#figure(
  placement: none, { import "/diagrams/" + name + ".typ": body; block(body) },
  caption: caption, kind: image, supplement: [图], alt: description.text,
)#label("diagram-" + name)])
