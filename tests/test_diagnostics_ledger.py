"""The page diagnostics' ledger reading and argument edge cases.

A ledger file read poorly or written as a comparison, `slack` measuring only the chapters it is
given, and `--help` after the terminator naming a PDF. The fixture setup is in
test_diagnostics.PageDiagnostics.
"""

import json
import subprocess
import sys
import unittest
from pathlib import Path

from test_diagnostics import (
    FIXTURE,
    MODULE,
    QUIET,
    PageDiagnostics,
    blank_pdf,
    command_line,
    fails,
    ran,
    report,
)


class LedgerEdges(PageDiagnostics):
    def test_a_ledger_file_that_repeats_a_row_number_is_refused(self):
        repeated = Path(self.folder.name) / "repeated.tsv"
        repeated.write_text(
            "1\t第一章 甲\t1\t1\t1\t3\n01\t第一章 甲\t1\t1\t1\t3\n", encoding="utf-8"
        )
        arguments = [
            *command_line("slack", (self.clean, repeated), FIXTURE, "layout/style.typ", False),
            "--json",
        ]
        built = subprocess.run(arguments, check=False, **QUIET)
        self.assertEqual(built.returncode, 2, built.stderr)
        document = json.loads(built.stdout)
        self.assertEqual(document["problem"]["title"], "a ledger file repeats a row number")
        self.assertIn(f"{repeated} line 2 is chapter 1 again", document["problem"]["evidence"])
        self.assertEqual(built.stderr, "")

    def test_zero_padded_and_fullwidth_row_numbers_match_by_value(self):
        baseline = Path(self.folder.name) / "widths.tsv"
        baseline.write_text(
            "01\t第一章 甲\t1\t1\t1\t3\n２\t第二章 乙\t2\t2\t1\t2\n", encoding="utf-8"
        )
        arguments = [
            *command_line(
                "ledger", (self.clean, "--baseline", baseline), FIXTURE, "layout/style.typ", False
            ),
            "--json",
        ]
        built = ran(arguments)
        document = json.loads(built.stdout)
        self.assertIs(document["ok"], True)
        self.assertEqual(document["changed"], [])

    def test_a_ledger_file_that_is_not_utf8_is_a_json_refusal(self):
        binary = Path(self.folder.name) / "binary.tsv"
        binary.write_bytes(b"\xff\xfe\n")
        arguments = [
            *command_line("slack", (self.clean, binary), FIXTURE, "layout/style.typ", False),
            "--json",
        ]
        built = subprocess.run(arguments, check=False, **QUIET)
        self.assertEqual(built.returncode, 2, built.stderr)
        document = json.loads(built.stdout)
        self.assertEqual(document["problem"]["title"], "a ledger file cannot be read")
        self.assertIn(str(binary), document["problem"]["evidence"])
        self.assertEqual(built.stderr, "")

    def test_a_comparison_frame_refusal_explains_the_missing_measurements(self):
        before = Path(self.folder.name) / "before-slack.tsv"
        before.write_text("1\t第一章 甲\t1\t1\t1\t3\n3\t第三章 丙\t4\t4\t2\t2\n")
        comparison = Path(self.folder.name) / "comparison-slack.tsv"
        comparison.write_text(report("ledger", self.clean, "--baseline", before))
        arguments = [
            *command_line("slack", (self.clean, comparison), FIXTURE, "layout/style.typ", False),
            "--json",
        ]
        built = subprocess.run(arguments, check=False, **QUIET)
        self.assertEqual(built.returncode, 2, built.stderr)
        document = json.loads(built.stdout)
        self.assertEqual(
            document["problem"]["title"], "a ledger file is a comparison, not a ledger"
        )
        self.assertIn("no measurements for those chapters", document["problem"]["impact"])
        self.assertIn("save the full ledger without --baseline", document["problem"]["fix"])

    def test_slack_selects_chapters_without_measuring_the_others(self):
        pdf = blank_pdf(Path(self.folder.name) / "blank-selected.pdf")
        ledger = Path(self.folder.name) / "blank-selected.tsv"
        ledger.write_text("1\t第一章\t1\t1\t1\t2\n2\t第二章\t1\t2\t2\t2\n")
        selected = ran(
            command_line("slack", (pdf, ledger, "1"), FIXTURE, "layout/style.typ", False)
        ).stdout
        chapter_lines = [line for line in selected.splitlines() if line.lstrip().startswith("ch#")]
        self.assertEqual(chapter_lines, ["  ch#1\tp.1-1\tfree 0.0 lines\tlast line: Helloworld"])
        status, stderr = fails("slack", pdf, ledger)
        self.assertEqual(status, 2, stderr)
        self.assertIn("page 2 has no body line", stderr)

    def test_help_after_the_terminator_names_the_pdf(self):
        folder = Path(self.folder.name) / "literal-help"
        folder.mkdir()
        (folder / "--help").write_bytes(self.clean.read_bytes())
        arguments = [
            sys.executable,
            "-I",
            str(MODULE),
            "--json",
            "ledger",
            "--root",
            str(FIXTURE),
            "--main",
            "book.typ",
            "--style",
            "layout/style.typ",
            "--input",
            "seeded=false",
            "--",
            "--help",
        ]
        built = ran(arguments, cwd=folder)
        document = json.loads(built.stdout)
        self.assertIs(document["ok"], True)
        self.assertEqual(document["total_pages"], 5)


if __name__ == "__main__":
    unittest.main()
