"""The page diagnostics on a small built fixture.

The fixture is one three-chapter manuscript built twice (`tests/fixtures/diagnostics`): clean, and
with a violation of each rule the report checks. Each case runs the
module as a contributor runs it — on a built PDF, with its own root, manuscript and layout — and
reads the lines it prints. The fixture is set in the supply's body face alone, found through
`TYPST_FONT_PATHS` with system fonts ignored, so its layout does not depend on the host.
See tests/README.md.
"""

import atexit
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from edition import ROOT

FIXTURE = ROOT / "tests/fixtures/diagnostics"
MODULE = ROOT / "publication/diagnostics/page_diagnostics.py"
QUIET = {
    "stdin": subprocess.DEVNULL,
    "capture_output": True,
    "text": True,
    "timeout": 120,
    "env": {**os.environ, "TYPST_IGNORE_SYSTEM_FONTS": "true"},
}


def ran(arguments, **options):
    """A run that must succeed: its result, or a failure that carries what it wrote."""
    built = subprocess.run(arguments, check=False, **(QUIET | options))
    if built.returncode != 0:
        raise AssertionError(
            f"exit {built.returncode}: {built.stderr.strip() or built.stdout.strip()}"
        )
    return built


def compile_fixture(pdf, seeded, root=FIXTURE):
    """One build of the fixture on one thread; a warning (a face not found) fails it."""
    built = ran(
        [
            "typst",
            "compile",
            "--jobs",
            "1",
            "--root",
            str(root),
            "--input",
            f"seeded={'true' if seeded else 'false'}",
            str(root / "book.typ"),
            str(pdf),
        ]
    )
    if "warning:" in built.stderr:
        raise AssertionError(f"the fixture built with a warning:\n{built.stderr}")


def blank_pdf(path):
    """A two-page PDF: text on page 1 and an empty page 2, written without a typesetter."""
    content = b"BT /F1 12 Tf 40 330 Td (head) Tj 0 -30 Td (Hello world) Tj ET\n"
    objects = [
        b"<< /Type /Catalog /Pages 2 0 R >>",
        b"<< /Type /Pages /Kids [3 0 R 5 0 R] /Count 2 >>",
        b"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 300 400] /Contents 4 0 R"
        b" /Resources << /Font << /F1 6 0 R >> >> >>",
        b"<< /Length " + str(len(content)).encode() + b" >>\nstream\n" + content + b"endstream",
        b"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 300 400] >>",
        b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>",
    ]
    data = bytearray(b"%PDF-1.4\n")
    offsets = []
    for number, body in enumerate(objects, 1):
        offsets.append(len(data))
        data += f"{number} 0 obj\n".encode() + body + b"\nendobj\n"
    xref = len(data)
    data += f"xref\n0 {len(objects) + 1}\n".encode() + b"0000000000 65535 f \n"
    data += b"".join(f"{offset:010d} 00000 n \n".encode() for offset in offsets)
    data += (
        f"trailer\n<< /Size {len(objects) + 1} /Root 1 0 R >>\nstartxref\n{xref}\n%%EOF\n".encode()
    )
    Path(path).write_bytes(bytes(data))
    return Path(path)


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
    return ran(command_line(command, arguments, root, style, seeded)).stdout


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


