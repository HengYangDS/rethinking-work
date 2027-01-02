# Rethinking Work

The source publication for **《重新理解工作》**, a Chinese book on work and team
collaboration in the agentic era, by **衡阳**. Written from a data department
leader's position, it teaches a team how to think, act and collaborate when
producing a result has become cheaper than understanding it.

## 读者须知

《重新理解工作：智能体时代的工作与团队》，衡阳著。

| 事项                                 | 做法                                                                                                                                                                                                                                                                                                                                                                                            |
| ------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 获取最新版                           | 在[发布页（Releases）](https://github.com/HengYangDS/rethinking-work/releases)最新一版的附件（Assets）中，下载 `rethinking-work-<版本号>.tgz`（同页的 `SHA256SUMS` 记有它的校验值），解压后得到“重新理解工作”文件夹，内有全书的 PDF、一份说明“先读.txt”、练习包“实战练习”文件夹、CC BY 4.0 许可证全文和一份校验清单。名为 Source code 的两个压缩包，内容是仓库的源文件，不必下载。              |
| 指出书中的错误                       | 在[问题页（Issues）](https://github.com/HengYangDS/rethinking-work/issues)点击 New issue，选择 Erratum 表单，填写版本号（印在封面上，PDF 的文件名中也有）、页码、有误的文字和更正（需要 GitHub 账号）。                                                                                                                                                                                         |
| 引用本书                             | 写明作者、书名、所用的版本号，以及该版本的网址（形如 `https://github.com/HengYangDS/rethinking-work/releases/tag/v<版本号>`）。                                                                                                                                                                                                                                                                 |
| 做练习                               | 练习包与全书的 PDF 同在上述压缩包中。解压后先读“重新理解工作”文件夹中的“先读.txt”，再读“实战练习”文件夹中的同名文件。本书附录“随书练习”列出各练习文件夹对应的章节和各章要用到的工具。练习数据均为小规模的合成数据，不含业务数据。读取数据、运行检查都不需要账号；但启动智能体的步骤会调用模型，要用已安装并登录的 Claude Code 或 Codex（书中以 Claude Code 为例），个别章节另有要求，见该附录。 |
| 查书中各次运行的条件和主要结论的依据 | 见本书附录“条件与依据”。                                                                                                                                                                                                                                                                                                                                                                        |
| 参与编写                             | 见 [CONTRIBUTING.md](CONTRIBUTING.md)。本页以下各节面向贡献者，以英文写成。                                                                                                                                                                                                                                                                                                                     |

本仓库的书稿、插图、练习材料和代码，以及据此生成的 PDF 和练习包，按 [CC BY 4.0 许可证](LICENSE)发布，著作权归作者衡阳所有；0.1.0 和 0.2.0 至 0.2.11 各版仍按当时附带的 MIT 许可证。排版所用的第三方软件包和字体（包括嵌入 PDF 的字体）各依其自身的许可证，见 [publication/rights/](publication/rights/)（英文）。

## Read and edit

This is a publication repository, not a workstation manager or a new publishing
engine. The editable manuscript is Chinese; contributor guidance is English.
The edition identity lives in [book/metadata.typ](book/metadata.typ).
The repository version comes only from [VERSION](VERSION); its source changes
are recorded in [CHANGELOG.md](CHANGELOG.md). The edition reads the version
from `VERSION`, so the cover, the PDF's file name and both reader notes of the
edition archive state the version that the release tag names. A version is not
evidence of editorial acceptance.

| Task                                                      | Source owner                                                                                                     |
| --------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------- |
| Follow the argument and reading order                     | [Book](book/README.md)                                                                                           |
| Change one subject, teaching case or a sentence's wording | [Manuscript parts](book/parts/README.md), then the chapter file [book/manuscript.typ](book/manuscript.typ) names |
| Change page design or build settings                      | [Publication](publication/README.md)                                                                             |
| Explain a relationship visually                           | [Editable diagrams](diagrams/README.md)                                                                          |
| Practice with public synthetic inputs                     | [Companion exercises](exercises/README.md)                                                                       |
| Maintain and qualify an edition                           | [Contributing](CONTRIBUTING.md), [edition acceptance](docs/publication-acceptance.md)                            |
| Understand the accepted requirements                      | [OpenSpec specifications](openspec/specs/), one per capability                                                   |
| Understand how the repository is built                    | [How the repository is built](docs/how-the-repository-is-built.md)                                               |

The companion-exercise index and the statement of run conditions and limits belong in
[book/back-matter.typ](book/back-matter.typ). Examples are scenarios set in a
quantitative data team's business context; they name no person, vendor or project. Machine-specific receipts and private state do not belong in tracked
publication inputs.

## Source and output boundaries

The dependency path is `metadata + style + ordered manuscript + diagram
sources -> book/main.typ -> candidate PDF -> qualification -> reader
delivery`. Exercises are companion source, not a second copy of the book.
Contributor guides explain this path; the active Change alone tracks progress.
Each `exercises/cases/<case>/` keeps one case’s inputs, executable example and
expected outcome together; `exercises/templates/` and `exercises/assessment/`
serve reusable work materials and transfer practice respectively.

| Path                                 | Responsibility                                                 | Retention                                                     |
| ------------------------------------ | -------------------------------------------------------------- | ------------------------------------------------------------- |
| `book/`, `diagrams/`, `exercises/`   | Authored teaching and its editable inputs                      | Source history in Git                                         |
| `publication/`, `tests/`, `.config/` | Presentation, native tasks, checks and supply declaration      | Source history in Git                                         |
| `docs/`, `AGENTS.md`, `openspec/`    | Contributor navigation, agent entry and official change intent | Their existing native owners                                  |
| `build/artifacts/`                   | Candidate PDF, edition archive and page previews               | Rebuildable; preserve edition-bound bytes when required       |
| `build/evidence/`                    | Exact-input checks, review and failure receipts                | Retain through their named consumers; not a permanent archive |
| `build/runtime/`                     | Tool caches and bounded test work                              | Release only known owned residue after its consumers finish   |

Keep these distinctions when adding material. The manuscript follows one line: the root, then understanding at three scales (one person; the Agent and what happens after handing over; several people), then the person; a practice module closes each part from the second to the fifth. A tool is named only
as an example of a role it plays. A new medium should
consume the same manuscript and identity rather than introduce another editable
edition.

## Build a candidate

Use the tools that [.config/mise/config.toml](.config/mise/config.toml) declares and its lock binds. The build requires
the pinned Typst packages and the declared fonts; the figures are drawn in the same compile. See
[supply](publication/README.md#supply) before running it on a new machine; `mise install --locked` installs the
declared tools, and these commands do not. On a new machine, run `just --justfile publication/justfile test-env`
once before `check` to sync the locked test environment, or run `mise run ci-supply`, which does that too. The
same verbs are `mise run bootstrap|check|fix` tasks in that
file, and `mise run ci-supply` supplies a CI runner's account. The faces are declared in
[publication/layout/style.typ](publication/layout/style.typ) (`declared-faces`), and the supply guide names the
casks.

```sh
just --justfile publication/justfile bootstrap
just --justfile publication/justfile build
just --justfile publication/justfile check
just --justfile publication/justfile render
```

The candidate is written to `build/artifacts/pdf/`, under the name
[publication/justfile](publication/justfile) gives as `pdf`; page previews go to `build/artifacts/pages/`. These are
generated, ignored outputs.
A successful build is not reader approval or publication. See
[edition acceptance](docs/publication-acceptance.md) for the remaining boundary.

## Contribute and retain

Start at [CONTRIBUTING.md](CONTRIBUTING.md). ETHOS governs source change; official
OpenSpec owns intent and task progress. Git retains committed source history.
Unique evidence and recovery originals stay with their declared consumers until
released, rather than being copied into a second archive here. The guide layers
and how to read a rule here are stated once in that guide.

## Continuous verification

The publication peer runs the full proof and builds the edition's artifacts on every push to `dev`, `main`, a
`proposal/` branch or a release tag, on pull requests that target `dev` or `main`, and on manual dispatch, as
[source CI](publication/README.md#source-ci) describes.

## Repository destinations and license

The same accepted source is published through ETHOS to one peer:

| Peer     | Role                | Destination            | Visibility |
| -------- | ------------------- | ---------------------- | ---------- |
| `github` | Public distribution | A public forge project | Public     |

The peer declaration lives in [.ethos/release.toml](.ethos/release.toml).
Publication preserves exact signed Git objects and verifies the remote. Source
publication does not certify editorial approval or a working remote build. The
peer declares its native CI surface; actual job records establish execution
separately. An independent-machine PDF build reproduced the 1.0.13 release PDF
byte for byte in the CI macOS ARM64 guest (2026-12-31). The CI Linux ARM64
guest matched on 2027-01-01 when system fonts were ignored; on 2027-01-02 the
`pdf` task ignores them itself, and both guests built the same bytes with no
font setting.

The authored source, and the PDF and practice pack built from it, are available
under the [CC BY 4.0 License](LICENSE), copyright 2026 衡阳 (editions 0.1.0 and 0.2.0
through 0.2.11 remain under the MIT License they shipped with). Third-party package and
font licenses are listed in [publication/rights/](publication/rights/) and are not
replaced by this license.
