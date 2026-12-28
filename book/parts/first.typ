#import "/publication/layout/style.typ": *
#import "/book/metadata.typ": *
#chapter("第一次会话", [在自己的机器上完成#link(<agent>)[上一章]的几步：交出一件小事，观察智能体怎样做，再对照记录收回结果。])<first>
#link(<agent>)[上一章]那个导出函数漏掉了收益为零的行。请在自己的机器上让智能体修好它。先在一个单独的目录里启动会话，把委托交出去；宿主停下来询问时，看清智能体要执行的操作，再决定是否放行；最后对照测试和会话记录，核对智能体交回的结果。后面几章讲委托、权限和会话记录，都从这一次开始。

开始之前，需要一个已经安装并登录的宿主，以及 Git、Python、jq 和随书的练习包。安装、账号和模型的选择见#chapref(<companion>)。本章的命令以 Claude Code#idx("Claude Code") 为例。用 Codex#idx("Codex") 的读者，交出任务、查看差异、运行测试的步骤相同，不同的只是启动方式、询问的时机和会话记录，见“换一个宿主：Codex”一节与#chapref(<boundaries>)。

== 准备一个可以随意修改的目录
先把#link(<agent>)[上一章]那个导出函数及其测试复制到一个新目录，提交一次。第一条命令里等号后面的路径，换成练习包“#book-pack”的位置：

#pack-code(```sh
PACK=@PACK_PATH@
PACK=$(cd "$PACK" && pwd -P) &&
  rm -rf ~/first-session && mkdir ~/first-session && cd ~/first-session &&
  cp "$PACK/exercises/cases/export-regression/export_bug.py" export.py &&
  cp "$PACK/exercises/cases/export-regression/test_export.py" . &&
  git init -q -b main && git add -A &&
  git commit -q -m "base: export drops zero returns" &&
  git tag base
```)

复制到新目录、不直接在练习包里修改，是因为练习包自带的检查要求原件 `export_bug.py` 仍然漏掉零收益的行。先提交一次，是为了稍后看清智能体改了什么；改错了也能恢复。

提交时若提示无法确定身份，把下面命令引号里的名字和邮箱换成你自己的，运行后重新提交：

```sh
git config --global user.name "你的名字" && git config --global user.email "你的邮箱"
```

这两条命令写入的是当前用户的全局设置，对没有单独设定的其他仓库同样生效。

提交成功后，自己先运行一遍测试，看看现在的结果：

```sh
EXPORT_MODULE=export python3 -B -m unittest -v test_export.py
```

测试默认导入 `export_bug` 模块，也就是练习包里的原件 `export_bug.py`。复制时函数文件已经改名为 `export.py`，命令前的 `EXPORT_MODULE=export` 让测试改为导入它。关键输出如下，耗时随机器而不同：

```
test_empty_input (…) ... ok
test_keeps_zero_and_negative_return (…) ... FAIL
Ran 2 tests in 0.000s
FAILED (failures=1)
```

完整输出里，`AssertionError` 那一行并列着实际结果和期望结果：实际结果里少了收益为零的那一行。两项测试中有一项失败。这是交出任务之前亲眼看到的事实。

== 交出一件事
在这个目录里启动宿主：

```sh
claude --permission-mode default
```

启动时所在的目录就是它的工作目录。它能读写哪些位置，另由权限设置决定，见#chapref(<boundaries>)。第一次在这台机器上运行 Claude Code，会先出现两个画面。一个是与终端相配的显示主题（深色、浅色等），以后可用 `/theme` 更改；另一个是安全提示，按回车继续。

此后第一次在一个目录里启动，它会问是否信任这个目录，提示以“Quick safety check: Is this a project you created or one you trust?”开头。本目录是刚建的，选 `Yes, I trust this folder`。别人给的目录要先看过文件再决定：里面的设置可以预先放行操作，也可以带有#chapref(<tools>)讲的钩子。这一选择记在 `~/.claude.json` 里，以后不再询问。

选项 `--permission-mode` 决定它何时停下来问你。这几种选择叫档位#idx("档位")，区别见#chapref(<boundaries>)。初次选 `default`，`--help` 里写的 `manual` 是它的别名。在这一档下，读文件和 `ls`、`cat`、`git status` 这类只读命令直接执行。修改文件或运行其他命令之前，除非设置文件已经放行，它都先停下来询问。

不写这个选项，档位未必是 `default`。按官方文档，在终端里交互启动、设置文件又没有设档位时，它按 `auto` 档启动，由分类模型代替你判断放行，不再逐项询问；`auto` 不可用，再改回逐项询问。所以本书每次交互启动都写明档位。

在会话里输入#link(<agent>)[上一章]那份委托，只多写了文件名：

#note("委托", [export.py 里的导出函数漏掉了零收益的行，请找出原因并修好。约定是：零、正数、负数都保留，只排除空值。测试命令：`EXPORT_MODULE=export python3 -B -m unittest -v test_export.py`。])

== 看清了再放行
停下来询问你的是宿主，不是模型。是否放行由你决定，#chapref(<boundaries>)要讲的边界，在这里第一次用到。放行之前先读它要执行的操作：哪条命令，修改哪个文件的哪一行。

宿主停下来询问时，表示同意的选项不止一种：`Yes` 只同意这一次；其余以 `Yes, and` 开头的几项，在同意之外还各附带一项改变。询问命令时，附带改变的一项多写作 `Yes, and don't ask again for:`，后面是命令里的一段文字。有的整条照录，本章的测试命令就是这样；有的只取开头，末尾加 `*`，此后这个目录里以那段文字开头的命令都不再询问（禁止规则与须询问的规则仍然优先）。这一项也有别的写法：在#chapref(<boundaries>)的练习中，询问一条把输出追加进文件的命令时，它显示为 `Yes, and always allow access to <目录> from this project`。询问修改文件时，这一项是 `Yes, and switch to accept edits`，本次会话在这个目录里余下的修改和常见的文件命令都不再询问。有的提示里还有一项 `Yes, and switch to auto mode`，把档位换成 `auto`。

