// The ruler's three parts, and how a new way is compared with the old one.
#import "/publication/layout/figures.typ": figure-diagram, figure-node as n, figure-edge as e, figure-label as l
// The middle column is as wide as its longest muted line; lines are broken by hand (a box is measured before its
// text wraps).
#let w = 34mm
#let m = 40mm
#let body = figure-diagram(spacing: (7mm, 7mm),
  n((0, 0), <t>, [真实任务], detail: [10 到 20 道起步，#linebreak()难易兼顾], width: w),
  n((1, 0), <s>, [事先写下的对错标准], detail: [看到结果之前写下，#linebreak()此后不改], width: m),
  n((2, 0), <o>, [旧做法的成绩], detail: [同一组题，#linebreak()做几遍作基线], width: w),
  n((1, 1), <n>, [新做法], detail: [只改一项，做同样的遍数], width: m, emphasis: true),
  n((1, 2), <d>, [比较], detail: [新旧之差大过#linebreak()各自重做时的波动，#linebreak()才算证据], width: m),
  n((2, 1), <h>, [留出的几道题], detail: [调整时不用，#linebreak()最后测一次], width: w, quiet: true),
  e(<t>, (0, 1), <n>), e(<s>, (1, 0.5), (0.45, 0.5), (0.45, 1.5), (1, 1.5), <d>), e(<o>, (2, 0.5), (1.55, 0.5), (1.55, 1.5), (1, 1.5), <d>), e(<n>, <d>), e(<h>, (2, 2), <d>, l[最后测一次], label-side: left),
)
