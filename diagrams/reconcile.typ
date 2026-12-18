// A snapshot rebuilt by the two-step rule and compared security by security. What cannot be compared is reported
// apart: S05 (not yet published) and S99 (outside the universe) leave at the first step; S04 passes both steps and
// is set aside after the second because its value is empty.
#import "/publication/layout/figures.typ": figure-diagram, figure-node as n, figure-edge as e, figure-label as l
#let w = 60mm
#let body = figure-diagram(spacing: (14mm, 4mm),
  n((0, 0), <a>, [原始观测 11 行], width: w),
  n((0, 1), <b>, [范围内，公布、入库都不晚于时点], width: w),
  n((0, 2), <c>, [每只取最新版本], width: w),
  n((0, 3), <d>, [4 只有值], width: w),
  n((0, 4), <e>, [与快照逐只核对], width: w),
  n((1, 1.5), <q>, [另行报告 3 只], width: 30mm, quiet: true),
  e(<a>, <b>), e(<b>, <c>), e(<c>, <d>), e(<d>, <e>),
  e(<b>, (1, 1), <q>, l[范围外、当时还没有], label-side: right), e(<c>, (1, 2), <q>, l[值为空], label-side: left),
)