这几项附带的改变，此后会在这个目录或本次会话中一直生效，所以本章一律只选 `Yes`。看不懂的不要同意。选以 `No` 开头的那一项，可以在对话里问它为什么要这样做，或者告诉它换一种做法。

== 对照记录收回结果
它完成后交回一段报告。先不读，输入 `/exit` 退出；报告保存在会话记录里，稍后再读。先看事实，再看它的陈述。下面三件事都能由你自己查验：它改了什么，测试是否通过，它在会话里做了什么。

先看它改了什么：

```sh
git status --short --untracked-files=all
git diff base
git log --oneline base..HEAD
```

第一条列出尚未提交的改动，`--untracked-files=all` 让它把尚未纳入版本控制的文件逐个列出，不按目录合并。第二条按文件列出相对起始提交 `base` 的全部变化，已经暂存和已经提交的也在其中。第三条列出起始之后的提交，正常应当没有输出；智能体若自己提交过，就会列在这里。后面提交时用的 `git add -A` 会把第一条列出的文件全部纳入，所以两份列表里的每个文件都要读过，新增的文件读全文。第三条若有输出，或者出现了未预期的改动，先不要提交，查明原因。不接受时，用 `git reset --hard base` 回到起始状态，新增的文件另行删除。

这份委托的三次运行记在#chapref(<case-records>)中，每次的差异都只有一行。筛选条件原来按真假值判断收益，改成了 `is not None`，只排除空值。你这一次若多出别的改动或文件，每一处都要查明为什么出现。差异只有一行，也要读懂。同一个条件若被改成 `not in (None, "")`，空字符串也会被排除。委托没有写空字符串算不算空值，现有的两项测试也不涉及它，这一改动对不对就无从判断。遇到这样的差异，先把空字符串算不算空值写进约定，再按补充后的约定核对改动。

自己把刚才那条测试再运行一遍，看行为是否正确：这一次两项都应当通过，末尾显示 `Ran 2 tests` 和 `OK`。

它在整个过程里做了什么，要到会话文件里看。Claude Code 的会话文件放在 `~/.claude/projects/` 下，按启动目录分开存放。下面几段命令用 `jq` 从中提取字段，照原样输入即可。先列出它的每一次工具调用：

```sh
f=$(/bin/ls -t ~/.claude/projects/*-first-session/*.jsonl | head -1)
echo "$f"
jq -r '.cwd // empty' "$f" | head -1
jq -r 'select(.type=="assistant") | .message.content[]?
  | select(.type=="tool_use")
  | [.name, (.input.command // .input.file_path // .input.pattern // ""
     | tostring | .[0:64])] | @tsv' "$f"
```

第一行从目录名以 `-first-session` 结尾的目录里取最近修改的会话文件，也就是 `~/first-session` 的会话；副本 `first-session-copy` 之类的目录不会选进来。第三行打印文件里记下的工作目录，应当就是 `~/first-session`。列出的工具调用若与委托对不上，或者工作目录不是这个目录，就是取错了。确认之后，把 `echo` 打印的路径记下来。后面几章还会在这个目录开新会话，要靠它找回这一次。

