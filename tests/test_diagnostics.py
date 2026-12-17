"""The page diagnostics on a small built fixture.

The fixture is one three-chapter manuscript built twice (`tests/fixtures/diagnostics`): clean, and
with a violation of each rule the report checks that a fixture can hold. Each case runs the
module as a contributor runs it — on a built PDF, with its own root, manuscript and layout — and
reads the lines it prints. The fixture is set in the supply's body face alone, found through
`TYPST_FONT_PATHS` with system fonts ignored, so its layout does not depend on the host.
See tests/README.md.
"""

import atexit
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from xml.etree import ElementTree

from edition import ROOT

from publication.diagnostics import page_diagnostics

FIXTURE = ROOT / "tests/fixtures/diagnostics"
MODULE = ROOT / "publication/diagnostics/page_diagnostics.py"
QUIET = {
    "stdin": subprocess.DEVNULL,
    "capture_output": True,
    "text": True,
    "timeout": 120,
    "env": {**os.environ, "TYPST_IGNORE_SYSTEM_FONTS": "true"},
}


def compile_fixture(pdf, seeded):
    """One build of the fixture on one thread; a warning (a face not found) fails it."""
    built = subprocess.run(
        check=True,
        args=[
            "typst",
            "compile",
            "--jobs",
            "1",
            "--root",
            str(FIXTURE),
            "--input",
            f"seeded={'true' if seeded else 'false'}",
            str(FIXTURE / "book.typ"),
            str(pdf),
        ],
        **QUIET,
    )
    if "warning:" in built.stderr:
        raise AssertionError(f"the fixture built with a warning:\n{built.stderr}")


def command_line(command, arguments, root, style, seeded):
    """The module's own command line, as a contributor runs it."""
    return [
        sys.executable,
        "-I",
        str(MODULE),
        command,
        *map(str, arguments),
        "--root",
        str(root),
        "--main",
        "book.typ",
        "--style",
        style,
        "--input",
        f"seeded={'true' if seeded else 'false'}",
    ]


def report(command, *arguments, root=FIXTURE, style="layout/style.typ", seeded=False):
    """One report, as the module runs for a contributor."""
    return subprocess.run(
        command_line(command, arguments, root, style, seeded), check=True, **QUIET
    ).stdout


def fails(command, *arguments, root=FIXTURE, style="layout/style.typ", seeded=False):
    """One report that must fail, as the module runs for a contributor: its status and stderr."""
    built = subprocess.run(
        command_line(command, arguments, root, style, seeded), check=False, **QUIET
    )
    return built.returncode, built.stderr


