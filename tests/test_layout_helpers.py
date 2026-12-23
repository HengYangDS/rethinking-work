"""Specimens of the edition's layout rules: lead-ins, chapter closings and references."""

import subprocess
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

import edition
from edition import NS, QUIET, ROOT

# Every kind of block the manuscript sets after a paragraph, as the manuscript writes it.
SPECIMEN_BLOCKS = (
    "```sh\necho x\n```",
    '#matrix(title: "表题", columns: (1fr, 1fr), [*甲*], [*乙*], [表一], [表二])',
    '#note("注", [框内文字。])',
    "#card[卡][- 卡项一\n- 卡项二]",
    "- 列项一\n- 列项二",
    "+ 序项一\n+ 序项二",
    "普通段落。",
)
SPECIMEN_PREAMBLE = """#import "/publication/layout/packages.typ": neat-book
#import "/publication/layout/style.typ": *
#show: neat-book.with(title: "specimen", author: "specimen", ..publisher-design)
#show: publication-design
"""


def specimen_compilation(parts):
    """Compile the parts of a specimen in the edition's layout: the finished compile and, when it
    succeeded without a message, the pages of its PDF."""
    workspace = ROOT / "build/runtime/work"
    workspace.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="specimen-", dir=workspace) as scratch:
        source, pdf = Path(scratch) / "specimen.typ", Path(scratch) / "specimen.pdf"
        source.write_text(SPECIMEN_PREAMBLE + "\n\n".join(parts) + "\n")
        # The supply holds every face the layout declares. Scanning the host's fonts as well takes
        # as long as the specimen itself.
        fonts = "--ignore-system-fonts"
        command = ["typst", "compile", fonts, "--root", str(ROOT), str(source), str(pdf)]
        compiled = subprocess.run(command, cwd=ROOT, **QUIET, check=False)
        if compiled.returncode or compiled.stderr:
            return compiled, None
        layout = edition.read_pdf("pdftotext", "-bbox-layout", str(pdf), "-").stdout
    return compiled, ET.fromstring(layout).findall(".//pdf:page", NS)


def specimen_pages(parts):
    """Compile the parts of a specimen in the edition's layout and return the pages of its PDF.

    Any message of the compiler fails the specimen: a warning says that the layout did not settle or
    that the PDF hides something.
    """
    compiled, pages = specimen_compilation(parts)
    if pages is None:
        raise AssertionError(f"typst compile of the specimen:\n{compiled.stderr}")
    return pages


def specimen_steps(end):
    """Compile a specimen whose paragraphs end with `end` and return the step to each line from the
    line above it, page by page, with the start of the lower line.

    Each kind of block follows such a paragraph, and such a paragraph follows each kind of block; a
    heading comes first.
    """
    parts = ["== 标题", f"首段{end}"]
    for block in SPECIMEN_BLOCKS:
        parts += ["前文段落。", f"引出段落{end}", block, f"块后段落{end}", block, "#pagebreak()"]
    steps = []
    for number, page in enumerate(specimen_pages(parts), 1):
        lines = sorted(
            (float(words[0].get("yMin")), "".join(w.text or "" for w in words))
            for line in page.findall(".//pdf:line", NS)
            if (words := line.findall("pdf:word", NS))
        )
        body = [line for line in lines if line[1] != str(number)]
        steps += [
            (number, round(lower[0] - upper[0], 1), lower[1][:6])
            for upper, lower in zip(body, body[1:], strict=False)
        ]
    return steps


