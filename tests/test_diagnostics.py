"""The page diagnostics on a small built fixture.

The fixture is one three-chapter manuscript built twice (`tests/fixtures/diagnostics`): clean, and with a violation
of each rule the report checks that a fixture can hold. Each case runs the module as a contributor runs it — on a
built PDF, with its own root, manuscript and layout — and reads the lines it prints. See tests/README.md.
"""

import atexit
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from edition import ROOT

FIXTURE = ROOT / "tests/fixtures/diagnostics"
MODULE = ROOT / "publication/diagnostics/page-diagnostics.py"
QUIET = {
    "stdin": subprocess.DEVNULL,
    "capture_output": True,
    "text": True,
    "timeout": 120,
}


def compile_fixture(pdf, seeded):
    subprocess.run(
        check=True,
        args=[
            "typst",
            "compile",
            "--root",
            str(FIXTURE),
            "--input",
            f"seeded={'true' if seeded else 'false'}",
            str(FIXTURE / "book.typ"),
            str(pdf),
        ],
        **QUIET,
    )


def report(command, *arguments, root=FIXTURE, style="layout/style.typ", seeded=False):
    """One report, as the module runs for a contributor."""
    command = [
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
    return subprocess.run(command, check=True, **QUIET).stdout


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
            "total pages 3\n"
            "1\t第一章 甲\t1\t1\t1\t3\n"
            "2\t第二章 乙\t2\t2\t1\t2\n"
            "3\t第三章 丙\t3\t3\t1\t2\n",
        )

    def test_a_baseline_names_only_the_changed_row(self):
        baseline = Path(self.folder.name) / "changed.tsv"
        baseline.write_text(
            "1\t第一章 甲\t1\t1\t1\t3\n2\t第二章 乙\t2\t2\t1\t2\n3\t第三章 丙\t3\t3\t2\t2\n",
            encoding="utf-8",
        )
        self.assertEqual(
            report("ledger", self.clean, "--baseline", baseline),
            "total pages 3\n  row 3 第三章 丙: pages 2 -> 1, last-page lines 2 -> 2 (p. 3-3)\n",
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
            "thin: [] least 3\n"
            "split blocks: [] least 48 pt\n"
            "short pages (free lines): {} allowed 32 pt\n",
        )

    def test_each_rule_names_its_page(self):
        output = report("check", self.seeded, seeded=True)
        self.assertIn("alone: [(2, '中。')]", output)
        self.assertRegex(output, r"(?m)^thin: \[\(4, ")
        self.assertRegex(output, r"(?m)^split blocks: \[\(6, ")
        self.assertRegex(output, r"(?m)^short pages \(free lines\): \{8: ")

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
