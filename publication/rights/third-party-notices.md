# Third-party notices

This publication imports Neat Book and, for its figures, fletcher, from Typst
Universe at the versions that [packages.typ](../layout/packages.typ) declares,
without copying or patching their source. The author of this manuscript is
separate from the package authors.
Neither package use nor a reference implies an endorsement.

## Neat Book

Source: <https://github.com/xiong-ZH-zq/neat-book>.
The complete publisher license follows:

MIT License

Copyright (c) 2026 xzqbear

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

## Publisher dependency and asset notices

The [complete notice supplied with Neat Book 0.1.0](neat-book-notice.md) is
retained verbatim in its own document, as attributed publisher material.
Statements about its example book describe the publisher's examples, not an
assertion that this manuscript uses every listed icon or asset.

## Figure packages

The figures are drawn with fletcher, imported by version from Typst Universe;
fletcher imports CeTZ, and CeTZ imports oxifmt. None of these packages' source
is copied into this repository, and each keeps its own license, which the
repository's CC BY 4.0 License does not replace. Each complete package tree, its
`LICENSE` files included, is bound by
[typst-packages.sha256](../supply/typst-packages.sha256).

| Package             | License           | Source                                         |
| ------------------- | ----------------- | ---------------------------------------------- |
| fletcher            | MIT               | <https://github.com/fletcher-package/fletcher> |
| CeTZ (via fletcher) | LGPL-3.0-or-later | <https://github.com/cetz-package/cetz>         |
| oxifmt (via CeTZ)   | MIT OR Apache-2.0 | <https://github.com/PgBiel/typst-oxifmt>       |

## Language icons shown in this edition

The code blocks of this edition show the language icon that codly-languages
0.1.10 supplies, as the Neat Book code setup displays it. An icon is not
altered except by uniform scaling for the badge; it identifies the language of
the code and does not brand or endorse this publication. The language tags this
edition prints and their icons are:

| Tag      | Language | Icon           | Icon set     | License                                      |
| -------- | -------- | -------------- | ------------ | -------------------------------------------- |
| `sh`     | Shell    | `bash.svg`     | Devicon      | MIT, copyright (c) 2015 konpa                |
| `json`   | JSON     | `json.svg`     | Devicon      | MIT, copyright (c) 2015 konpa                |
| `md`     | Markdown | `markdown.svg` | vscode-icons | MIT, copyright The vscode-icons Contributors |
| `python` | Python   | `python.svg`   | Devicon      | MIT, copyright (c) 2015 konpa                |
| `sql`    | SQL      | `sql.svg`      | vscode-icons | MIT, copyright The vscode-icons Contributors |
| `yaml`   | YAML     | `yaml.svg`     | Devicon      | MIT, copyright (c) 2015 konpa                |

Devicon: <https://github.com/devicons/devicon>, license
<https://github.com/devicons/devicon/blob/master/LICENSE>. vscode-icons:
<https://github.com/vscode-icons/vscode-icons>, license
<https://github.com/vscode-icons/vscode-icons/blob/master/LICENSE>. Python and
its two-snakes logo are trademarks of the Python Software Foundation; see
<https://www.python.org/community/logos/> and
<https://www.python.org/psf/trademarks/>.

## Authored publication and local executors

The authored manuscript, diagrams, documentation, code and teaching
fixtures, and the PDF and practice pack built from them, are licensed
under the repository's
[CC BY 4.0 License](../../LICENSE), copyright (c) 2026 衡阳. This grant does not replace
third-party licenses. The publisher notice describes Neat Book's own examples
and font choices; this publication's font supply is described below.

The tools the build and its checks run are separately installed, not vendored
source: [config.toml](../../.config/mise/config.toml) declares their versions
and [brewfile](../brewfile) installs the PDF inspection tools where Homebrew exists; the CI Linux guest uses its
system `poppler-utils` package. Preserve their
licenses and any required notices if a later authorized distribution includes
their code.

## Authored publication fonts

No standalone font binaries are included in this repository's source. The
delivered PDF embeds its used font faces, which is distinct from distributing
the original font files. Source-code licenses, including the CC BY 4.0 License that
also covers the PDF, do not relicense those fonts.

| Font supply       | Source and terms                                                                                                                                                                                                                                                                                                                                                                |
| ----------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Noto Serif CJK SC | The official [Noto CJK Serif release](https://github.com/notofonts/noto-cjk/releases) whose archive [noto-serif.url](../supply/noto-serif.url) names, under [SIL OFL 1.1](https://github.com/notofonts/noto-cjk/blob/main/Serif/LICENSE).                                                                                                                                       |
| Charis            | SIL International's [Charis release](https://software.sil.org/charis/) whose archive [charis.url](../supply/charis.url) names, under SIL OFL 1.1 (the archive's `OFL.txt`; Reserved Font Names "Charis" and "SIL").                                                                                                                                                             |
| Noto Sans CJK SC  | The official [Noto CJK Sans release](https://github.com/notofonts/noto-cjk/releases) whose archive [noto.url](../supply/noto.url) names, under [SIL OFL 1.1](https://github.com/notofonts/noto-cjk/blob/main/Sans/LICENSE).                                                                                                                                                     |
| DejaVu Sans Mono  | Embedded in [typst-assets](https://github.com/typst/typst-assets), the repository of the fonts built into the Typst that [config.toml](../../.config/mise/config.toml) declares; the [font notices](https://dejavu-fonts.github.io/License.html) cover Bitstream Vera, public-domain DejaVu changes and imported Arev glyphs. Typst's Apache-2.0 license does not replace them. |
| Libertinus Serif  | Embedded in the same typst-assets; under [SIL OFL 1.1](https://github.com/alerque/libertinus/blob/master/OFL.txt). The delivered PDF uses it for one symbol in a printed output.                                                                                                                                                                                                |

SIL OFL 1.1 states that its requirement for the fonts to remain under that license does not apply to a document
created with them, such as the delivered PDF; this repository does not redistribute the font files themselves. These
are notes on the licenses' texts, not legal advice. No Apple system font is declared or embedded. A different font
file, use or distribution needs its own review.