class PageReports(PageDiagnostics):
    def test_one_row_per_chapter(self):
        self.assertEqual(
            report("ledger", self.clean),
            # Pages 3 and 5 stand outside every chapter: a part page and the colophon.
            "page_diagnostics.py ledger: ok\n"
            "total_pages: 5\n"
            "rows:\n"
            "  1\t第一章 甲\t1\t1\t1\t3\n"
            "  2\t第二章 乙\t2\t2\t1\t2\n"
            "  3\t第三章 丙\t4\t4\t1\t2\n",
        )

    def test_a_baseline_names_only_the_changed_row(self):
        baseline = Path(self.folder.name) / "changed.tsv"
        baseline.write_text(
            "\n".join(
                ("1\t第一章 甲\t1\t1\t1\t3", "2\t第二章 乙\t2\t2\t1\t2", "3\t第三章 丙\t4\t4\t2\t2")
            )
            + "\n",
            encoding="utf-8",
        )
        self.assertEqual(
            report("ledger", self.clean, "--baseline", baseline),
            "page_diagnostics.py ledger: ok\n"
            "total_pages: 5\n"
            "changed:\n"
            "  row 3 第三章 丙: pages 2 -> 1, last-page lines 2 -> 2 (p. 4-4)\n",
        )

    def test_free_lines_and_a_paragraph_tail(self):
        slack = report("slack", self.clean, self.ledger)
        self.assertIn("  ch#1\tp.1-1\tfree 0.0 lines\tlast line: 正文。", slack)
        self.assertIn("  ch#2\tp.2-2\tfree 1.0 lines", slack)
        self.assertRegex(slack, r"body_line: +16\.0\n")
        self.assertRegex(slack, r"text_bottom: +\d+\.\d\n")
        tails = report("tails", self.seeded, 2, 2, seeded=True)
        self.assertRegex(tails, r"(?m)^  p\.2: \d+ lines, free ")
        self.assertRegex(
            tails,
            r"(?m)^ {4}2 chars ends a paragraph of 2 lines: …前一行文字。 / 中。$",
        )

    def test_a_clean_fixture_reports_no_finding(self):
        self.assertEqual(
            report("check", self.clean),
            "page_diagnostics.py check: ok\n"
            "rules:\n"
            "  alone: []\n"
            "  opened: []\n"
            "  split code: thin: [] parted: [] least 3\n"
            "  split blocks: [] least 48 pt\n"
            "  short pages (free lines): {} allowed 32 pt\n"
            "  code lines whole: []\n"
            "  lead-in: []\n"
            "  figure section: []\n"
            "  figure centre: []\n"
            "  closing mark: []\n"
            "  paragraph starts: []\n"
            "  table align: []\n",
        )

    def test_all_prints_the_ledger_before_the_rules(self):
        together = report("all", self.clean)
        self.assertEqual(
            together,
            "page_diagnostics.py all: ok\n"
            + "total_pages: 5\n"
            + "rows:\n"
            + "\n".join(report("ledger", self.clean).splitlines()[3:])
            + "\nrules:\n"
            + "\n".join(report("check", self.clean).splitlines()[2:])
            + "\n",
        )
        self.assertTrue(together.startswith("page_diagnostics.py all: ok\ntotal_pages: 5\n"))

    def test_each_rule_names_its_page(self):
        output = report("check", self.seeded, seeded=True)
        self.assertIn("  alone: [(2, '中。'), (11, '中。')]", output)
        self.assertIn("  opened: [(1, '甲甲乙乙')]", output)
        self.assertRegex(output, r"(?m)^  split code: thin: \[\(5, ")
        self.assertRegex(output, r"(?m)^  split blocks: \[\(7, ")
        self.assertRegex(output, r"(?m)^  short pages \(free lines\): \{9: ")

    def test_a_comparison_saved_as_a_baseline_is_refused(self):
        before = Path(self.folder.name) / "before.tsv"
        before.write_text("1\t第一章 甲\t1\t1\t1\t3\n3\t第三章 丙\t4\t4\t2\t2\n")
        comparison = Path(self.folder.name) / "comparison.tsv"
        comparison.write_text(report("ledger", self.clean, "--baseline", before))
        status, stderr = fails("ledger", self.clean, "--baseline", comparison)
        self.assertEqual(status, 2, stderr)
        self.assertIn("a comparison, not a ledger", stderr)
        status, stderr = fails("slack", self.clean, comparison)
        self.assertEqual(status, 2, stderr)
        self.assertIn("a comparison, not a ledger", stderr)

    def test_a_ledger_with_no_rows_is_refused(self):
        empty = Path(self.folder.name) / "empty.tsv"
        empty.write_text("page_diagnostics.py ledger: ok\ntotal_pages: 5\nrows:\n")
        status, stderr = fails("ledger", self.clean, "--baseline", empty)
        self.assertEqual(status, 2, stderr)
        self.assertIn("has no rows", stderr)

    def test_a_superscript_digit_in_a_row_is_refused_by_name(self):
        odd = Path(self.folder.name) / "superscript.tsv"
        odd.write_text("1\tA\t\u00b2\t3\t3\t5\n", encoding="utf-8")
        status, stderr = fails("slack", self.clean, odd)
        self.assertEqual(status, 2, stderr)
        self.assertIn(f"{odd} line 1 is not a ledger row", stderr)

    def test_tails_on_a_blank_page_is_a_json_refusal(self):
        pdf = blank_pdf(Path(self.folder.name) / "blank.pdf")
        arguments = [*command_line("tails", (pdf, 2, 2), FIXTURE, "layout/style.typ", False)]
        built = subprocess.run([*arguments, "--json"], check=False, **QUIET)
        self.assertEqual(built.returncode, 2, built.stderr)
        document = json.loads(built.stdout)
        self.assertEqual(document["ok"], False)
        self.assertEqual(document["problem"]["title"], "a page has no body line")
        self.assertIn("page 2", document["problem"]["evidence"])
        self.assertEqual(built.stderr, "")
        ledger = Path(self.folder.name) / "blank-chapter.tsv"
        ledger.write_text("1\t第一章\t1\t2\t2\t3\n")
        status, stderr = fails("slack", pdf, ledger)
        self.assertEqual(status, 2, stderr)
        self.assertIn("page 2 has no body line", stderr)

    def test_check_json_states_thresholds_and_both_short_page_measures(self):
        arguments = command_line("check", (self.seeded,), FIXTURE, "layout/style.typ", True)
        built = ran([*arguments, "--json"])
        document = json.loads(built.stdout)
        rows = {row["rule"]: row for row in document["rules"]}
        short = rows["short pages (free lines)"]
        self.assertEqual(short["declared"]["whole allowance"], 32.0)
        self.assertEqual(short["declared"]["body line"], 16.0)
        self.assertTrue(short["findings"])
        for left in short["findings"].values():
            self.assertIn("pt", left)
            self.assertIn("free_lines", left)
            self.assertAlmostEqual(left["free_lines"], round(left["pt"] / 16.0, 1))
        shown = report("check", self.seeded, seeded=True)
        for page, left in short["findings"].items():
            self.assertIn(f"{{{page}: {left['free_lines']}}}", shown)
        self.assertEqual(rows["split blocks"]["declared"], {"split least": 48.0})

    def test_line_space_allowance_and_closing_marks_are_read_from_the_layout(self):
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
        self.assertRegex(
            report("slack", self.clean, ledger_file, root=root), r"body_line: +15\.0\n"
        )
        # The PDF is built from the changed layout too: the paragraph rule reads its spacing.
        pdf = Path(self.folder.name) / "lengths.pdf"
        compile_fixture(pdf, seeded=True, root=root)
        output = report("check", pdf, root=root, seeded=True)
        # split-least is 3 body lines, 45 pt; the bound is 15 + 11 pt, so the least part is 2 lines.
        self.assertRegex(output, r"(?m)^  split code: thin: .* least 2$")
        self.assertRegex(output, r"(?m)^  split blocks: .* least 45 pt$")
        self.assertRegex(output, r"(?m)^  short pages \(free lines\): .* allowed 15 pt$")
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
            self.assertIn(f"{broken} line 1 is not a ledger row", stderr)

    def test_a_row_whose_number_is_not_a_digit_is_refused_by_name(self):
        unnumbered = Path(self.folder.name) / "unnumbered.tsv"
        unnumbered.write_text("x\t第一章 甲\t1\t1\t1\t3\n", encoding="utf-8")
        status, stderr = fails("slack", self.clean, unnumbered)
        self.assertNotEqual(status, 0)
        self.assertIn(f"{unnumbered} line 1 is not a ledger row", stderr)

    def test_a_slack_ledger_outside_the_pdf_is_refused_by_name(self):
        beyond = Path(self.folder.name) / "beyond.tsv"
        beyond.write_text("3\t第三章 丙\t4\t6\t3\t2\n", encoding="utf-8")
        status, stderr = fails("slack", self.clean, beyond)
        self.assertNotEqual(status, 0)
        self.assertIn(f"{beyond} row 3 pages 4-6 are not within 1-5", stderr)

    def test_an_unknown_chapter_in_slack_is_refused(self):
        status, stderr = fails("slack", self.clean, self.ledger, "9")
        self.assertNotEqual(status, 0)
        self.assertIn(f"{self.ledger} has no chapter 9", stderr)

    def test_a_baseline_whose_row_names_another_chapter_is_refused(self):
        moved = Path(self.folder.name) / "moved.tsv"
        moved.write_text("1\t第一章 甲\t1\t1\t1\t3\n2\t第三章 丙\t2\t2\t1\t2\n", encoding="utf-8")
        status, stderr = fails("ledger", self.clean, "--baseline", moved)
        self.assertNotEqual(status, 0)
        self.assertIn(f"{moved} row 2 is 第三章 丙", stderr)

    def test_a_ledger_missing_a_chapter_numbers_by_the_book(self):
        missing = Path(self.folder.name) / "missing.tsv"
        missing.write_text("1\t第一章 甲\t1\t1\t1\t3\n3\t第三章 丙\t4\t4\t1\t2\n", encoding="utf-8")
        slack = report("slack", self.clean, missing)
        rows = [
            line.lstrip(" ").split("\t")[:2]
            for line in slack.splitlines()
            if line.lstrip(" ").startswith("ch#")
        ]
        self.assertEqual(rows, [["ch#1", "p.1-1"], ["ch#3", "p.4-4"]])
        self.assertIn("  ch#1\tp.1-1\tfree 0.0 lines", slack)

    def test_a_global_option_works_before_and_after_the_command(self):
        before = ran(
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
            ]
        ).stdout
        self.assertEqual(before, report("ledger", self.clean))

    def test_inputs_given_on_both_sides_of_the_command_are_both_passed(self):
        mixed = ran(
            [
                sys.executable,
                "-I",
                str(MODULE),
                "--input",
                "seeded=true",
                "check",
                str(self.seeded),
                "--input",
                "edition=proof",
                "--root",
                str(FIXTURE),
                "--main",
                "book.typ",
                "--style",
                "layout/style.typ",
            ]
        ).stdout
        self.assertEqual(mixed, report("check", self.seeded, seeded=True))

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
        output = ran(
            command_line("all", (self.clean,), FIXTURE, "layout/style.typ", False),
            env={**QUIET["env"], "PATH": f"{folder}:{QUIET['env']['PATH']}"},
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
        self.assertIn("  split blocks: [] least 0 pt", output)

    def test_open_most_is_read_from_the_layout(self):
        root = Path(self.folder.name) / "open-most"
        shutil.copytree(FIXTURE, root)
        style = root / "layout/style.typ"
        text = style.read_text(encoding="utf-8")
        old, new = "#let open-most = 0.5em", "#let open-most = 0.8em"
        self.assertIn(old, text)
        style.write_text(text.replace(old, new), encoding="utf-8")
        self.assertIn("opened: [(1, '甲甲乙乙')]", report("check", self.seeded, seeded=True))
        self.assertIn("opened: []", report("check", self.seeded, root=root, seeded=True))

    def test_opening_marks_are_read_from_the_layout(self):
        root = Path(self.folder.name) / "opening-marks"
        shutil.copytree(FIXTURE, root)
        style = root / "layout/style.typ"
        text = style.read_text(encoding="utf-8")
        old, new = '#let opening-marks = "“', '#let opening-marks = "'
        self.assertIn(old, text)
        style.write_text(text.replace(old, new), encoding="utf-8")
        self.assertIn(
            "alone: [(2, '中。'), (11, '中。')]", report("check", self.seeded, seeded=True)
        )
        self.assertIn("alone: [(2, '中。')]", report("check", self.seeded, root=root, seeded=True))

    def test_body_size_is_read_from_the_layout(self):
        root = Path(self.folder.name) / "body-size"
        shutil.copytree(FIXTURE, root)
        style = root / "layout/style.typ"
        text = style.read_text(encoding="utf-8")
        old, new = "#let body-size = 10pt", "#let body-size = 8pt"
        self.assertIn(old, text)
        style.write_text(text.replace(old, new), encoding="utf-8")
        pdf = Path(self.folder.name) / "body-size.pdf"
        compile_fixture(pdf, seeded=True, root=root)
        self.assertIn("opened: [(1, '甲甲乙乙')]", report("check", pdf, root=root, seeded=True))
