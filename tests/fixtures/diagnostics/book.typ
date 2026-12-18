// A three-chapter fixture for the page reports: `--input seeded=true` adds one violation of each rule the reports
// check; of the split-code rule it seeds the thin split, not the parted command, since no seeded line ends in a
// backslash. The page is small, so that the fixture's few lines
// reach a page break where the test puts it. Body text is the supply's body face alone, so the test builds it with
// system fonts ignored and gets one layout on any host; the seeded raw block is set in Typst's own DejaVu Sans Mono.
#import "layout/style.typ": *

#let seeded = sys.inputs.at("seeded", default: "false") == "true"

#set page(width: 220pt, height: 200pt, margin: 20pt, numbering: "1", header: [fixture])
#set text(size: body-size, font: "Noto Serif CJK SC", top-edge: .8em, bottom-edge: -.2em)
#set par(
  leading: body-line - body-size,
  spacing: 2 * body-line - body-size,
  first-line-indent: 0pt,
  justify: false,
)

#chapter[= 第一章 甲]
第一章的第一行正文。
第一章的第二行正文。
#if seeded [
  #par[甲甲#h(7pt)乙乙]
]

#pagebreak()
#chapter[= 第二章 乙]
第二章的正文。
#if seeded [
  #par[前一行文字。#linebreak()中。]
]

#part-page[部的扉页]
#pagebreak()
#chapter[= 第三章 丙]
第三章的正文。
#if seeded [
  #pagebreak()
  甲甲甲甲甲甲甲甲#linebreak()乙乙乙乙乙乙乙乙#linebreak()丙丙丙丙丙丙丙丙#linebreak()丁丁丁丁丁丁丁丁#linebreak()戊戊戊戊戊戊戊戊#linebreak()己己己己己己己己#linebreak()庚庚庚庚庚庚庚庚
  #raw("one\ntwo\nthree\nfour\nfive\nsix", block: true, lang: "text")

  #pagebreak()
  丑丑丑丑丑丑丑丑#linebreak()寅寅寅寅寅寅寅寅#linebreak()卯卯卯卯卯卯卯卯#linebreak()辰辰辰辰辰辰辰辰#linebreak()巳巳巳巳巳巳巳巳#linebreak()午午午午午午午午#linebreak()未未未未未未未未#linebreak()申申申申申申申申
  #whole-block[甲乙丙丁#linebreak()戊己庚辛#linebreak()壬癸子丑#linebreak()寅卯辰巳]

  #pagebreak()
  短页只有一行。
  #pagebreak()
  #lead-in[接下页的引导]
  #pagebreak()
  #par[#h(-2pt)“引言行。#linebreak()中。]
]

// A page after the last chapter that belongs to none, as the book's colophon does.
#colophon[版权页]
