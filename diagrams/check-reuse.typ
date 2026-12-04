// A check covers the errors someone understood once; a new error is caught by sampling, understood, and made a check.
#import "/publication/layout/figures.typ": figure-diagram, figure-node as n, figure-edge as e, figure-label as l
// Each muted line is broken by hand: a box is measured before its text wraps, so a wrapped line would overflow it.
#let w = 32mm
#let body = figure-diagram(spacing: (14mm, 8mm),
  n((0, 0), <r>, [每一份结果], width: w),
  n((1, 0), <c>, [检查], detail: [已覆盖的错误，#linebreak()多少份都查得过来], width: w, emphasis: true),
  n((0, 1), <x>, [新的错误], detail: [检查往往察觉不到], width: w, quiet: true),
  n((1, 1), <p>, [人认清它], detail: [靠检查之外的抽查], width: w),
  e(<r>, <c>), e(<r>, <x>, l[没有检查覆盖], label-side: right),
  e(<x>, <p>), e(<p>, <c>, l[做成检查，让它失败一次], label-side: right),
)
