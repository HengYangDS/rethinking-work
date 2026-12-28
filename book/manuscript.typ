// The book in reading order, each part declared once with its name and its chapter files. A part's number is its place
// among the numbered parts; the back group has none. A chapter takes its head from the part it is in, and the contents
// group the chapters by part. A chapter file's label is its name, so a part's span on its page, from its first chapter
// to its last one before the practice, is read from its files.
#import "/publication/layout/style.typ": book-part, part-page, zh-number, chapref, chaprun, chapspan, partref
#let parts = (
  (name: "根", files: ("parts/work", "parts/change", "parts/invariants"),
    asks: [工作是什么？大模型和智能体改变了什么，又有什么没有改变？],
    hint: [从这里开始，不预设前面的阅读。读完这一部，能说出一个结果要做到的四个条件，分得出哪几类事必须有人事先弄明白。],
    map: (
      ([工作是什么], chapref(<work>)),
      ([什么变了], chapref(<change>)),
      ([什么没变], chapref(<invariants>)),
    )),
  (name: "一个人", files: ("parts/question", "parts/knowing", "parts/model", "parts/bounds", "parts/choice",
    "parts/practice-thinking"),
    asks: [一个人怎样把一件事弄明白，而不只是把它做出来？],
    hint: [#partref("一个人")接#partref("根")，先要知道那一部的四个条件。#chapspan(<question>, <choice>)依次回答五个问题中的一个；读完并做过#chapref(<practice-thinking>)，能用这五个问题检验自己是否把一件事弄明白了。],
    map: (
      ([先问对问题], chapref(<question>)),
      ([知道自己知道什么], chapref(<knowing>)),
      ([建一个够用的模型], chapref(<model>)),
      ([有边界的结论], chapref(<bounds>)),
      ([取舍], chapref(<choice>)),
      ([思考的练习], chapref(<practice-thinking>)),
    )),
  (name: "智能体", files: ("parts/agent", "parts/first", "parts/context", "parts/tools", "parts/boundaries",
    "parts/memory", "parts/practice-agent"),
    asks: [承接工作的智能体，能力与缺陷各从何而来？怎样安排，才能让它可靠地接手？],
    hint: [#partref("智能体")接#partref("一个人")；只读过#partref("根")，也可以读这一部。读完#chapref(<agent>)，就能照#chapref(<first>)完成第一次会话；读完这一部，能为智能体安排上下文、工具、边界和记忆，并对照会话记录核对它的报告。],
    // 智能体一章列出的六个性质各有作答的一章；把它们排在部首页上，读者不必先读那一章再去找。
    map: (
      ([一　没有送进去的，它不知道], chaprun(<context>, <memory>)),
      ([二　指令和材料同在上下文], chaprun(<context>, <boundaries>)),
      ([三　学来的与刚读到的，是两回事], chapref(<tools>)),
      ([四　同一句话问两次，回答未必一样], chapref(<verify>)),
      ([五　它的报告是续写，不是记录], chapref(<verify>)),
      ([六　要求含糊时，先做后问], chaprun(<context>, <walkthrough>)),
    )),
  (name: "交出去以后", files: ("parts/delegate", "parts/verify", "parts/walkthrough", "parts/run",
    "parts/diagnose", "parts/orchestrate", "parts/evaluate", "parts/practice-doing"),
    asks: [把事交出去、把结果收回来，怎样凭这一交一收仍能弄明白？],
    hint: [#partref("交出去以后")接#partref("智能体")，先要能照#chapref(<first>)完成一次会话。读完并做过#chapref(<practice-doing>)，能把一句话写成一份委托，找准结论的要害去核验，把长任务做完，出了错能排查，并用评测判断是否真的变好了。],
    map: (
      ([把事交出去], chapref(<delegate>)),
      ([把结果收回来], chapref(<verify>)),
      ([从头到尾做一遍], chapref(<walkthrough>)),
      ([把长任务做完], chapref(<run>)),
      ([出了错], chapref(<diagnose>)),
      ([多个智能体], chapref(<orchestrate>)),
      ([评测：变好了没有], chapref(<evaluate>)),
      ([交与收的练习], chapref(<practice-doing>)),
    )),
  (name: "一群人", files: ("parts/team", "parts/roles", "parts/writing", "parts/review", "parts/standing",
    "parts/shared", "parts/improve", "parts/talent", "parts/leading", "parts/practice-collaborating"),
    asks: [一群人怎样一起弄明白，而不只是各自把事情做完？],
    hint: [这一部接#partref("智能体", "交出去以后")，先要掌握那两部所讲的一个人与智能体配合的做法。读完这一部，能按问题域分工，写出人和智能体都能照做的文字，评审并分析分歧，把查明的事沉淀为记录和检查。带团队的读者可以先读#chapspan(<team>, <standing>)，再把#chapref(<practice-collaborating>)与练习包中 `assessment/leading-cases.zh.md` 的三道题一并做完。],
    map: (
      ([为什么还要团队], chapref(<team>)),
      ([谁来做，谁负责], chapref(<roles>)),
      ([写给人，也写给智能体], chapref(<writing>)),
      ([评审与分歧], chapref(<review>)),
      ([沉淀], chapref(<standing>)),
      ([共用的环境], chapref(<shared>)),
      ([怎样知道变好了], chapref(<improve>)),
      ([目标与认可], chapref(<talent>)),
      ([带领], chapref(<leading>)),
      ([协作的练习], chapref(<practice-collaborating>)),
    )),
  (name: "人本身", files: ("parts/growth",),
    asks: [一个人的能力从何而来，又怎样在做事方式改变以后继续积累？],
    hint: [#partref("人本身")接#partref("一群人")，无须先读前面各部；读完，能为自己的每项工作留出一个亲自完成的步骤，并用预测、亲手核对、讲理由、换条件这几种练法积累能力。],
    map: (
      ([一个人的成长], chapref(<growth>)),
    )),
  (name: "结语、后记、附录与索引", numbered: false, files: ("parts/closing", "back-matter")),
)
#include "front-matter.typ"
#{
  let numbered = 0
  for part in parts {
    let number = none
    if part.at("numbered", default: true) { numbered += 1; number = zh-number(numbered) }
    book-part.update((number: number, name: part.name))
    let chapters = part.files.map(file => file.split("/").last()).filter(name => not name.starts-with("practice-"))
    if number != none { part-page(part.at("asks"), hint: part.at("hint", default: none), map: part.at("map", default: none), span: chapspan(label(chapters.first()), label(chapters.last()))) }
    for file in part.files { include file + ".typ" }
  }
}
