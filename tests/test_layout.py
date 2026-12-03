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

# The Han characters the checks count as ideographs: the CJK Unified Ideographs block.
IDEOGRAPHS = "\u4e00-\u9fff"


def normalized(line):
    return re.sub(r"\s+", " ", line).strip()


def code_lines_not_whole(raws, text):
    """Lines of code blocks with a declared language that do not print whole on one line.

    A PDF viewer copies a visual line break as a newline, so such a line cannot be copied as
    printed. A line counts as whole when it appears on one line of its page, or of the next page,
    where a block may continue.
    """
    pages = [[normalized(line) for line in page.splitlines()] for page in text.split("\f")]
    found = []
    for raw in raws:
        if not raw["block"] or not raw["lang"]:
            continue
        for line in filter(str.strip, raw["text"].split("\n")):
            near = pages[raw["page"] - 1 : raw["page"] + 1]
            if not any(normalized(line) in printed for page in near for printed in page):
                found.append((raw["page"], line))
    return found


class EditionLayout(edition.Edition):
    def test_code_lines_print_whole(self):
        # Commands are copied from the PDF: every line of a code block with a declared language
        # prints whole on one line. Output blocks carry no language and are left to the page review.
        self.assertEqual(code_lines_not_whole(self.fact("raws"), self.read("text")), [])

    def test_no_wrapped_line_ends_with_a_single_character_alone(self):
        # No paragraph, table cell or sample box wraps with one character alone on its last line:
        # one Han character, with any closing marks, set directly under a line that starts at the
        # same left edge. A cell that holds one character has no such line above it.
        lines, _ = self.layout_lines()
        bound = edition.declared()["line bound"]
        closing = re.escape(edition.declared()["closing marks"])
        alone = re.compile(f"[{IDEOGRAPHS}][{closing}]*")
        found = [
            (page, text)
            for page, text, x0, top in lines
            if alone.fullmatch(text)
            and any(o == page and abs(x - x0) < 1 and 0 < top - y <= bound for o, _, x, y in lines)
        ]
        self.assertEqual(found, [])

    def test_justified_lines_keep_chinese_characters_close(self):
        # Justification opens the space between two Chinese characters of the body text by no more
        # than the layout declares: past it a line reads as letter-spaced. Each ideograph is one em
        # wide, so a run of them gives the opening by its width, and two words that meet at
        # ideographs give it by their gap. Body text is told by its size; code keeps its spaces.
        size, run = edition.declared()["body size"], re.compile(f"[{IDEOGRAPHS}]+")
        setting = re.compile(f"[{IDEOGRAPHS}\u3000-\u303f\uff00-\uffef\u201c\u201d\u2018\u2019]+")
        pages = self.pages()
        found = []
        for number, page in enumerate(pages, 1):
            for line in page.findall(".//pdf:line", NS):
                words = [
                    (float(w.get("xMin")), float(w.get("xMax")), w.text or "")
                    if abs(float(w.get("yMax")) - float(w.get("yMin")) - size) < 0.1
                    else (0, 0, "")
                    for w in line.findall("pdf:word", NS)
                ]
                # A word of ideographs and Chinese punctuation is set one em per character, or
                # less where punctuation is compressed, so its width bounds the opening from below.
                opened = [
                    (b - a - size) / (len(t) - 1) - size
                    for a, b, t in words
                    if len(t) > 2 and setting.fullmatch(t) and len(run.findall(t)) > 1
                ]
                opened += [
                    c - b
                    for (_, b, t), (c, _, u) in zip(words, words[1:], strict=False)
                    if run.match(u) and run.match(t[-1:])
                ]
                if opened and max(opened) > edition.declared()["open most"] * size:
                    found.append((number, "".join(w[-1] for w in words)[:24]))
        self.assertEqual(found, [], "lines opened past the declared bound")

    def test_no_page_ends_with_a_lead_in(self):
        # A paragraph that ends with a colon introduces what follows it, so the layout keeps it
        # with that block: no page's last line of text ends with a colon.
        lines, _ = self.layout_lines()
        footer = (
            Counter(
                round(max(top for page, _, _, top in lines if page == n))
                for n in {page for page, _, _, _ in lines}
            ).most_common(1)[0][0]
            - 4
        )
        last = {}
        for page, text, _, top in lines:
            if top < footer and text.strip() and (page not in last or top > last[page][0]):
                last[page] = (top, text.strip())
        self.assertEqual(
            [
                (page, text[-16:])
                for page, (_, text) in sorted(last.items())
                if text.endswith("\uff1a")
            ],
            [],
        )

    def test_split_code_blocks_keep_the_least_part_on_each_page(self):
        # A code block taller than the layout keeps whole may continue on the next page; like a
        # table or a sample box, it then keeps at least the declared least part, in printed lines,
        # on each page. Its lines are found in order, by their first characters since an output
        # line may wrap: from its first line to the foot of its first page, and from the top of
        # the next page to its last line.
        least = round(edition.declared()["split least"] / edition.declared()["line bound"] + 0.5)
        text = self.read("text").split("\f")
        pages = [[normalized(line) for line in page.splitlines()] for page in text]
        bodies = [[i for i, line in enumerate(page) if line] for page in pages]
        thin, parted = [], []
        for raw in self.fact("raws"):
            if not raw["block"]:
                continue
            lines = [normalized(line)[:24] for line in raw["text"].split("\n") if line.strip()]
            start = pages[raw["page"] - 1]
            after = pages[raw["page"]] if raw["page"] < len(pages) else []
            first = next((i for i, printed in enumerate(start) if lines[0] in printed), None)
            if first is None or any(lines[-1] in printed for printed in start[first:]):
                continue
            last = next((i for i, printed in enumerate(after) if lines[-1] in printed), None)
            if last is None:
                continue
            # A last line that wraps continues on the lines below it, set further in.
            raw_after = text[raw["page"]].splitlines() if raw["page"] < len(text) else []
            while (
                last + 1 < len(raw_after)
                and raw_after[last + 1].startswith("  ")
                and not raw_after[last + 1].strip().isdigit()
            ):
                last += 1
            # The foot of a page is its page number; the top of the next is its running head.
            above = len([i for i in bodies[raw["page"] - 1] if i >= first]) - 1
            below = len([i for i in bodies[raw["page"]] if i <= last]) - 1
            if min(above, below) < least:
                thin.append((raw["page"], above, below))
            # A block parts between two commands: the last line on its first page does not end in
            # a continuation, which would leave the rest of that command on the next page.
            commands = [line for line in raw["text"].split("\n") if line.strip()]
            at, foot = first, ""
            for command in commands:
                found = next(
                    (i for i in range(at, len(start)) if normalized(command)[:24] in start[i]), None
                )
                if found is None:
                    break
                at, foot = found + 1, command
            if foot.rstrip().endswith("\\"):
                parted.append((raw["page"], foot.strip()))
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
        # A short table, sample box or card moves to the next page whole, and a tall one continues
        # there; a paragraph that introduces a block moves with it. So the page before one that
        # opens a page is short by no more than the bound the
        # layout declares for a whole block; the check holds no number of its own. A chapter never
        # opens with such a block.
        # A block that continues keeps at least the declared least part on each page: from its
        # start mark to the lowest line of that page, and from the top of the next to its end mark.
        allowed = edition.declared()["whole allowance"]
        top = min(item["y"] for item in self.fact("breaks"))
        opened = {item["page"] for item in self.fact("blocks") if item["y"] - top < 1}
        pages = self.pages()
        ends = {
            number: sorted(float(line.get("yMax")) for line in page.findall(".//pdf:line", NS))
            for number, page in enumerate(pages, 1)
        }
        # The page number is the lowest line of nearly every page, at one height; the body of a
        # page ends with its lowest line above that.
        footer = Counter(round(ys[-1]) for ys in ends.values() if ys).most_common(1)[0][0] - 4
        feet = {
            number: max(end for end in lines if end < footer)
            for number, lines in ends.items()
            if any(end < footer for end in lines)
        }
        bottom = max(feet.values())
        short = {
            page - 1: round(bottom - feet[page - 1])
            for page in opened
            if page - 1 in feet and bottom - feet[page - 1] > allowed
        }
        thin = [
            (start["page"], round(part))
            for start, end in zip(self.fact("block starts"), self.fact("block ends"), strict=True)
            if start["page"] != end["page"]
            for part in (feet[start["page"]] - start["y"], end["y"] - top)
            if part < edition.declared()["split least"]
        ]
        self.assertTrue(opened)
        self.assertEqual(short, {}, "pages left short before a table or a sample box, in pt")
        self.assertEqual(thin, [], "split blocks with a part below the declared least, in pt")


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


