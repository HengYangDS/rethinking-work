"""Check how the built edition is set: lines, paragraphs, tables, sample boxes and code."""

import re
import subprocess
import tempfile
import unittest
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
from pathlib import Path

import edition
from edition import NS, QUIET, ROOT

from publication.diagnostics import page_diagnostics
from publication.diagnostics.page_diagnostics import IDEOGRAPHS, normalized


def code_lines_not_whole(raws, text):
    """Lines of code blocks with a declared language that do not print whole on one line.

    A PDF viewer copies a visual line break as a newline, so such a line cannot be copied as
    printed. A line counts as whole when it appears on one line of its page, or of the next page,
    where a block may continue; each printed line answers for one source line only, matched in
    order, so an intact copy elsewhere on the page does not answer for a wrapped one.
    """
    pages = [[normalized(line) for line in page.splitlines()] for page in text.split("\f")]
    used, found = set(), []
    for raw in raws:
        if not raw["block"] or not raw["lang"]:
            continue
        page = raw["page"]
        window = [
            (number, index, printed)
            for number in (page, page + 1)
            if 1 <= number <= len(pages)
            for index, printed in enumerate(pages[number - 1])
        ]
        cursor = (page, 0)
        for line in filter(str.strip, raw["text"].split("\n")):
            want = normalized(line)
            match = next(
                (
                    (number, index)
                    for number, index, printed in window
                    if (number, index) >= cursor and (number, index) not in used and want in printed
                ),
                None,
            )
            if match is None:
                found.append((page, line))
            else:
                used.add(match)
                cursor = (match[0], match[1] + 1)
    return found


class CodeLinesWhole(unittest.TestCase):
    def test_an_intact_copy_does_not_answer_for_a_wrapped_line(self):
        raws = [
            {"block": True, "lang": "sh", "page": 1, "text": "echo hello"},
            {"block": True, "lang": "sh", "page": 1, "text": "echo hello"},
        ]
        text = "Head\necho\nhello\nother\necho hello\n1\f"
        self.assertEqual(code_lines_not_whole(raws, text), [(1, "echo hello")])


