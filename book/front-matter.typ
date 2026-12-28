#import "/publication/layout/style.typ": *
#import "/publication/layout/front.typ": cover, preface-row, contents
#import "/book/metadata.typ": *

#cover(
  title-en: book-title-en, title: book-title, subtitle: book-subtitle,
  tagline: [怎样思考，#linebreak()怎样做事，#linebreak()怎样协作。],
  author: book-author, edition: book-edition,
)

#pagebreak()
#heading(level: 1, outlined: true)[序]<premise>
#preface-row
量化投资机构的数据团队，日常工作是把散落在各个外部来源的原始数据，加工成研究和交易可以放心使用的数据。本书的例子大多以这类业务为背景。

有一份评估报告，要回答能否用新的数据源替换现用的一批表。报告由脚本汇总二十六项比对的结果自动生成。开头的总览称，替换风险较高的有三项；后文的决策矩阵列出的高风险项却有十二项。替换与否，要看高风险项有几项，而这个数，同一份报告给出了两个答案。

报告若由人撰写，这样的矛盾不易出现：执笔的人通常要先逐项读过明细，才写得出结论；写到总览时，哪几项风险较高，心中早已有数。由脚本生成则不同：整个过程不要求任何人读懂内容，报告照样章节齐全、结论分明，表面看不出问题。

大模型和建立在它之上的智能体进入日常工作以后，查询、数据处理和报告，可以不经人读懂就做出来。做出来可以很快，弄明白依旧费时，而且做出来不再迫使人去弄明白。

本书只讲一件事：做出来不再昂贵，也不再需要人亲身经历每一步，弄明白因此不能再指望在动手时顺带完成，必须当作一件专门的工作来做。许多在动手昂贵时形成的做法，也要按今天的成本重新安排。怎样思考、怎样做事、怎样协作，都据此重新梳理。

全书沿一条主线展开。#partref("根")共#part-chapters("根")章，讲工作是什么，大模型和智能体改变了什么，又有什么没有改变。智能体能够完成任务，后果却落不到它身上；按本书的约定，一件事由谁决定，就由谁负责。弄明白只能由人自己完成。所以工作可以交给智能体，责任和弄明白却交不出去。其中#chapref(<invariants>, link: false)从工作的定义出发，结合四件事实，推出四个不随工具改变的条件，再由这些条件引出后面各章作判断时所用的三条判据。

此后各部讲的，都是怎样弄明白。#partref("一个人")讲一个人怎样弄明白。工作交出去以后怎样仍能弄明白，分两部来讲：#partref("智能体")讲承接工作的智能体；#partref("交出去以后")讲怎样把事交出去、把结果收回来，怎样凭这一交一收把一件事从头做到尾，历时较长的事怎样做完，出了错怎样查。#chaprun(<orchestrate>, <evaluate>, link: false)还讲同时派出几个智能体时怎样做，换了模型或委托的写法以后，怎样判断效果有没有变好。#partref("一群人")讲一群人怎样一起弄明白：一个人能弄明白的事有限，又有三处缺口无法自行弥补，即自己的错看不见，自己弄明白的留不下，自己的标准守不住；补上这三处，共同的前提是互相看得见。#partref("人本身")回到人本身，讲一个人的能力从何而来。

#partspan("一个人", "一群人")各附一组练习，每组配有做法清单，把其中的做法归结为几条。#chapref(<first>)带读者在自己的机器上与智能体完成第一次会话；#partref("智能体")的#chapref(<agent>)、#chapspan(<context>, <memory>)，#partref("交出去以后")的#chapspan(<run>, <evaluate>, link: false)，以及#partref("一群人")的#chapref(<shared>, link: false)，末尾都设有一节“上手”#idx("上手")。练习和“上手”要用到的现成文件，收录在随书的练习包中，见#chapref(<companion>)。

常用命令、核对清单和书中的用语见#chapref(<quickref>)，各份做法清单可从书末的索引查到。书中用到的工具及其职能，#chapref(<toolmap>)按#chapref(<agent>)划分的层次列出，不属于这几层的排在后面。目录之后另列四条阅读路径，按起步、成员、带领团队和评审人分别给出先读哪几部。

#pagebreak()
#heading(level: 1, outlined: false)[目录]<contents>
#contents()

#v(1fr)
#small[按自己所处的位置，选一条路径，各条只列要先读的部分：
- 起步——从#partref("根")读起，接#chapref(<agent>)，照#chapref(<first>)完成第一次会话；最初五周怎么排，见#chapref(<companion>)开头的三条路径表；遇到同类的事，对照相应的做法清单。
- 成员——#partref("根")；#partref("智能体")的#chaprun(<agent>, <first>)，照#chapref(<first>)完成第一次会话；再回头读#partref("一个人")。
- 带领团队——#partref("根")，读#chapref(<agent>)并照#chapref(<first>)完成第一次会话，再读#partref("交出去以后", "一群人", "人本身")；#chapref(<practice-collaborating>)宜两人一起做，练习包中的 `assessment/leading-cases.zh.md` 另有三道题；周次与验收见#chapref(<companion>)开头的三条路径表。
- 评审人——#partref("根")；#partref("一群人")的#chapspan(<roles>, <review>)。]
