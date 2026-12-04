// A long task in batches: each batch ends at a checkpoint against the goal written at the start; it ends as it is.
#import "/publication/layout/figures.typ": figure-diagram, figure-node as n, figure-edge as e, figure-label as l
// Each column is as wide as its longest muted line, broken by hand (a box is measured before its text wraps).
#let body = figure-diagram(spacing: (9mm, 5mm),
  n((0, 0), <g>, [写下怎样算完], width: 26mm),
  n((1, 0), <b>, [做一批], detail: [输入、执行、核验、#linebreak()保存、清理], width: 30mm),
  n((2, 0), <c>, [检查点], detail: [对照开头的目标，#linebreak()记入任务记录], width: 28mm, emphasis: true),
  n((3, 0), <end>, [如实交代], detail: [验收通过，#linebreak()完成一部分，或受阻停下], width: 34mm),
  n((2, 1), <h>, [交接说明], detail: [换会话、智能体或人], width: 28mm, quiet: true),
  e(<g>, <b>), e(<b>, <c>),
  e(<c>, (2, -0.75), (1, -0.75), <b>, l[下一批], label-side: right),
  e(<c>, <end>), e(<c>, <h>), e(<h>, (1, 1), <b>, l[接手的一方核对后接着做], label-side: left),
)
