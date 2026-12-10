// The book in reading order, each part declared once with its name and its chapter files. A part's number is its place
// among the numbered parts; the back group has none. A chapter takes its head from the part it is in, and the contents
// group the chapters by part.
#import "/publication/layout/style.typ": book-part, part-page, zh-number, chapref, chaprun, chapspan, partref
#let parts = (
  (name: "根", files: ("parts/work", "parts/change", "parts/invariants"),
    asks: [工作是什么？大模型和智能体改变了什么，又有什么没有改变？],
    span: chapspan(<work>, <invariants>),
    hint: [从这里开始。这一部不预设前面的阅读。]),
  (name: "一个人", files: ("parts/question", "parts/knowing", "parts/model", "parts/bounds", "parts/choice",
    "parts/practice-thinking"),
    asks: [一个人怎样把一件事弄明白，而不只是把它做出来？],
    span: chapspan(<question>, <choice>),
    hint: [#partref("一个人")接#partref("根")；#chapspan(<question>, <choice>)各答五问中的一问。]),
  (name: "智能体", files: ("parts/agent", "parts/first", "parts/context", "parts/tools", "parts/boundaries",
    "parts/memory", "parts/practice-agent"),
    asks: [承接工作的智能体，能力与缺陷各从何而来？怎样安排，才能让它可靠地接手？],
    span: chapspan(<agent>, <memory>),
    hint: [#partref("智能体")可以紧接#partref("根")读：读完#chapref(<agent>)，就能照#chapref(<first>)完成第一次会话。],
    // 智能体一章列出的六个性质各有作答的一章；把它们排在部首页上，读者不必先读那一章再去找。
    map: (
      ([一　没有送进去的，它不知道], chaprun(<context>, <memory>)),
      ([二　指令和材料同在上下文], chaprun(<context>, <boundaries>)),
      ([三　学来的与刚读到的，是两回事], chapref(<tools>)),
      ([四　同一句话问两次，回答未必一样], chapref(<verify>)),
      ([五　它的报告是续写，不是记录], chapref(<verify>)),
      ([六　要求含糊时，先做后问], chaprun(<context>, <boundaries>)),
    )),
  (name: "交出去以后", files: ("parts/delegate", "parts/verify", "parts/walkthrough", "parts/run",
    "parts/diagnose", "parts/orchestrate", "parts/evaluate", "parts/practice-doing"),
    asks: [把事交出去、把结果收回来，怎样凭这一交一收仍能弄明白？],
    span: chapspan(<delegate>, <evaluate>),
    hint: [这一部接#partref("智能体")：交出去的是那一部所讲的那类工作。]),
  (name: "一群人", files: ("parts/team", "parts/roles", "parts/writing", "parts/review", "parts/standing",
    "parts/shared", "parts/improve", "parts/talent", "parts/leading", "parts/practice-collaborating"),
    asks: [一群人怎样一起弄明白，而不只是各自把事情做完？],
    span: chapspan(<team>, <leading>),
    hint: [这一部接#partref("智能体", "交出去以后")：一个人与智能体配合的做法，是这一部的起点。带团队的读者可以先读#chapspan(<team>, <standing>)，再把#chapref(<practice-collaborating>)与练习包中 `assessment/leading-cases.zh.md` 的三道题一并做完。]),
  (name: "人本身", files: ("parts/growth",),
    asks: [一个人的能力从何而来，又怎样在做事方式改变以后继续积累？],
    span: chapspan(<growth>, <growth>),
    hint: [这一部只有一章，可以单独读；它落在读者自己身上。]),
  (name: "结语、后记、附录与索引", numbered: false, files: ("parts/closing", "back-matter")),
)
#include "front-matter.typ"
#{
  let numbered = 0
  for part in parts {
    let number = none
    if part.at("numbered", default: true) { numbered += 1; number = zh-number(numbered) }
    book-part.update((number: number, name: part.name))
    if number != none { part-page(part.at("asks"), hint: part.at("hint", default: none), map: part.at("map", default: none), span: part.at("span", default: none)) }
    for file in part.files { include file + ".typ" }
  }
}
