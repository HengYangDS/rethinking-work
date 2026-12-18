// The ruler's three parts, and how a new way is compared with the old one: the parts stand on top in the text's
// order, the new way comes down on the left, the old results on the right, and both meet the standard in 比较.
#import "/publication/layout/figures.typ": figure-diagram, figure-node as n, figure-edge as e, figure-label as l
// The outer columns share the width of 新做法's muted line, the middle one fits 比较's longest; lines are broken
// by hand (a box is measured before its text wraps).
#let w = 40mm
#let m = 44mm
#let body = figure-diagram(spacing: (7mm, 7mm),
  n((0, 0), <t>, [真实任务], detail: [10 到 20 道起步，#linebreak()难易兼顾], width: w),
  n((1, 0), <s>, [事先写下的对错标准], detail: [看到结果之前写下，#linebreak()此后不改], width: m),
  n((2, 0), <o>, [旧做法的成绩], detail: [同一组题，#linebreak()做几遍作基线], width: w),
  n((0, 1), <n>, [新做法], detail: [只改一项，做同样的遍数], width: w, emphasis: true),
  n((1, 2), <d>, [比较], detail: [新旧之差大过#linebreak()各自重做时的波动，才算证据], width: m),
  n((1, 3), <h>, [留出的几道题], detail: [调整时不用], width: m, quiet: true),
  e(<t>, <n>), e(<n>, (0, 2), <d>), e(<s>, <d>), e(<o>, (2, 2), <d>), e(<h>, <d>, l[最后测一次], label-side: right),
)
