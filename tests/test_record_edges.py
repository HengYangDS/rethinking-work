"""The record writer's edge cases: check output on two streams and `--help` as a value.

Each case runs record.py as a subprocess on a scratch Git repository, as test_record.py does. The
shared setup is in test_record.RecordWriter.
"""

import json
import shlex
import subprocess
import sys
import unittest

from test_record import ENVIRONMENT, MODULE, QUIET, RecordWriter


class RecordEdges(RecordWriter):
    def test_two_streams_of_a_failed_check_keep_a_line_between_them(self):
        before = self.record.read_text()
        code = (
            "import sys; sys.stdout.write('errors: 1'); sys.stderr.write('2 warnings'); sys.exit(3)"
        )
        check = shlex.join([sys.executable, "-c", code])
        written = self.run_writer("review", self.later, check=check, json_output=True)
        self.assertEqual(written.returncode, 1, written.stderr)
        document = json.loads(written.stdout)
        evidence = document["problem"]["evidence"]
        self.assertIn("errors: 1\n2 warnings", evidence)
        self.assertNotIn("errors: 12", evidence)
        self.assertEqual(self.record.read_text(), before)

    def test_help_after_the_terminator_names_a_fields_file(self):
        before = self.record.read_text()
        (self.root / "--help").write_text(self.later + "\n")
        run = subprocess.run(
            [
                sys.executable,
                "-I",
                str(MODULE),
                "--root",
                str(self.root),
                "--json",
                "review",
                "--",
                "--help",
            ],
            check=False,
            env=ENVIRONMENT,
            cwd=self.root,
            **QUIET,
        )
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertIs(json.loads(run.stdout)["ok"], True)
        self.assertEqual(self.record.read_text(), before + "\n" + self.later + "\n")

    def test_help_spelled_by_short_options_with_json_is_a_json_refusal(self):
        for arguments in (["--json", "-hh"], ["--json", "review", "-hh"]):
            with self.subTest(arguments):
                run = self.writer(*arguments)
                self.assertEqual(run.returncode, 2, run.stderr)
                self.assertEqual(run.stderr, "")
                document = json.loads(run.stdout)
                self.assertEqual(document["problem"]["title"], "--help is not a JSON document")


if __name__ == "__main__":
    unittest.main()