def specimen_pages(parts):
    """Compile the parts of a specimen in the edition's layout and return the pages of its PDF.

    Any message of the compiler fails the specimen: a warning says that the layout did not settle or
    that the PDF hides something.
    """
    workspace = ROOT / "build/runtime/work"
    workspace.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="specimen-", dir=workspace) as scratch:
        source, pdf = Path(scratch) / "specimen.typ", Path(scratch) / "specimen.pdf"
        source.write_text(SPECIMEN_PREAMBLE + "\n\n".join(parts) + "\n")
        command = ["typst", "compile", "--root", str(ROOT), str(source), str(pdf)]
        compiled = subprocess.run(command, cwd=ROOT, **QUIET, check=False)
        if compiled.returncode or compiled.stderr:
            raise AssertionError(f"typst compile of the specimen:\n{compiled.stderr}")
        layout = edition.read_pdf("pdftotext", "-bbox-layout", str(pdf), "-").stdout
    return ET.fromstring(layout).findall(".//pdf:page", NS)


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
            "a question without an answer": [QUESTION],
            "an answer without a question": [ANSWER],
            "two answers to one question": [QUESTION, ANSWER, ANSWER],
            "an answer to a heading": ["== 标题 <q-a>", ANSWER],
        }
        for case, parts in unpaired.items():
            with self.subTest(case), self.assertRaises(AssertionError):
                specimen_pages(parts)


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


if __name__ == "__main__":
    unittest.main()
