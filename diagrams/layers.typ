// The four layers an experience can rest in, read left to right as depending less on someone remembering, each with
// the level of a remedy that rests on it: management on the first two, process on writing down, system on building
// in. One row, so that the chapter keeps its pages.
#import "/publication/layout/figures.typ": figure-diagram, figure-node as n, figure-edge as e, figure-label as l
#let w = 26mm
#let body = figure-diagram(spacing: (8mm, 0mm),
  n((0, 0), <a>, [记在头脑里], detail: [管理一级], width: w),
  n((1, 0), <b>, [说过], detail: [管理一级], width: w),
  n((2, 0), <c>, [写下来], detail: [流程一级], width: w),
  n((3, 0), <d>, [固化进系统], detail: [系统一级], width: w),
  e(<a>, <b>), e(<b>, <c>), e(<c>, <d>),
)