class EditionLayout(edition.Edition):
    def test_code_lines_print_whole(self):
        # Commands are copied from the PDF: every line of a code block with a declared language
        # prints whole on one line. Output blocks carry no language and are left to the page review.
        self.assertEqual(code_lines_not_whole(self.fact("raws"), self.read("text")), [])

    # Five rules are page_diagnostics' own, which the page report applies to a PDF already built;
    # each function's docstring is the rule.
    def test_no_wrapped_line_ends_with_a_single_character_alone(self):
        lines, _ = self.layout_lines()
        self.assertEqual(page_diagnostics.alone(lines, edition.declared()), [])

    def test_justified_lines_keep_chinese_characters_close(self):
        found = page_diagnostics.opened(self.pages(), edition.declared())
        self.assertEqual(found, [], "lines opened past the declared bound")

    def test_no_page_ends_with_a_lead_in(self):
        # A paragraph that ends with a colon introduces what follows it, so the layout keeps it
        # with that block: no line level with a page's last body line ends with a colon. Every
        # line at that height is read, since the cells of a table's last row stand level.
        found = []
        for number, page in enumerate(self.pages(), 1):
            body = page_diagnostics.body_lines(page)
            found += [
                (number, text.strip()[-16:])
                for text, top, _ in body
                if abs(top - body[-1][1]) < 1 and text.strip().endswith("\uff1a")
            ]
        self.assertEqual(found, [])

    def test_split_code_blocks_keep_the_least_part_on_each_page(self):
        thin, parted = page_diagnostics.split_code(
            self.fact("raws"), self.read("text").split("\f"), edition.declared()
        )
        self.assertEqual(thin, [], "code blocks split with fewer printed lines than the least part")
        self.assertEqual(
            parted, [], "code blocks split inside a command continued on the next line"
        )

    def test_figures_stand_inside_their_section(self):
        # A figure is set in the section that calls it: below that section's heading and above the
        # next heading. It is found by its caption line, 图 and its number before the caption's
        # opening words.
        lines, _ = self.layout_lines()
        outside = []
        for number, figure in enumerate(self.fact("figure sections"), 1):
            words = re.sub(r"\s+", "", figure["caption"])[:6]
            set_at = [
                (page, top) for page, text, _, top in lines if text.startswith(f"图{number}{words}")
            ]
            heading = (figure["heading"]["page"], figure["heading"]["y"])
            following = (figure["next"]["page"], figure["next"]["y"])
            if len(set_at) != 1 or not heading < set_at[0] < following:
                outside.append((number, set_at, heading, following))
        self.assertEqual(outside, [], "figures set outside their own section")

    def test_figures_are_centred_in_the_column(self):
        # A figure stands centred in the text column with its caption centred under it, so the
        # caption's first line, found as above, is centred between the body's margins. The right
        # margin is where most lines end, since a justified line runs to it. A caption line that
        # ends with a full-width mark, whose right half is blank, measures a quarter em (about
        # 2pt) off its centre; a figure set flush left is off by tens of points.
        lines = [
            (number, "".join(word.text or "" for word in line.findall("pdf:word", NS)))
            + (float(line.get("xMin")), float(line.get("xMax")))
            for number, page in enumerate(self.pages(), 1)
            for line in page.findall(".//pdf:line", NS)
        ]
        _, left = self.layout_lines()
        right = Counter(round(end, 1) for *_, end in lines).most_common(1)[0][0]
        off = []
        for number, figure in enumerate(self.fact("figure sections"), 1):
            words = re.sub(r"\s+", "", figure["caption"])[:6]
            for page, text, start, end in lines:
                shift = (start + end - left - right) / 2
                if text.startswith(f"图{number}{words}") and abs(shift) > 3:
                    off.append((number, page, round(shift, 1)))
        self.assertEqual(off, [], "figures set off the centre of the column")

    def test_no_body_line_opens_with_a_closing_mark(self):
        # Chinese typesetting never opens a line with a closing mark. A short inline command is set
        # whole in a box, and a box may break on either side, so the layout must keep the mark that
        # follows it on the same line. Lines flush with the text block are body lines.
        lines, margin = self.layout_lines()
        opened = [
            (page, text[:20])
            for page, text, left, _ in lines
            if abs(left - margin) < 0.6 and text and text[0] in edition.declared()["closing marks"]
        ]
        self.assertEqual(opened, [])

    def test_body_paragraphs_use_aligned_starts_and_visible_spacing(self):
        # Every body paragraph, located natively, starts flush with the text block; lines within a
        # paragraph step one body line and adjacent paragraphs two, as the layout declares. Chapter
        # openings and the cover carry their own apparatus and are left to the page review.
        paragraphs = self.fact("paragraphs")
        breaks = self.fact("breaks")
        declared = edition.declared()
        openings = {item["page"] for item in self.fact("openings")}
        front = min(openings)
        margin = Counter(round(item["x"], 2) for item in paragraphs).most_common(1)[0][0]
        pages = self.pages()

        def ideograph(text):
            return re.match(f"[{IDEOGRAPHS}]", text) is not None

        def top(line):
            # The top of the line's first word that opens with an ideograph and is set at the body
            # size. An ideograph inside an inline command is set smaller in the code face and sits
            # lower, and a word joined to a Latin quotation mark stands taller; either one would
            # misplace the line (a line opening with 「echo … >> 文件」, 2026-12-03).
            size = declared["body size"]
            return next(
                (
                    float(w.get("yMin"))
                    for w in line.findall("pdf:word", NS)
                    if ideograph(w.text or "")
                    and abs(float(w.get("yMax")) - float(w.get("yMin")) - size) < 0.5
                ),
                None,
            )

        def flush(line):
            # A line that opens with an opening mark keeps only the half cell the mark sits in, at
            # the margin or hung outside it (clreq 6.3.2.3); any other line starts at the margin.
            words = line.findall("pdf:word", NS)
            opening = (words[0].text or "")[:1] in declared["opening marks"] if words else False
            half = declared["body size"] / 2 if opening else 0
            return -half - 0.6 < float(line.get("xMin")) - margin < (half or 0.6)

        starts = defaultdict(list)
        for item in paragraphs + breaks:
            starts[item["page"]].append(item["y"])
        indented, line_steps, paragraph_steps = [], [], []
        for index, paragraph in enumerate(paragraphs):
            page = paragraph["page"]
            if page in openings or page < front or abs(paragraph["x"] - margin) > 0.01:
                continue
            lines = pages[page - 1].findall(".//pdf:line", NS)
            candidates = [
                (abs(top(line) - paragraph["y"]), position)
                for position, line in enumerate(lines)
                if top(line) is not None
            ]
            if not candidates or min(candidates)[0] > 8:
                continue
            position = min(candidates)[1]
            first = lines[position]
            if not flush(first):
                indented.append(page)
            bound = min((y for y in starts[page] if y > paragraph["y"] + 1), default=float("inf"))
            if position + 1 < len(lines):
                following = lines[position + 1]
                words = following.findall("pdf:word", NS)
                if (
                    words
                    and ideograph(words[0].text or "")
                    and flush(following)
                    and top(following) is not None
                    and top(following) < bound - 4
                ):
                    line_steps.append((page, top(following) - top(first)))
            previous = paragraphs[index - 1] if index else None
            if (
                previous
                and previous["page"] == page
                and abs(previous["x"] - margin) < 0.01
                and not any(
                    item["page"] == page and previous["y"] < item["y"] < paragraph["y"]
                    for item in breaks
                )
                and position
                and top(lines[position - 1]) is not None
            ):
                paragraph_steps.append((page, top(first) - top(lines[position - 1])))
        self.assertEqual(indented, [])
        # A reader that lost a whole chapter's paragraphs would still find steps elsewhere. A
        # numbered chapter is mainly prose and runs past its opening page, so each must show both
        # kinds; practices and appendices are partly lists and tables, and the closing and the
        # afterword are short.
        marks = self.fact("chapter marks")

        def chapter(page):
            return next((m["chapter"] for m in reversed(marks) if m["page"] <= page), None)

        numbered = {mark["chapter"] for mark in marks if mark["chapter"].isdigit()}
        for steps in (line_steps, paragraph_steps):
            self.assertEqual(sorted(numbered - {chapter(page) for page, _ in steps}), [])
        line = declared["body line"]
        self.assertEqual([s for s in line_steps if abs(s[1] - line) > 0.5], [])
        self.assertEqual([s for s in paragraph_steps if abs(s[1] - 2 * line) > 0.5], [])

    def test_table_columns_align_as_their_contents_read(self):
        # CY/T 170—2019 7.2.2: the first column names its rows and is set flush left; any other
        # column whose body cells all hold numbers is set flush right, on the units digit; every
        # other column is set flush left. Nothing is centred. A number is digits with their
        # separators, sign and percent, or a count of a total (5 / 6); a range, a unit or words
        # make a cell text.
        number = re.compile(edition.declared()["number pattern"])
        tables = self.fact("tables")
        found = []
        for index, table in enumerate(tables):
            n = table["columns"]
            body = table["cells"][n:]
            for column in range(n):
                filled = [cell for cell in body[column::n] if cell]
                wanted = (
                    "right"
                    if column and filled and all(number.match(cell) for cell in filled)
                    else "left"
                )
                if table["align"][column] != wanted:
                    found.append((index, column, table["align"][column], wanted, filled[:3]))
        self.assertTrue(tables)
        self.assertTrue(any("right" in table["align"] for table in tables))
        self.assertEqual(found, [])

    def test_tables_and_sample_boxes_meet_page_ends_cleanly(self):
        facts, declared = self.edition.facts, edition.declared()
        feet = page_diagnostics.feet_of(self.pages())
        self.assertTrue(page_diagnostics.opening_blocks(facts))
        self.assertEqual(
            page_diagnostics.short_pages(facts, feet, declared),
            {},
            "pages left short before a table or a sample box, in pt",
        )
        self.assertEqual(
            page_diagnostics.split_blocks(facts, feet, declared),
            [],
            "split blocks with a part below the declared least, in pt",
        )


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
        command = ["typst", "compile", "--root", str(ROOT), str(source), str(pdf)]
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


