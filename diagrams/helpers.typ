// Helpers start in their own contexts from a brief; what comes back is a retelling, checked at the source.
#import "/publication/layout/figures.typ": figure-diagram, figure-node as n, figure-edge as e, figure-label as l
#let w = 28mm
#let body = figure-diagram(spacing: (8mm, 8mm),
  n((1, 0), <m>, [主会话], detail: [使用它的人决定派不派、收不收], width: 40mm),
  n((0, 1), <a>, [帮手], detail: [新的上下文], width: w), n((1, 1), <b>, [帮手], detail: [新的上下文], width: w),
  n((2, 1), <c>, [帮手], detail: [新的上下文], width: w),
  n((1, 2), <r>, [报告], detail: [转述，只是线索], width: 40mm),
  n((1, 3), <v>, [回到原件核验], width: 40mm, emphasis: true),
  e(<m>, <a>), e(<m>, <b>, l[委托（加上说明文件）], label-side: left), e(<m>, <c>),
  e(<a>, <r>), e(<b>, <r>), e(<c>, <r>), e(<r>, <v>),
  e(<v>, (3, 3), (3, 0), <m>, l[要紧之处查实后，再决定], label-side: right),
)
