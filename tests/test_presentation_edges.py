"""Edge cases of the screen surface, held against both presentation modules.

The width and tab rules of the human frame, `--help` after the terminator and in its short
spellings, and an attribute whose name already carries the output prefix. The main contract lives
in test_presentation.py.
"""

import contextlib
import io
import json
import logging
import os
import unittest
from unittest import mock

from test_presentation import Both, Terminal, self_log


class Edges(Both):
    def test_columns_fall_back_to_the_declared_width_then_eighty(self):
        class Sized(Terminal):
            def fileno(self):
                return 7

        for name, module in self.each():
            with self.subTest(name):
                value = "word " * 40
                result = module.Result("tool.py", True, fields=(("note", value.strip()),))
                stream = Sized()
                with (
                    mock.patch.object(
                        os, "get_terminal_size", return_value=os.terminal_size((0, 0))
                    ),
                    mock.patch.dict(os.environ, {"COLUMNS": "30", "NO_COLOR": "1"}),
                ):
                    module.emit(result, json_output=False, stream=stream)
                lines = stream.getvalue().splitlines()
                self.assertGreater(len(lines), 2)
                for line in lines:
                    self.assertLessEqual(module.width(line), 30, line)
                plain = {key: item for key, item in os.environ.items() if key != "COLUMNS"}
                stream = Terminal()
                with mock.patch.dict(os.environ, {**plain, "NO_COLOR": "1"}, clear=True):
                    module.emit(result, json_output=False, stream=stream)
                lines = stream.getvalue().splitlines()
                self.assertGreater(len(lines), 2)
                for line in lines:
                    self.assertLessEqual(module.width(line), 80, line)

    def test_a_tab_expands_to_columns_on_a_terminal_and_stays_literal_off_it(self):
        for name, module in self.each():
            with self.subTest(name):
                line = "a\t" + "word " * 12
                result = module.Result(
                    "tool.py",
                    True,
                    fields=(
                        ("rows", module.Section("rows", (["1"],), (line,))),
                        ("note", "x\ty"),
                    ),
                )
                stream = Terminal()
                with mock.patch.dict(os.environ, {"COLUMNS": "24", "NO_COLOR": "1"}):
                    module.emit(result, json_output=False, stream=stream)
                printed = stream.getvalue()
                self.assertNotIn("\t", printed)
                lines = printed.splitlines()
                self.assertEqual(lines[1], "rows:")
                start = next(index for index, item in enumerate(lines) if item.startswith("note:"))
                for item in lines[2:start]:
                    self.assertTrue(item.startswith("  "), item)
                    self.assertLessEqual(module.width(item), 24, item)
                for item in lines[start:]:
                    self.assertLessEqual(module.width(item), 24, item)
                out = io.StringIO()
                with mock.patch.dict(os.environ, {"COLUMNS": "24"}):
                    module.emit(result, json_output=False, stream=out)
                self.assertIn("  " + line + "\n", out.getvalue())
                self.assertIn("note: x\ty\n", out.getvalue())

    def test_help_after_the_terminator_is_a_positional_value(self):
        for name, module in self.each():
            with self.subTest(name):
                module.refuse_help(["--json", "review", "--", "--help"])
                module.refuse_help(["review", "--json", "--", "-h"])
                with self.assertRaises(module.Refused):
                    module.refuse_help(["review", "--json", "-h"])
                parser = module.Parser(prog="tool.py")
                parser.add_argument("--json", action="store_true")
                parser.add_argument("name")
                parsed = parser.parse_args(["--json", "--", "--help"])
                self.assertEqual(parsed.name, "--help")

    def test_help_spelled_by_short_options_refuses_when_json_is_asked_for(self):
        for name, module in self.each():
            with self.subTest(name):
                for arguments in (["--json", "-hh"], ["-hh", "--json"]):
                    parser = module.Parser(prog="tool.py")
                    parser.add_argument("--json", action="store_true")
                    with self.assertRaises(module.Refused) as caught:
                        parser.parse_args(arguments)
                    self.assertEqual(
                        caught.exception.problem.title, "--help is not a JSON document"
                    )
                parser = module.Parser(prog="tool.py")
                with contextlib.redirect_stdout(io.StringIO()) as printed:
                    with self.assertRaises(SystemExit) as stopped:
                        parser.parse_args(["-hh"])
                self.assertEqual(stopped.exception.code, 0)
                self.assertIn("usage: tool.py", printed.getvalue())

    def test_help_refusal_reaches_subcommand_parsers(self):
        for name, module in self.each():
            with self.subTest(name):
                parser = module.Parser(prog="tool.py")
                run = parser.add_subparsers(dest="command").add_parser("run")
                run.add_argument("--json", action="store_true")
                with self.assertRaises(module.Refused) as caught:
                    parser.parse_args(["run", "--json", "-hh"])
                self.assertEqual(caught.exception.problem.title, "--help is not a JSON document")

    def test_an_attribute_that_already_uses_the_output_prefix_keeps_both_values(self):
        for name, module in self.each():
            with self.subTest(name):
                stream = io.StringIO()
                self_log(
                    self,
                    module,
                    [(logging.ERROR, "broken", {"level": "audit", "extra_level": "original"})],
                    stream,
                )
                record = json.loads(stream.getvalue())
                self.assertEqual(record["level"], "error")
                self.assertEqual(record["extra_level"], "original")
                self.assertEqual(record["extra_extra_level"], "audit")


if __name__ == "__main__":
    unittest.main()