# Lines of Han characters and runs of marks around a curly quotation mark, with each line's width in
# cells (W3C clreq: each mark a full cell, two marks side by side one and a half).
QUESTION, ANSWER = "#question(<q-a>)题目。", "#answer(<q-a>)答案。"


class QuestionAnswerPairs(unittest.TestCase):
    def test_a_question_and_its_answer_compile_only_as_a_pair(self):
        """A question and its answer take one number and link to each other, so the compile refuses
        a question without an answer, an answer without a question, a second answer to one question
        and an answer whose label marks something that is not a question."""
        specimen_pages([QUESTION, ANSWER])
        unpaired = {
            "a question without an answer": (
                [QUESTION],
                "label `<q-a-answer>` does not exist in the document",
            ),
            "an answer without a question": (
                [ANSWER],
                "label `<q-a>` does not exist in the document",
            ),
            "two answers to one question": (
                [QUESTION, ANSWER, ANSWER],
                "label `<q-a-answer>` occurs multiple times in the document",
            ),
            "an answer to a heading": (
                ["== 标题 <q-a>", ANSWER],
                "answer: <q-a> does not mark a question",
            ),
        }
        for case, (parts, message) in unpaired.items():
            with self.subTest(case):
                compiled, pages = specimen_compilation(parts)
                self.assertNotEqual(compiled.returncode, 0, compiled.stderr)
                self.assertIsNone(pages)
                self.assertIn(message, compiled.stderr)