`jq` 打印的每一行是一次工具调用。先是工具的名称，再是它运行的命令、涉及的文件或搜索的词，后一项只取前 64 个字符。名称和参数的写法随版本与模型而变。`Skill` 这类没有命令、文件路径或搜索词的调用，第二列为空；`mcp__…` 一类把参数放在 `query`、`repo` 里的也一样。那三次运行中的一次列出的是下面三行，文件路径有删节：

```
Bash	ls; cat export.py; cat test_export.py
Edit	/…/export.py
Bash	EXPORT_MODULE=export python3 -B -m unittest -v test_export.py
```

工具带回的结果是另一类记录，下面的命令每行打印一项，只取前 90 个字符，换行改为空格：

```sh
jq -r 'select(.type=="user") | .message.content | arrays | .[]
  | select(.type=="tool_result") | .content
  | if type=="array" then map(.text? // "") | join(" ") else . end
  | .[0:90] | gsub("\n";" ")' "$f"
```

同一次运行中，这条命令打印的也是三行，依次是目录中的文件名和函数的开头、文件已修改的确认、测试输出的开头。每行都有截断，要读完整的结果，须查看会话文件本身。

现在读它的报告。报告也在这个会话文件里。下面这条命令按先后提取它写的每一段文字，最后一段就是交回的报告；此前如果还有几段，是它在过程中写的说明：

```sh
jq -r 'select(.type=="assistant") | .message.content[]?
  | select(.type=="text") | .text' "$f"
```

报告说做过的每件事、给出的每个结果，都要在两份列表里找到依据。做过的事，看有没有对应的工具调用；给出的结果，看工具带回了什么。“两个测试都通过了”对应最后一次测试运行；结果列表看不到输出末尾的 `OK`，这一项以你自己刚才运行的测试为准。找不到依据的，先把做过的事当作没有做，把给出的结果当作未经核实（#chapref(<agent>)有一例）。

确认改动可以接受之后提交，在提交说明里写明理由和排除的做法（即#link(<agent>)[上一章]第六条那份委托提出的空值补零），再给这次提交加一个名为 `fix` 的标签，后面几章还要用到它。几件事用 `&&` 串起来。第一条核对 `HEAD` 仍是起始提交 `base`，不是就停下，不把标签落到智能体自己的提交上；提交失败时（比如这台机器还没设 git 身份，章首提醒过），后面的命令不执行。

```sh
test "$(git rev-parse HEAD)" = "$(git rev-parse base)" &&
git add -A &&
git commit -q -m "fix: keep zero returns" \
  -m "Zero is a value (the price did not move); None means unknown.
Rejected: filling None with 0, which would hide missing data." &&
git tag fix
```

== 换一个宿主：Codex
用 Codex 的读者，把“交出一件事”中的启动命令换成：

```sh
codex
```

第一次在一个目录里启动时，Codex 同样先问是否信任这个目录（Trust this folder?），并提醒目录里的设置可以不经模型请求就自动运行代码。你的选择会保存下来。选了信任，又没有另设 `sandbox_mode` 和 `approval_policy`，它就在 `workspace-write` 沙箱里按 `on-request` 运行。这个目录里的修改径直去做，不先询问；只有要越出沙箱时才问（两项设置见#chapref(<boundaries>)）。所以做完要照下面的办法核对它改了什么、有没有自己提交。

已经用 Claude Code 做完的读者，也可以用 Codex 再做一遍，两相对照。开始之前，`git status --short` 应当没有输出。先恢复有错的那一版：

```sh
git checkout fix~1 -- export.py
```

这条命令把旧版同时写进了暂存区。Codex 做完之后，不论它有没有暂存自己的改动，`git diff fix~1` 都显示工作副本相对旧版的全部改动。再运行 `git rev-parse HEAD`，应当等于 `git rev-parse fix`，也就是它没有自己提交。核对之后，再恢复修复后的那一版：

```sh
git checkout fix -- export.py
```

Codex 若还改动或新增了别的文件，也要还原或删除，直到 `git status --short --untracked-files=all` 再无输出。

Codex 的会话记录按日期存放在 `~/.codex/sessions/<年>/<月>/<日>/` 下，每次会话一个以 `rollout-` 开头的 `.jsonl` 文件，格式与 Claude Code 不同。文件名里带着会话开始的日期和时刻；下面的第一条命令用 `find` 逐项查找，按文件名在所有记录里取最新开始的一个，记录再多也不会超出命令行的长度上限，在 macOS 和 Linux 上写法相同。先确认这次会话的工作目录，再列出工具调用、它写的文字和工具带回的结果。还没有任何记录时，`f` 为空，后几条会报错，说明还没有跑过：