class PageDiagnostics(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        workspace = ROOT / "build/runtime/work"
        workspace.mkdir(parents=True, exist_ok=True)
        cls.folder = tempfile.TemporaryDirectory(prefix="diagnostics-", dir=workspace)
        atexit.register(cls.folder.cleanup)
        cls.clean = Path(cls.folder.name) / "clean.pdf"
        cls.seeded = Path(cls.folder.name) / "seeded.pdf"
        compile_fixture(cls.clean, seeded=False)
        compile_fixture(cls.seeded, seeded=True)
        cls.ledger = Path(cls.folder.name) / "clean.tsv"
        cls.ledger.write_text(report("ledger", cls.clean), encoding="utf-8")

    def test_one_row_per_chapter(self):
        self.assertEqual(
            report("ledger", self.clean),
            # Page 4 stands outside every chapter, so chapter 3 ends on page 3.
            "total pages 4\n"
            "1\t第一章 甲\t1\t1\t1\t3\n"
            "2\t第二章 乙\t2\t2\t1\t2\n"
            "3\t第三章 丙\t3\t3\t1\t2\n",
        )

    def test_a_baseline_names_only_the_changed_row(self):
        baseline = Path(self.folder.name) / "changed.tsv"
        baseline.write_text(
            "\n".join(
                ("1\t第一章 甲\t1\t1\t1\t3", "2\t第二章 乙\t2\t2\t1\t2", "3\t第三章 丙\t3\t3\t2\t2")
            )
            + "\n",
            encoding="utf-8",
        )
        self.assertEqual(
            report("ledger", self.clean, "--baseline", baseline),
            "total pages 4\n  row 3 第三章 丙: pages 2 -> 1, last-page lines 2 -> 2 (p. 3-3)\n",
        )

    def test_free_lines_and_a_paragraph_tail(self):
        slack = report("slack", self.clean, self.ledger)
        self.assertIn("ch#1\tp.1-1\tfree 0.0 lines\tlast line: 正文。", slack)
        self.assertIn("ch#2\tp.2-2\tfree 0.8 lines", slack)
        self.assertRegex(slack, r"body line 16\.0 pt; text bottom \d+\.\d")
        tails = report("tails", self.seeded, 2, 2, seeded=True)
        self.assertRegex(tails, r"(?m)^p\.2: \d+ lines, free ")
        self.assertRegex(
            tails,
            r"(?m)^ {4}2 chars ends a paragraph of \d+ lines: …前一行文字。 / 中。$",
        )

    def test_a_clean_fixture_reports_no_finding(self):
        self.assertEqual(
            report("check", self.clean),
            "alone: []\n"
            "opened: []\n"
            "thin: [] parted: [] least 3\n"
            "split blocks: [] least 48 pt\n"
            "short pages (free lines): {} allowed 32 pt\n",
        )

    def test_all_prints_the_ledger_before_the_five_rules(self):
        together = report("all", self.clean)
        self.assertEqual(together, report("ledger", self.clean) + report("check", self.clean))
        self.assertTrue(together.startswith("total pages 4\n"))

    def test_each_rule_names_its_page(self):
        output = report("check", self.seeded, seeded=True)
        self.assertIn("alone: [(2, '中。')]", output)
        self.assertRegex(output, r"(?m)^thin: \[\(4, ")
        self.assertRegex(output, r"(?m)^split blocks: \[\(6, ")
        self.assertRegex(output, r"(?m)^short pages \(free lines\): \{8: ")

    def test_every_length_is_read_from_the_layout(self):
        root = Path(self.folder.name) / "lengths"
        shutil.copytree(FIXTURE, root)
        style = root / "layout/style.typ"
        text = style.read_text(encoding="utf-8")
        for old, new in (
            ("#let body-line = 16pt", "#let body-line = 15pt"),
            ("#let space = 4pt", "#let space = 11pt"),
            ("#let whole-allowance = 2 * body-line", "#let whole-allowance = 1 * body-line"),
            ('#let closing-marks = "。', '#let closing-marks = "'),
        ):
            self.assertIn(old, text)
            text = text.replace(old, new)
        style.write_text(text, encoding="utf-8")
        ledger = report("ledger", self.clean, root=root)
        ledger_file = Path(self.folder.name) / "lengths.tsv"
        ledger_file.write_text(ledger, encoding="utf-8")
        self.assertRegex(report("slack", self.clean, ledger_file, root=root), r"body line 15\.0 pt")
        output = report("check", self.seeded, root=root, seeded=True)
        # split-least is 3 body lines, 45 pt; the bound is 15 + 11 pt, so the least part is 2 lines.
        self.assertRegex(output, r"(?m)^thin: .* least 2$")
        self.assertRegex(output, r"(?m)^split blocks: .* least 45 pt$")
        self.assertRegex(output, r"(?m)^short pages \(free lines\): .* allowed 15 pt$")
        # Without 。 among the closing marks, the seeded 中。 is no longer a closing mark alone.
        self.assertIn("alone: []", output)

    def test_a_malformed_row_is_refused_by_name(self):
        broken = Path(self.folder.name) / "broken.tsv"
        broken.write_text("1\t第一章 甲\t1\tone\t1\t3\n", encoding="utf-8")
        for arguments in (
            ("ledger", self.clean, "--baseline", broken),
            ("slack", self.clean, broken),
        ):
            status, stderr = fails(*arguments)
            self.assertNotEqual(status, 0)
            self.assertIn(f"page_diagnostics: {broken} line 1 is not a ledger row", stderr)

    def test_a_baseline_whose_row_names_another_chapter_is_refused(self):
        moved = Path(self.folder.name) / "moved.tsv"
        moved.write_text("1\t第一章 甲\t1\t1\t1\t3\n2\t第三章 丙\t2\t2\t1\t2\n", encoding="utf-8")
        status, stderr = fails("ledger", self.clean, "--baseline", moved)
        self.assertNotEqual(status, 0)
        self.assertIn(f"page_diagnostics: {moved} row 2 is 第三章 丙", stderr)

    def test_a_ledger_missing_a_chapter_numbers_by_the_book(self):
        missing = Path(self.folder.name) / "missing.tsv"
        missing.write_text("1\t第一章 甲\t1\t1\t1\t3\n3\t第三章 丙\t3\t3\t1\t2\n", encoding="utf-8")
        slack = report("slack", self.clean, missing)
        self.assertIn("ch#1\tp.1-1\tfree 0.0 lines", slack)
        self.assertIn("ch#3\tp.3-3\tfree ", slack)
        self.assertNotIn("ch#2", slack)

    def test_a_global_option_works_before_and_after_the_command(self):
        before = subprocess.run(
            [
                sys.executable,
                "-I",
                str(MODULE),
                "--root",
                str(FIXTURE),
                "--main",
                "book.typ",
                "--style",
                "layout/style.typ",
                "--input",
                "seeded=false",
                "ledger",
                str(self.clean),
            ],
            check=True,
            **QUIET,
        ).stdout
        self.assertEqual(before, report("ledger", self.clean))

    def test_one_invocation_reads_the_page_boxes_once(self):
        folder = Path(self.folder.name) / "boxes"
        folder.mkdir()
        log = folder / "calls.txt"
        wrapper = folder / "pdftotext"
        wrapper.write_text(
            f'#!/bin/sh\necho "$@" >> "{log}"\nexec "{shutil.which("pdftotext")}" "$@"\n',
            encoding="utf-8",
        )
        wrapper.chmod(0o755)
        output = subprocess.run(
            command_line("all", (self.clean,), FIXTURE, "layout/style.typ", False),
            check=True,
            **{**QUIET, "env": {**QUIET["env"], "PATH": f"{folder}:{QUIET['env']['PATH']}"}},
        ).stdout
        self.assertEqual(output, report("all", self.clean))
        calls = log.read_text(encoding="utf-8").splitlines()
        self.assertEqual(len([call for call in calls if "-bbox-layout" in call]), 1)

    def test_a_rule_reads_its_number_from_the_layout(self):
        root = Path(self.folder.name) / "declared"
        shutil.copytree(FIXTURE, root)
        style = root / "layout/style.typ"
        style.write_text(
            style.read_text(encoding="utf-8").replace(
                "#let split-least = 3 * body-line", "#let split-least = 0pt"
            ),
            encoding="utf-8",
        )
        output = report("check", self.seeded, root=root, seeded=True)
        self.assertIn("split blocks: [] least 0 pt", output)


class SharedRules(unittest.TestCase):
    """The shared rules refuse by name a page they cannot measure, as the report did before them."""

    FACTS = {
        "breaks": [{"page": 1, "y": 20.0}],
        "blocks": [{"page": 2, "y": 20.0}],
        "block starts": [{"page": 1, "y": 120.0}],
        "block ends": [{"page": 2, "y": 60.0}],
    }
    DECLARED = {"split least": 45.0, "whole allowance": 32.0}

    def test_a_split_block_from_a_page_without_a_body_line_is_refused(self):
        with self.assertRaisesRegex(SystemExit, "page 1 has no body line"):
            page_diagnostics.split_blocks(self.FACTS, {2: 180.0}, self.DECLARED)

    def test_a_character_alone_under_a_hanging_opening_mark_is_found(self):
        # A cell wrapped to （共 / 读）: the line above starts with an opening mark, which hangs its
        # blank half past the cell's edge, as page 180 of the 1.0.1 edition set it.
        declared = {
            "line bound": 20.0,
            "body size": 9.5,
            "closing marks": "，。）",
            "opening marks": "（“",
        }
        lines = [(1, "（共", 147.38, 100.0), (1, "读）", 152.13, 114.0)]
        self.assertEqual(page_diagnostics.alone(lines, declared), [(1, "读）")])
        # A line above that starts with a character at that place is another column, not the cell.
        lines = [(1, "共同", 147.38, 100.0), (1, "读）", 152.13, 114.0)]
        self.assertEqual(page_diagnostics.alone(lines, declared), [])

    def test_a_word_of_ideographs_alone_is_measured(self):
        # A word set between two inline commands holds ideographs alone, as 一行写明 on page 114 of
        # the 8f501c3 build did; set 1.06 em a character, it opens past a bound of 0.05 em.
        declared = {"body size": 10.0, "open most": 0.05}

        def page(word, width):
            return ElementTree.fromstring(
                '<page xmlns="http://www.w3.org/1999/xhtml"><line><word xMin="0" '
                f'xMax="{width}" yMin="0" yMax="10">{word}</word></line></page>'
            )

        self.assertEqual(
            page_diagnostics.opened([page("一行写明", 41.8)], declared), [(1, "一行写明")]
        )
        self.assertEqual(page_diagnostics.opened([page("一行写明", 40.0)], declared), [])
        # A word holding marks is measured by its ideographs, one run of them included.
        self.assertEqual(
            page_diagnostics.opened([page("，第三次有了产出", 84.2)], declared),
            [(1, "，第三次有了产出")],
        )
        # Two ideographs are measured too: their count alone gives the denominator.
        self.assertEqual(page_diagnostics.opened([page("共同", 21.2)], declared), [(1, "共同")])
        self.assertEqual(page_diagnostics.opened([page("共同", 20.4)], declared), [])
        # One ideograph with marks is not measured; ideographs in two runs are.
        self.assertEqual(page_diagnostics.opened([page("，一。", 60.0)], declared), [])
        self.assertEqual(page_diagnostics.opened([page("甲、乙", 32.0)], declared), [(1, "甲、乙")])

    def test_a_heredoc_split_with_its_last_line_alone_is_found(self):
        # A heredoc names its closing word on its first line too; split seven lines and one, the
        # one is still found on the next page, and a whole one is not reported. The printed page
        # sets a blank line between the code's lines.
        def page(number, *lines):
            return "\n".join(["Head", *(part for line in lines for part in (line, "")), "", number])

        lines = ["cat > a.sh <<'EOF'", *(f"line {number}" for number in range(2, 8)), "EOF"]
        raws = [{"block": True, "page": 1, "text": "\n".join(lines)}]
        declared = {"split least": 45.0, "line bound": 20.0}
        split = [page("1", *lines[:7]), page("2", "EOF")]
        whole = [page("1", *lines), page("2", "after")]
        self.assertEqual(page_diagnostics.split_code(raws, split, declared), ([(1, 7, 1)], []))
        self.assertEqual(page_diagnostics.split_code(raws, whole, declared), ([], []))

    def test_a_split_block_whose_last_line_shares_its_start_with_another_is_found(self):
        # The seventh line and the last agree in their first 24 characters; the last is still
        # looked for only after the lines before it, in a split block and in a whole one.
        def page(number, *lines):
            return "\n".join(["Head", *(part for line in lines for part in (line, "")), "", number])

        shared = 'result = frame.groupby("weekday")'
        steps = [f"step {number}" for number in range(2, 7)]
        lines = ["#!/bin/sh", *steps, shared, shared + ".mean()"]
        raws = [{"block": True, "page": 1, "text": "\n".join(lines)}]
        declared = {"split least": 45.0, "line bound": 20.0}
        split = [page("1", *lines[:7]), page("2", lines[7])]
        whole = [page("1", *lines), page("2", "after")]
        # Two lines on the next page share their first 24 characters; the later one is the last.
        deep = [page("1", *lines[:6]), page("2", *lines[6:])]
        self.assertEqual(page_diagnostics.split_code(raws, split, declared), ([(1, 7, 1)], []))
        self.assertEqual(page_diagnostics.split_code(raws, whole, declared), ([], []))
        self.assertEqual(page_diagnostics.split_code(raws, deep, declared), ([(1, 6, 2)], []))

    def test_a_split_heredoc_is_counted_through_its_continuation_page(self):
        # The next page begins with a line holding the closing word; the block's own last line is
        # found in order among the lines after it, so the 4/4 split is not called thin.
        def page(number, *lines):
            return "\n".join(["Head", *(part for line in lines for part in (line, "")), "", number])

        lines = [
            "cat > a.sh <<'EOF'",
            "line 2",
            "line 3",
            "line 4",
            "echo EOF",
            "step 6",
            "step 7",
            "EOF",
        ]
        raws = [{"block": True, "page": 1, "text": "\n".join(lines)}]
        declared = {"split least": 45.0, "line bound": 20.0}
        split = [page("1", *lines[:4]), page("2", *lines[4:])]
        self.assertEqual(page_diagnostics.split_code(raws, split, declared), ([], []))

    def test_the_page_number_is_not_a_block_line(self):
        # The block's last output line is 1 alone on the next page; the first page's footer 1 is
        # not that line, and the split, three lines and one, is reported.
        def page(number, *lines):
            return "\n".join(["Head", *(part for line in lines for part in (line, "")), "", number])

        lines = ["print(total)", "step 2", "step 3", "1"]
        raws = [{"block": True, "page": 1, "text": "\n".join(lines)}]
        declared = {"split least": 45.0, "line bound": 20.0}
        split = [page("1", *lines[:3]), page("2", lines[3])]
        self.assertEqual(page_diagnostics.split_code(raws, split, declared), ([(1, 3, 1)], []))

    def test_a_block_line_is_not_found_in_a_sentence_above_it(self):
        # A sentence above the block names its first command; the block's lines are matched where
        # the printed line starts them, so the thin 2/4 split is still found.
        def page(number, *lines):
            return "\n".join(["Head", *(part for line in lines for part in (line, "")), "", number])

        block = ["ollama list", *(f"line {number}" for number in range(2, 7))]
        raws = [{"block": True, "page": 1, "text": "\n".join(block)}]
        declared = {"split least": 45.0, "line bound": 20.0}
        split = [page("1", "运行 ollama list 查看模型。", *block[:2]), page("2", *block[2:])]
        self.assertEqual(page_diagnostics.split_code(raws, split, declared), ([(1, 2, 4)], []))

    def test_a_block_line_is_not_found_in_an_earlier_block_sharing_its_start(self):
        # Two blocks open with the same command, alike in their first 24 characters; the second
        # block's first line is its own, so its thin 2/4 split is still found.
        def page(number, *lines):
            return "\n".join(["Head", *(part for line in lines for part in (line, "")), "", number])

        first = ["python3 model_ruler.py --local --out a.json", "line 2"]
        second = [
            "python3 model_ruler.py --local --out b.json",
            *(f"line {n}" for n in range(2, 7)),
        ]
        raws = [
            {"block": True, "page": 1, "text": "\n".join(first)},
            {"block": True, "page": 1, "text": "\n".join(second)},
        ]
        declared = {"split least": 45.0, "line bound": 20.0}
        split = [page("1", *first, *second[:2]), page("2", *second[2:])]
        self.assertEqual(page_diagnostics.split_code(raws, split, declared), ([(1, 2, 4)], []))

    def test_a_block_is_not_anchored_to_an_earlier_block_opening_with_its_prefix(self):
        # The block above holds one line that is the start of the next block's first line; the
        # next block starts after that line, so its thin 2/4 split is still found.
        def page(number, *lines):
            return "\n".join(["Head", *(part for line in lines for part in (line, "")), "", number])

        first = ["ollama list"]
        second = ["ollama list --verbose", *(f"line {n}" for n in range(2, 7))]
        raws = [
            {"block": True, "page": 1, "text": "\n".join(first)},
            {"block": True, "page": 1, "text": "\n".join(second)},
        ]
        declared = {"split least": 45.0, "line bound": 20.0}
        split = [page("1", *first, *second[:2]), page("2", *second[2:])]
        self.assertEqual(page_diagnostics.split_code(raws, split, declared), ([(1, 2, 4)], []))

    def test_a_block_sharing_its_first_line_with_an_earlier_block_is_found(self):
        # Two blocks open with the same line; the second block starts after the first one ends,
        # so its thin 2/4 split is still found.
        def page(number, *lines):
            return "\n".join(["Head", *(part for line in lines for part in (line, "")), "", number])

        first = ["def export_rows(rows):", "    return rows"]
        second = ["def export_rows(rows):", *(f"    line {n}" for n in range(2, 7))]
        raws = [
            {"block": True, "page": 1, "text": "\n".join(first)},
            {"block": True, "page": 1, "text": "\n".join(second)},
        ]
        declared = {"split least": 45.0, "line bound": 20.0}
        split = [page("1", *first, *second[:2]), page("2", *second[2:])]
        self.assertEqual(page_diagnostics.split_code(raws, split, declared), ([(1, 2, 4)], []))

    def test_a_command_wrapped_inside_its_first_page_is_found_parted(self):
        # The printed page wraps the command before 24 characters; the wrapped line still ends in
        # a continuation and the rest of the command is on the next page.
        def page(number, *lines):
            return "\n".join(["Head", *(part for line in lines for part in (line, "")), "", number])

        lines = ["echo one two three four five six \\", "echo next"]
        raws = [{"block": True, "page": 1, "text": "\n".join(lines)}]
        declared = {"split least": 45.0, "line bound": 20.0}
        split = [page("1", "echo one two", "three four five six \\"), page("2", "echo next")]
        whole = [
            page("1", "echo one two", "three four five six \\", "echo next"),
            page("2", "after"),
        ]
        self.assertEqual(
            page_diagnostics.split_code(raws, split, declared),
            ([(1, 2, 1)], [(1, "echo one two three four five six \\")]),
        )
        self.assertEqual(page_diagnostics.split_code(raws, whole, declared), ([], []))

    def test_a_parted_command_is_not_hidden_by_the_page_number(self):
        # The first page's footer reads 1 as the block's next line does; the command scan stops at
        # the first page's body and reports the line that ends in a continuation.
        def page(number, *lines):
            return "\n".join(["Head", *(part for line in lines for part in (line, "")), "", number])

        lines = ["echo a", "echo b", "echo one \\", "1", "echo c", "echo d", "echo e"]
        raws = [{"block": True, "page": 1, "text": "\n".join(lines)}]
        declared = {"split least": 45.0, "line bound": 20.0}
        split = [page("1", *lines[:3]), page("2", *lines[3:])]
        self.assertEqual(
            page_diagnostics.split_code(raws, split, declared), ([], [(1, "echo one \\")])
        )

    def test_a_page_without_a_page_number_keeps_its_last_body_line(self):
        # The first page has no printed page number; its last line is a body line, so a block
        # whole on it is not reported split.
        lines = ["line1", "line2", "line3", "line4"]
        raws = [{"block": True, "page": 1, "text": "\n".join(lines)}]
        declared = {"split least": 45.0, "line bound": 20.0}
        pages = ["\n".join(["Head", *lines]), "\n".join(["Head", "line4", "other", "2"])]
        self.assertEqual(page_diagnostics.split_code(raws, pages, declared), ([], []))

    def test_a_document_without_a_body_line_is_refused(self):
        with self.assertRaisesRegex(SystemExit, "no page has a body line"):
            page_diagnostics.short_pages(self.FACTS, {}, self.DECLARED)