QUOTE_LINES = (("甲“乙”丙", 5), ("甲：“乙”，丙", 6), ("甲“乙。”丙", 5.5), ("甲”；“乙", 4))


class QuotationMarkCells(unittest.TestCase):
    def test_quotation_marks_take_full_cells(self):
        set_lines = {
            "".join(w.text or "" for w in line.findall("pdf:word", NS)): (
                float(line.get("xMax")) - float(line.get("xMin"))
            )
            for page in specimen_pages([text for text, _ in QUOTE_LINES])
            for line in page.findall(".//pdf:line", NS)
        }
        size = edition.declared()["body size"]
        found = [
            (text, round(set_lines.get(text, 0) / size, 2), cells)
            for text, cells in QUOTE_LINES
            if abs(set_lines.get(text, 0) / size - cells) > 0.05
        ]
        self.assertEqual(found, [])


class NumberUnits(unittest.TestCase):
    def test_a_week_range_stays_on_one_line(self):
        # 第 2～3 周 is one piece: in columns of every width around the reading-paths table's, each
        # expression stands whole on one line, once per column.
        text = "再共读四周（合计九周）：第 1 周共读第一部，第 2～3 周共读第五部，第 4 周组内做练四"
        parts = [f"#block(width: {width}pt)[{text}]" for width in range(80, 262, 6)]
        lines = [
            "".join(word.text or "" for word in line.findall("pdf:word", NS))
            for page in specimen_pages(parts)
            for line in page.findall(".//pdf:line", NS)
        ]
        for expression in ("第1周", "第2～3周", "第4周"):
            with self.subTest(expression=expression):
                whole = sum(re.sub(r"\s+", "", line).count(expression) for line in lines)
                self.assertEqual(whole, len(parts))


class DiagramWidths(unittest.TestCase):
    def test_every_diagram_fits_the_text_block(self):
        # A diagram is drawn within the text block; one wider runs into both margins, however well
        # it is centred. Each is measured alone, as the figure draws it, without the book's layout.
        names = sorted(path.stem for path in (ROOT / "diagrams").glob("*.typ"))
        source = "".join(
            f'#{{ import "/diagrams/{name}.typ": body; context [#metadata(("{name}", '
            "measure(body).width.pt()))<diagram-width>] }\n"
            for name in names
        )
        workspace = ROOT / "build/runtime/work"
        workspace.mkdir(parents=True, exist_ok=True)
        with tempfile.NamedTemporaryFile("w", suffix=".typ", dir=workspace) as probe:
            probe.write(source)
            probe.flush()
            found = edition.evaluate(
                "query(<diagram-width>).map(it => it.value)", inputs=(), within=probe.name
            )
        text = edition.declared()["text width"]
        self.assertEqual(sorted(name for name, _ in found), names)
        wide = [(name, round(width, 1)) for name, width in found if width > text]
        self.assertEqual(wide, [], f"diagrams wider than the text block, {text} pt")


if __name__ == "__main__":
    unittest.main()