class LeadInSpacing(unittest.TestCase):
    def test_lead_ins_are_spaced_as_paragraphs(self):
        # A paragraph that ends with a colon is kept with the block it introduces, and that must
        # change no spacing: the specimen whose paragraphs end with a colon steps from line to line
        # exactly as the one whose paragraphs end with a full stop.
        lead_ins, paragraphs = specimen_steps("："), specimen_steps("。")
        self.assertEqual(len(lead_ins), len(paragraphs))
        # Each kind of block has a page of its own, and each page is measured.
        pages = set(range(1, len(SPECIMEN_BLOCKS) + 1))
        self.assertEqual(pages - {page for page, _, _ in lead_ins}, set())
        self.assertEqual(
            [
                (lead_in, paragraph)
                for lead_in, paragraph in zip(lead_ins, paragraphs, strict=True)
                if abs(lead_in[1] - paragraph[1]) > 0.3
            ],
            [],
        )

    def test_a_lead_in_that_ends_after_quotation_marks_stays_with_its_block(self):
        # A run of marks such as ”）： ends with a word joiner that keeps the run on one line, so
        # the paragraph's text does not end with the colon itself. Above the lead-in, a block
        # leaves the page shorter by steps around the height of the lead-in and its code block;
        # wherever the code block moves to the next page, the lead-in moves with it.
        parts = []
        for short in range(20, 81, 4):
            parts += [
                f"#block(breakable: false, height: 100% - {short}pt)[上文]",
                "引出（比如“段落”）：",
                "```sh\necho one\necho two\n```",
                "#pagebreak()",
            ]
        pages = [
            "".join(word.text or "" for word in page.findall(".//pdf:word", NS))
            for page in specimen_pages(parts)
        ]
        self.assertEqual(sum(page.count("引出") for page in pages), len(range(20, 81, 4)))
        alone = [n for n, page in enumerate(pages, 1) if "引出" in page and "echo" not in page]
        self.assertEqual(alone, [], "pages where the lead-in stands without its block")

    def test_a_lead_in_that_links_to_its_block_is_set_as_one_without_a_link(self):
        # Under a heading, a lead-in and a block that fits the page only with the heading's space
        # above the lead-in. A rule that reads another space there when the lead-in links to the
        # block moves the block to the next page and the link's target with it, and the layout does
        # not settle: the specimen's compile then warns. That window is as wide as the paragraph
        # step less the heading's space (more than the four points between two cases), and its
        # place depends on the heading's size, so the cases run through the heights around it. The
        # specimen ends on a paragraph: the wrong reading is the state as the document ends, and it
        # differs from the right one only while that is not a block.
        def fits(lead_in):
            parts = []
            for number, short in enumerate(range(20, 81, 4)):
                block = f'[块内文字#label("block-{number}")]'
                parts += [
                    f"== 标题{number}",
                    lead_in.format(target=f"block-{number}"),
                    f"#block(breakable: false, height: 100% - {short}pt){block}",
                    "块后段落。",
                    "#pagebreak()",
                ]
            pages = [
                "".join(word.text or "" for word in page.findall(".//pdf:word", NS))
                for page in specimen_pages(parts)
            ]
            return ["块内文字" in page for page in pages if "标题" in page]

        linked, plain = fits("引出段落，见#link(<{target}>)[后文]："), fits("引出段落，见后文：")
        # Each block stands where it stands under a lead-in without a link, and both outcomes
        # occur, so the heights straddle the window.
        self.assertEqual(linked, plain)
        self.assertEqual(set(plain), {True, False})

    def test_a_bold_lead_in_with_an_opening_mark_stays_with_its_block(self):
        # A paragraph that opens inside an element with an opening mark takes back the half cell
        # and is then kept with the block it introduces, as any other lead-in. Above the lead-in,
        # a block leaves the page shorter by steps around the height of the lead-in and its code
        # block; wherever the code block moves to the next page, the lead-in moves with it.
        parts = []
        for short in range(20, 81, 4):
            parts += [
                f"#block(breakable: false, height: 100% - {short}pt)[上文]",
                "*“引出”*如下：",
                "```sh\necho one\necho two\n```",
                "#pagebreak()",
            ]
        pages = [
            "".join(word.text or "" for word in page.findall(".//pdf:word", NS))
            for page in specimen_pages(parts)
        ]
        self.assertEqual(sum(page.count("引出") for page in pages), len(range(20, 81, 4)))
        alone = [n for n, page in enumerate(pages, 1) if "引出" in page and "echo" not in page]
        self.assertEqual(alone, [], "pages where the lead-in stands without its block")

    def test_a_bold_lead_in_with_an_opening_mark_steps_as_a_paragraph(self):
        # The lead-in's line is read at the word 「如下」, set in the same face in both
        # specimens: the bold 「引出」 opening the shifted paragraph sits higher in its cell.
        def gaps(lead_in):
            page = specimen_pages(["上文一段。", lead_in, "```sh\necho one\n```"])[0]
            ys = {}
            for line in page.findall(".//pdf:line", NS):
                for word in line.findall("pdf:word", NS):
                    for key in ("上文", "如下", "echo"):
                        if key in (word.text or ""):
                            ys[key] = float(word.get("yMin"))
            return round(ys["如下"] - ys["上文"], 1), round(ys["echo"] - ys["如下"], 1)

        self.assertEqual(gaps("*“引出”*如下："), gaps("引出如下："))