```sh
f=$(find ~/.codex/sessions -name 'rollout-*.jsonl' -type f | sort | tail -1)
echo "$f"
jq -r 'select(.type=="session_meta") | .payload.cwd' "$f"
jq -r 'select(.type=="response_item") | .payload
  | select(.type | test("call$"))
  | [.name, ((.input // .arguments // "") | tostring
     | .[0:64] | gsub("\n";" "))] | @tsv' "$f"
jq -r 'select(.type=="response_item") | .payload
  | select(.type=="message" and .role=="assistant") | .content[]
  | select(.type=="output_text") | .text' "$f"
jq -r 'select(.type=="response_item") | .payload
  | select(.type | test("call_output$"))
  | (.output | if type=="array" then map(.text? // "") | join(" ") else tostring end)
  | .[0:90] | gsub("\n";" ")' "$f"
```

第三条应当打印 `first-session` 的完整路径。若不是，就按运行日期在 `~/.codex/sessions/` 下找到文件，把 `f` 换成它，再看列出的工具调用与委托是否对得上。第四条每行打印一次工具调用，名称和参数的写法随 Codex 版本而变。第五条按先后提取它写的文字，最后一段是报告。第六条每行打印一项结果，只取前 90 个字符。对照报告的办法与上面相同。

== 接续会话与非交互运行
会话保存在磁盘上，之后可以接续：

```sh
claude --continue --permission-mode default
claude --resume --permission-mode default
codex resume --last
```

前两条属于 Claude Code。`--continue` 接续这个目录里最近的一次，`--resume` 从列表中选择。接续时同样要写明档位；不写，仍按上文的规则确定，可能是 `auto`。第三条属于 Codex，只在当前目录的会话中找最近一次，加 `--all` 则不限目录。

接续时目录里有 `.py` 文件，Claude Code 可能问是否安装语言服务器插件（LSP，`pyright-lsp`），默认选中的是安装。本书的练习不需要，选第二项（`No, not now` 或 `Not now`，写法随版本而定）。它可能再问。

两个宿主都能非交互运行，把结果交给下一条命令。这是接入脚本和流水线的入口。下面两条命令各对应一个宿主；每次运行都消耗额度，模型还可能被调用多次：

```sh
claude -p "列出这个目录里每个文件的用途，一行一个" --output-format json
codex exec "列出这个目录里每个文件的用途，一行一个" --json -o /tmp/codex-last.txt
```

第一条返回的 JSON 里，`total_cost_usd` 是宿主按标价估算的本次花费。用 `-p` 启动而设置文件没设档位时，按官方文档以 `default` 档启动；`-p` 不问是否信任目录，所以只在可信的目录里使用。Codex 的 `exec` 对应 `-p`。它的 `--json` 逐行打印事件，`turn.completed` 一行记 token 数，不记花费；`-o` 把最后一条回复另存到 `/tmp`，练习目录不新增文件。常用选项见#tabref(<table-options>)，其余见#chapref(<quickref>)。

#matrix(title: "Claude Code 的常用选项", tag: <table-options>, columns: (1.2fr, 2fr), [*选项（Claude Code）*], [*作用*], [`-c`, `--continue` / `-r`, `--resume`], [接续会话：最近一次，或从列表中选择], [`-p`, `--print`], [以非交互方式运行，回答完毕即退出], [`--output-format text|json|stream-json`], [`text` 供人阅读；`json` 在运行结束时输出一份结果，供程序读取；`stream-json` 在运行过程中逐行输出过程记录，须同时加 `--verbose`])

== 回看第一次会话
对照#link(<agent>)[上一章]的那几步，看 `jq` 列出的工具调用里是否都有读取文件、修改一行、运行测试。本章对应六个性质中的第一条和第五条：零收益算不算一个值、测试怎样运行，都由你决定，写进委托才能确保它读到；报告是续写，不是记录，所以先看差异和测试，再读陈述。怎样限定它能触及什么，见#chapref(<boundaries>)；怎样交任务、收结果，#partref("交出去以后")各有一章。

核对智能体的事不能交给它自己。交出任务前，你亲眼看到那一项测试失败。宿主询问时，你读懂了要执行的操作才同意。收回结果后，对照记录逐项核对。
