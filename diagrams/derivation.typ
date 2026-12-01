// From the definition of work to four conditions and three criteria: each part of the definition, the fact added to
// it (on the arrow), the condition it yields with what it asks for, and the criterion that corresponds to it.
#import "/publication/layout/figures.typ": figure-diagram, figure-node as n, figure-edge as e, figure-label as l
// The width of the condition column, set to its longest muted line (13 characters at the detail size and the
// box's inset); a longer line wraps and makes the figure taller.
#let w = 38mm
#let part(row, name, title) = n((0, row), name, title, width: 30mm)
#let condition(row, name, title, ..asks) = n((1, row), name, title, detail: asks.pos().join(linebreak()), width: w)
#let criterion(row, name, title) = n((1.5, row), name, title, width: 22mm, quiet: true)
#let body = figure-diagram(spacing: (50mm, 3.5mm),
  part(0, <p1>, [“结果”]), condition(0, <c1>, [求实], [对照原始记录核实；], [核实之前，只算线索]),
  part(1, <p2>, [“别人”]), condition(1, <c2>, [显性], [要求、意思、依据、限度等，], [写在别人找得到的地方]),
  part(2, <p3>, [“不确定”]), condition(2, <c3>, [分寸], [话只说到证据支持的程度；], [不显露的错先查，错了改正]),
  part(3, <p4>, [“可以依靠”]), condition(3, <c4>, [着落], [有人弄明白，], [并且有人承担责任]),
  criterion(1, <k2>, [转述有损]), criterion(2, <k3>, [可逆]), criterion(3, <k4>, [核得过来]),
  e(<p1>, <c1>, l[事实不由人定]), e(<p2>, <c2>, l[意思每传一次都可能走样]),
  e(<p3>, <c3>, l[做的过程会出错，错了未必看得出]), e(<p4>, <c4>, l[一个人能弄明白的事有限]),
  e(<c2>, <k2>), e(<c3>, <k3>), e(<c4>, <k4>),
)