class Closing(unittest.TestCase):
    def test_a_chapter_closing_stays_with_the_paragraph_before_it(self):
        # The closing block is kept whole, and the paragraph before it moves with it: where the
        # paragraph fits at the foot of a page and the closing does not, the closing is not left
        # on a page of its own.
        parts = []
        for short in range(20, 81, 4):
            parts += [
                f"#block(breakable: false, height: 100% - {short}pt)[上文]",
                "结束前的一段。",
                "#closing[结束语一行。]",
                "#pagebreak()",
            ]
        pages = [
            "".join(word.text or "" for word in page.findall(".//pdf:word", NS))
            for page in specimen_pages(parts)
        ]
        self.assertEqual(sum(page.count("结束语") for page in pages), len(range(20, 81, 4)))
        alone = [n for n, page in enumerate(pages, 1) if "结束语" in page and "结束前" not in page]
        self.assertEqual(alone, [], "pages where the closing stands without its paragraph")

    def test_the_paragraph_before_a_closing_keeps_its_step(self):
        def y(page, text):
            for line in page.findall(".//pdf:line", NS):
                words = line.findall("pdf:word", NS)
                if text in "".join(w.text or "" for w in words):
                    return float(words[0].get("yMin"))
            raise AssertionError(text)

        before = specimen_pages(["上文一段。", "结束前的一段。", "普通段落。"])[0]
        closed = specimen_pages(["上文一段。", "结束前的一段。", "#closing[结束语一行。]"])[0]
        self.assertEqual(
            round(y(closed, "结束前") - y(closed, "上文"), 1),
            round(y(before, "结束前") - y(before, "上文"), 1),
        )

    def test_a_block_between_the_paragraph_and_the_closing_leaves_it_in_place(self):
        # Only the block directly before a closing sticks to it: with another block between, the
        # paragraph stays on the page it reached on its own, as it does with no closing after it.
        def moved(middle, closing):
            parts = []
            for short in range(20, 81, 4):
                parts += [
                    f"#block(breakable: false, height: 100% - {short}pt)[上文]",
                    "结束前的一段。",
                ]
                if middle:
                    parts.append(middle)
                if closing:
                    parts.append("#closing[结束语一行。]")
                parts.append("#pagebreak()")
            pages = [
                "".join(word.text or "" for word in page.findall(".//pdf:word", NS))
                for page in specimen_pages(parts)
            ]
            return [n for n, page in enumerate(pages, 1) if "结束前" in page and "上文" not in page]

        alone = moved(None, closing=False)
        self.assertTrue(alone)
        for middle in (
            '#matrix(title: "表题", columns: (1fr, 1fr), [*甲*], [*乙*], [表一], [表二])',
            "- 列项一\n- 列项二",
            '#note("注", [框内文字。])',
            "== 中间标题",
        ):
            self.assertEqual(moved(middle, closing=True), alone, middle)

    def test_an_opening_mark_paragraph_before_a_closing_stays_with_it(self):
        # The paragraph before a closing may open inside an element; the shift is settled before
        # the closing is looked for, so the closing is not left on a page of its own.
        parts = []
        for short in range(20, 81, 4):
            parts += [
                f"#block(breakable: false, height: 100% - {short}pt)[上文]",
                "*“结束前”*的一段。",
                "#closing[结束语一行。]",
                "#pagebreak()",
            ]
        pages = [
            "".join(word.text or "" for word in page.findall(".//pdf:word", NS))
            for page in specimen_pages(parts)
        ]
        self.assertEqual(sum(page.count("结束语") for page in pages), len(range(20, 81, 4)))
        alone = [n for n, page in enumerate(pages, 1) if "结束语" in page and "结束前" not in page]
        self.assertEqual(alone, [], "pages where the closing stands without its paragraph")

    def test_a_paragraph_that_starts_with_a_space_is_not_a_shifted_one(self):
        # A paragraph of its own that begins with a half-cell space runs the lead-in logic: where
        # the block it introduces moves to the next page, the lead-in moves with it.
        parts = []
        for short in range(20, 81, 4):
            parts += [
                f"#block(breakable: false, height: 100% - {short}pt)[上文]",
                "#h(-0.5em)引出如下：",
                "```sh\necho one\necho two\n```",
                "#pagebreak()",
            ]
        pages = [
            "".join(word.text or "" for word in page.findall(".//pdf:word", NS))
            for page in specimen_pages(parts)
        ]
        alone = [n for n, page in enumerate(pages, 1) if "引出" in page and "echo" not in page]
        self.assertEqual(alone, [], "pages where the lead-in stands without its block")


