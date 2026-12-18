// The three ways to work on one thing, read as a comparison: each way says when it applies and what the person
// looks at while it lasts. The chapter states the three in separate sentences across three paragraphs; the figure
// puts them in one view, so that a reader can tell which way the state of the work calls for.
#import "/publication/layout/figures.typ": figure-diagram, figure-node as n, figure-edge as e, figure-label as l
#let w = 43mm
#let body = figure-diagram(spacing: (6mm, 4mm),
  n((0, 0), <a>, [一起想], detail: [问题尚未成形#linebreak()列出几种可能，各自要看什么], width: w),
  n((1, 0), <b>, [一起做], detail: [做法仍需磨合#linebreak()先看难的样品，纠正偏差], width: w),
  n((2, 0), <c>, [整件交出去], detail: [口径稳定，可以核验，出错可以撤回#linebreak()只看异常和交回的结果], width: w + 15mm),
  e(<a>, <b>, marks: "<|-|>"), e(<b>, <c>, marks: "<|-|>"),
)
