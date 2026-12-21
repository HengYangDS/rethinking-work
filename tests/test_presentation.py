"""The screen surface contract, held against both presentation modules.

`publication/presentation.py` serves the publication scripts and
`exercises/templates/eval/presentation.py` sits beside the model ruler, which ships alone; the two
hold the same contract. Each case runs
against both: the JSON document's key order and indentation, the human frame's label column and
state, wrapping and colour on a terminal stream, and the logger's record formats and levels.
"""

import importlib.util
import io
import json
import logging
import os
import sys
import unittest
from unittest import mock

from edition import ROOT

PATHS = {
    "publication": ROOT / "publication/presentation.py",
    "template": ROOT / "exercises/templates/eval/presentation.py",
}


def loaded(name, path):
    spec = importlib.util.spec_from_file_location(f"presentation_under_test_{name}", path)
    if spec is None or spec.loader is None:
        raise ImportError(f"cannot load {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


class Terminal(io.StringIO):
    """A stream that reports itself as a terminal."""

    def isatty(self):
        return True


class Both(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.modules = {name: loaded(name, path) for name, path in PATHS.items()}

    def each(self):
        return self.modules.items()


class Document(Both):
    def result(self, module):
        return module.Result(
            command="tool.py run",
            ok=True,
            fields=(
                ("record", "publication/acceptance/reviews.toml"),
                ("appended", 2),
                ("rows", module.Section("rows", (["1", "a"], ["2", "b"]), ("1\ta", "2\tb"))),
            ),
            next="tool.py run --json",
        )

    def test_document_keys_in_order_with_two_space_indent_and_one_newline(self):
        for name, module in self.each():
            with self.subTest(name):
                out = io.StringIO()
                self.assertEqual(module.emit(self.result(module), json_output=True, stream=out), 0)
                text = out.getvalue()
                self.assertTrue(text.endswith("}\n"))
                self.assertFalse(text.endswith("\n\n"))
                document = json.loads(text)
                self.assertEqual(
                    list(document),
                    ["schema_version", "ok", "command", "record", "appended", "rows", "next"],
                )
                self.assertEqual(document["schema_version"], 1)
                self.assertIs(document["ok"], True)
                self.assertEqual(document["rows"], [["1", "a"], ["2", "b"]])
                self.assertIn('\n  "schema_version": 1,\n', text)

    def test_refusal_document_carries_the_problem_object(self):
        for name, module in self.each():
            with self.subTest(name):
                problem = module.Problem("title here", "the evidence", "the impact", "the fix")
                result = module.Refused(problem, status=2).result("tool.py run")
                out = io.StringIO()
                self.assertEqual(module.emit(result, json_output=True, stream=out), 2)
                document = json.loads(out.getvalue())
                self.assertEqual(list(document), ["schema_version", "ok", "command", "problem"])
                self.assertIs(document["ok"], False)
                self.assertEqual(list(document["problem"]), ["title", "evidence", "impact", "fix"])
                self.assertEqual(document["problem"]["evidence"], "the evidence")

    def test_unicode_is_written_as_itself(self):
        for name, module in self.each():
            with self.subTest(name):
                result = module.Result("tool.py", True, fields=(("name", "第一章"),))
                out = io.StringIO()
                module.emit(result, json_output=True, stream=out)
                self.assertIn("第一章", out.getvalue())


class Frame(Both):
    def test_frame_names_the_command_and_state_first_and_aligns_labels(self):
        for name, module in self.each():
            with self.subTest(name):
                result = module.Result(
                    "tool.py run",
                    True,
                    fields=(
                        ("record", "publication/acceptance/reviews.toml"),
                        ("appended", 2),
                        ("rows", module.Section("rows", (["1", "a"],), ("1\ta",))),
                    ),
                    next="tool.py run --json",
                )
                out = io.StringIO()
                module.emit(result, json_output=False, stream=out)
                self.assertEqual(
                    out.getvalue(),
                    "tool.py run: ok\n"
                    "record:   publication/acceptance/reviews.toml\n"
                    "appended: 2\n"
                    "rows:\n"
                    "  1\ta\n"
                    "next:     tool.py run --json\n",
                )

    def test_failed_result_goes_to_stdout_and_refusal_to_stderr(self):
        for name, module in self.each():
            with self.subTest(name):
                failed = module.Result("tool.py", False, status=1, problem=None)
                refused = module.Refused(module.Problem("t", "e", "i", "f")).result("tool.py")
                self.assertEqual(module.emit(failed, json_output=False), 1)
                self.assertEqual(module.emit(refused, json_output=False), 2)

    def test_refusal_frame_states_the_problem_fields(self):
        for name, module in self.each():
            with self.subTest(name):
                refuse = module.Refused(
                    module.Problem("the title", "the evidence", "the impact", "the fix"), status=2
                )
                out = io.StringIO()
                self.assertEqual(
                    module.emit(refuse.result("tool.py run"), json_output=False, stream=out), 2
                )
                self.assertEqual(
                    out.getvalue(),
                    "tool.py run: refused\n"
                    "title:    the title\n"
                    "evidence: the evidence\n"
                    "impact:   the impact\n"
                    "fix:      the fix\n",
                )

    def test_output_written_to_sys_stderr_for_a_refusal_and_sys_stdout_otherwise(self):
        for name, module in self.each():
            with self.subTest(name):
                refused = module.Refused(module.Problem("t", "e", "i", "f")).result("tool.py")
                out, err = io.StringIO(), io.StringIO()
                with mock.patch.object(sys, "stdout", out), mock.patch.object(sys, "stderr", err):
                    module.emit(refused, json_output=False)
                    module.emit(module.Result("tool.py", True), json_output=False)
                self.assertEqual(out.getvalue(), "tool.py: ok\n")
                self.assertEqual(err.getvalue().splitlines()[0], "tool.py: refused")

    def test_wide_characters_count_two_cells(self):
        for name, module in self.each():
            with self.subTest(name):
                self.assertEqual(module.width("abc"), 3)
                self.assertEqual(module.width("第一章"), 6)

    def test_wraps_to_the_terminal_width_and_hangs_under_the_value(self):
        for name, module in self.each():
            with self.subTest(name):
                result = module.Result(
                    "tool.py",
                    True,
                    fields=(("note", "one two three four five six seven eight nine ten"),),
                )
                stream = Terminal()
                with mock.patch.dict(os.environ, {"COLUMNS": "30", "NO_COLOR": "1"}):
                    module.emit(result, json_output=False, stream=stream)
                lines = stream.getvalue().splitlines()
                self.assertEqual(lines[0], "tool.py: ok")
                self.assertGreater(len(lines), 2)
                for line in lines[1:]:
                    self.assertLessEqual(module.width(line), 30, line)
                for line in lines[2:]:
                    self.assertTrue(line.startswith(" " * 6), line)
                    self.assertFalse(line.startswith(" " * 7), line)

    def test_no_wrap_and_no_ansi_off_a_terminal(self):
        for name, module in self.each():
            with self.subTest(name):
                text = "word " * 60
                result = module.Result("tool.py", True, fields=(("note", text.strip()),))
                out = io.StringIO()
                with mock.patch.dict(os.environ, {"COLUMNS": "20"}):
                    module.emit(result, json_output=False, stream=out)
                self.assertIn(text.strip(), out.getvalue())
                self.assertNotIn("\033[", out.getvalue())

    def test_colour_only_on_a_terminal_with_no_color_unset_and_term_not_dumb(self):
        for name, module in self.each():
            with self.subTest(name):
                result = module.Result("tool.py", True)
                plain = {key: value for key, value in os.environ.items() if key != "NO_COLOR"}
                with mock.patch.dict(os.environ, {**plain, "TERM": "xterm-256color"}, clear=True):
                    stream = Terminal()
                    module.emit(result, json_output=False, stream=stream)
                    self.assertIn("\033[32mok\033[0m", stream.getvalue())
                with mock.patch.dict(
                    os.environ, {**plain, "TERM": "xterm", "NO_COLOR": "1"}, clear=True
                ):
                    stream = Terminal()
                    module.emit(result, json_output=False, stream=stream)
                    self.assertEqual(stream.getvalue(), "tool.py: ok\n")
                with mock.patch.dict(os.environ, {**plain, "TERM": "dumb"}, clear=True):
                    stream = Terminal()
                    module.emit(result, json_output=False, stream=stream)
                    self.assertEqual(stream.getvalue(), "tool.py: ok\n")


class Parser(Both):
    def test_a_usage_error_is_a_refused_result(self):
        for name, module in self.each():
            with self.subTest(name):
                parser = module.Parser(prog="tool.py")
                parser.add_argument("--count", type=int)
                with self.assertRaises(module.Refused) as caught:
                    parser.parse_args(["--count", "many"])
                self.assertEqual(caught.exception.status, 2)
                self.assertEqual(caught.exception.problem.title, "the command line is not valid")
                self.assertIn("--count", caught.exception.problem.evidence)
                self.assertIn("tool.py --help", caught.exception.problem.fix)


class Logger(Both):
    def log(self, module, records, stream, debug=False, env=None, program="test_program"):
        logger = module.configure(program, debug=debug, stream=stream)
        with mock.patch.dict(os.environ, env or {}, clear=False):
            for level, message, extra in records:
                logger.log(level, message, extra=extra)
        return logger

    def test_off_a_terminal_each_record_is_one_json_line(self):
        for name, module in self.each():
            with self.subTest(name):
                stream = io.StringIO()
                self.log(
                    module,
                    [
                        (logging.INFO, "scored", {"run": 1, "verdict": "pass"}),
                        (logging.WARNING, "slow", {}),
                    ],
                    stream,
                )
                lines = [json.loads(line) for line in stream.getvalue().splitlines()]
                self.assertEqual(
                    lines[0],
                    {
                        "level": "info",
                        "logger": "test_program",
                        "message": "scored",
                        "run": 1,
                        "verdict": "pass",
                    },
                )
                self.assertEqual(lines[1]["level"], "warn")

    def test_on_a_terminal_records_are_human_lines(self):
        for name, module in self.each():
            with self.subTest(name):
                stream = Terminal()
                self.log(module, [(logging.INFO, "scored", {"run": 1, "verdict": "pass"})], stream)
                self.assertEqual(stream.getvalue(), "info: scored run=1 verdict=pass\n")

    def test_log_format_overrides_the_stream(self):
        for name, module in self.each():
            with self.subTest(name):
                stream = io.StringIO()
                self.log(
                    module,
                    [(logging.ERROR, "broken", {"code": 3})],
                    stream,
                    env={"LOG_FORMAT": "human"},
                )
                self.assertEqual(stream.getvalue(), "error: broken code=3\n")
                stream = Terminal()
                self.log(
                    module,
                    [(logging.ERROR, "broken", {"code": 3})],
                    stream,
                    env={"LOG_FORMAT": "json"},
                )
                self.assertEqual(
                    json.loads(stream.getvalue()),
                    {"level": "error", "logger": "test_program", "message": "broken", "code": 3},
                )

    def test_debug_is_off_until_the_caller_enables_it(self):
        for name, module in self.each():
            with self.subTest(name):
                stream = io.StringIO()
                self.log(module, [(logging.DEBUG, "quiet", {})], stream)
                self.assertEqual(stream.getvalue(), "")
                stream = io.StringIO()
                self.log(module, [(logging.DEBUG, "loud", {})], stream, debug=True)
                self.assertEqual(json.loads(stream.getvalue())["level"], "debug")

    def test_reserved_record_fields_are_not_written_as_attributes(self):
        for name, module in self.each():
            with self.subTest(name):
                stream = io.StringIO()
                self.log(module, [(logging.INFO, "hello", {})], stream)
                record = json.loads(stream.getvalue())
                self.assertEqual(set(record), {"level", "logger", "message"})


class TerminalWidth(Both):
    def test_columns_come_from_the_stream_itself(self):
        class Sized(Terminal):
            def fileno(self):
                return 7

        for name, module in self.each():
            with self.subTest(name):
                result = module.Result("tool.py", True, fields=(("note", "word " * 20),))
                stream = Sized()
                with (
                    mock.patch.object(
                        os, "get_terminal_size", return_value=os.terminal_size((40, 24))
                    ),
                    mock.patch.dict(os.environ, {"COLUMNS": "90", "NO_COLOR": "1"}),
                ):
                    module.emit(result, json_output=False, stream=stream)
                lines = stream.getvalue().splitlines()
                self.assertGreater(len(lines), 2)
                for line in lines:
                    self.assertLessEqual(module.width(line), 40, line)

    def test_each_logical_line_of_a_value_wraps_and_continues_at_the_value_column(self):
        for name, module in self.each():
            with self.subTest(name):
                problem = module.Problem(
                    "t",
                    "first line " + "word " * 10 + "\nsecond line " + "word " * 10,
                    "i",
                    "f",
                )
                result = module.Refused(problem).result("tool.py")
                stream = Terminal()
                with mock.patch.dict(os.environ, {"COLUMNS": "30", "NO_COLOR": "1"}):
                    module.emit(result, json_output=False, stream=stream)
                lines = stream.getvalue().splitlines()
                for line in lines:
                    self.assertLessEqual(module.width(line), 30, line)
                second = [line for line in lines if line.startswith(" " * 10 + "second")]
                self.assertTrue(second)
                for line in second:
                    self.assertTrue(line.startswith(" " * 10), line)

    def test_section_lines_wrap_under_their_indent_on_a_terminal_and_not_off_it(self):
        for name, module in self.each():
            with self.subTest(name):
                line = "row " + "word " * 12
                result = module.Result(
                    "tool.py",
                    True,
                    fields=(("rows", module.Section("rows", (["1"],), (line,))),),
                )
                stream = Terminal()
                with mock.patch.dict(os.environ, {"COLUMNS": "24", "NO_COLOR": "1"}):
                    module.emit(result, json_output=False, stream=stream)
                lines = stream.getvalue().splitlines()
                self.assertEqual(lines[1], "rows:")
                self.assertGreater(len(lines), 2)
                for printed in lines[2:]:
                    self.assertTrue(printed.startswith("  "), printed)
                    self.assertLessEqual(module.width(printed), 24, printed)
                out = io.StringIO()
                with mock.patch.dict(os.environ, {"COLUMNS": "24"}):
                    module.emit(result, json_output=False, stream=out)
                self.assertIn("  " + line + "\n", out.getvalue())


class Options(Both):
    def test_an_abbreviated_long_option_is_refused(self):
        for name, module in self.each():
            with self.subTest(name):
                parser = module.Parser(prog="tool.py")
                parser.add_argument("--json", action="store_true")
                with self.assertRaises(module.Refused):
                    parser.parse_args(["--j"])

    def test_wants_json_stops_at_the_terminator(self):
        for name, module in self.each():
            with self.subTest(name):
                self.assertTrue(module.wants_json(["--case", "x", "--json"]))
                self.assertFalse(module.wants_json(["review", "--", "--json"]))
                self.assertFalse(module.wants_json(["--j"]))

    def test_help_with_json_is_refused_and_help_alone_is_not(self):
        for name, module in self.each():
            with self.subTest(name):
                with self.assertRaises(module.Refused) as caught:
                    module.refuse_help(["--json", "--help"])
                self.assertEqual(caught.exception.status, 2)
                module.refuse_help(["--help"])
                module.refuse_help(["--json", "--task", "values"])


class Attributes(Both):
    def test_non_scalar_and_non_finite_attributes_are_written_as_text(self):
        from pathlib import Path

        for name, module in self.each():
            with self.subTest(name):
                stream = io.StringIO()
                self_log(
                    self,
                    module,
                    [(logging.INFO, "reading", {"path": Path("book"), "nan": float("nan")})],
                    stream,
                )
                record = json.loads(stream.getvalue())
                self.assertEqual(record["path"], "book")
                self.assertEqual(record["nan"], "nan")
                stream = Terminal()
                self_log(self, module, [(logging.INFO, "reading", {"path": Path("book")})], stream)
                self.assertEqual(stream.getvalue(), "info: reading path=book\n")

    def test_output_names_keep_their_meaning_over_attributes(self):
        for name, module in self.each():
            with self.subTest(name):
                stream = io.StringIO()
                self_log(
                    self,
                    module,
                    [(logging.ERROR, "broken", {"level": "debug", "logger": "other"})],
                    stream,
                )
                record = json.loads(stream.getvalue())
                self.assertEqual(record["level"], "error")
                self.assertEqual(record["logger"], "test_program")
                self.assertEqual(record["extra_level"], "debug")
                self.assertEqual(record["extra_logger"], "other")


def self_log(case, module, records, stream):
    logger = module.configure("test_program", stream=stream)
    for level, message, extra in records:
        logger.log(level, message, extra=extra)


if __name__ == "__main__":
    unittest.main()