class ReferenceTargets(unittest.TestCase):
    CHAPTER = '= 标题\n#metadata((kind: "chapter", mark: "01"))<chapter-navigation>'
    TABLE = (
        '#matrix(title: "表题", tag: <t-ref>, columns: (1fr, 1fr), [*状态*], [*次序*], [成功], [1])'
    )

    def test_a_row_pointer_names_a_data_row_and_not_a_column_heading(self):
        specimen_pages([self.CHAPTER, self.TABLE, "#tabref(<t-ref>, row: [成功])"])
        compiled, pages = specimen_compilation(
            [self.CHAPTER, self.TABLE, "#tabref(<t-ref>, row: [状态])"]
        )
        self.assertNotEqual(compiled.returncode, 0, compiled.stderr)
        self.assertIsNone(pages)
        self.assertIn('tabref: no cell of the table <t-ref> reads "状态"', compiled.stderr)

    def test_a_figure_reference_names_an_image_figure(self):
        compiled, pages = specimen_compilation(
            [self.CHAPTER, "#figure(table(columns: 1, [甲], [乙]))<t-fig>", "#figref(<t-fig>)"]
        )
        self.assertNotEqual(compiled.returncode, 0, compiled.stderr)
        self.assertIsNone(pages)
        self.assertIn("figref: <t-fig> does not mark an image figure", compiled.stderr)

    def test_a_row_pointer_reads_only_body_cells(self):
        # A table's footer is not a data row either, and its cells are not read as rows; a body
        # cell still names its row.
        footer = (
            "#context table-number.step()\n"
            '#metadata("table")<t-foot>'
            "#table(columns: 2, table.header([*状态*], [*次序*]), [成功], [1], "
            "table.footer([脚], [备注]))"
        )
        specimen_pages([self.CHAPTER, footer, "#tabref(<t-foot>, row: [成功])"])

    def test_an_index_subentry_needs_a_parent_key(self):
        specimen_pages(
            ['说明#idx("甲", sub: "乙")。', '#book-index(("甲": "jia3", "甲/乙": "yi3"))']
        )
        compiled, pages = specimen_compilation(
            ['说明#idx("甲", sub: "乙")。', '#book-index(("甲/乙": "yi3"))']
        )
        self.assertNotEqual(compiled.returncode, 0, compiled.stderr)
        self.assertIsNone(pages)
        self.assertIn('index: no parent sort key for "甲"', compiled.stderr)
