// Helpers start in their own contexts from a brief; what comes back is a retelling, checked at the source.
#import "/publication/layout/figures.typ": figure-diagram, figure-node as n, figure-edge as e, figure-label as l
#let w = 28mm
// The three helper boxes share w on purpose: they are one kind of box in one row.
#let m = 40mm
#let body = figure-diagram(spacing: (8mm, 14mm),
  n((1, 0), <m>, [主会话], detail: [使用它的人决定#linebreak()是否派出、是否接受], width: m),
  n((0, 1), <a>, [帮手], detail: [新的上下文], width: w), n((1, 1), <b>, [帮手], detail: [新的上下文], width: w),
  n((2, 1), <c>, [帮手], detail: [新的上下文], width: w),
  n((1, 2), <r>, [报告], detail: [转述，只是线索], width: m),
  n((1, 3), <v>, [回到原件核验], width: m, emphasis: true),
  e(<m>, (1, 0.5), marks: none, snap-to: (auto, none), l[委托（还可能有说明文件）], label-side: left),
  e((0, 0.5), (2, 0.5), marks: none),
  e((0, 0.5), <a>, snap-to: (none, auto)), e((1, 0.5), <b>, snap-to: (none, auto)),
  e((2, 0.5), <c>, snap-to: (none, auto)),
  e(<a>, <r>), e(<b>, <r>), e(<c>, <r>), e(<r>, <v>),
  e(<v>, (3, 3), (3, 0), <m>, l[要紧之处查实后，再决定], label-side: right),
)
