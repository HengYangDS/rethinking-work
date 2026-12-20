"""Check how the built edition is set: lines, paragraphs, tables, sample boxes and code."""

import re
import tempfile
import unittest

import edition
from edition import NS, ROOT
from test_layout_helpers import specimen_compilation, specimen_pages

from publication.diagnostics import layout_rules


class EditionLayout(edition.Edition):
    def test_layout_rules_hold(self):
        # The rules live once, in layout_rules.py, and the page report applies the same table to a
        # PDF already built. Each rule's failure message names what it holds.
        package = edition.layout()
        for rule, findings in layout_rules.run_rules(package):
            with self.subTest(rule=rule.name):
                if rule.measured is not None:
                    self.assertTrue(rule.measured(package), f"{rule.name} measures nothing")
                self.assertEqual(findings, rule.clear, rule.failure)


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
        # 第 2～3 周 is one piece, and so are 5～6 周, 7 周 and 45 秒: in columns of every width
        # around the reading-paths table's, each stands whole on one line, once per column.
        text = (
            "再共读四周（合计九周）：第 1 周共读第一部，第 2～3 周共读第五部，第 4 周组内做练四；"
            "另用 5～6 周补读，再用 7 周复习，每次运行 45 秒"
        )
        parts = [f"#block(width: {width}pt)[{text}]" for width in range(80, 262, 6)]
        lines = [
            "".join(word.text or "" for word in line.findall("pdf:word", NS))
            for page in specimen_pages(parts)
            for line in page.findall(".//pdf:line", NS)
        ]
        for expression in ("第1周", "第2～3周", "第4周", "5～6周", "7周", "45秒"):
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
