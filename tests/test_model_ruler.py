"""The model ruler and the host it reaches: its queries, its briefs, its runs folder.

The ruler is the one exercise template that calls a model; these cases hold it to the standard it
writes down, and give it a stand-in host on PATH wherever a call is needed. See tests/README.md.
"""

import ast
import csv
import io
import json
import os
import re
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

from test_exercises import run

EXERCISES = Path(__file__).resolve().parents[1] / "exercises"
SNAPSHOT = EXERCISES / "cases/historical-snapshot"
MODEL_RULER = EXERCISES / "templates/eval/model_ruler.py"
QUERIES = MODEL_RULER.parent / "queries"


class ModelRuler(unittest.TestCase):
    def ruler(self, *arguments, cwd=SNAPSHOT, env=None):
        ruler = (sys.executable, "-I", "-B", str(MODEL_RULER), "--case", str(SNAPSHOT))
        return run(cwd, *ruler, *arguments, env=env)

    def test_tells_each_tasks_known_queries_apart(self):
        result = self.ruler("--check")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        tasks = self.assignment("TASKS")
        # The book sets three tasks (book/parts/evaluate.typ); a dropped one fails here.
        self.assertEqual(sorted(tasks), ["differences", "quality", "values"])
        for task, (_, good, bad) in tasks.items():
            with self.subTest(task=task):
                self.assertIn(f"{task:<12}known-bad   fail  (rows differ;", result.stdout)
                for name, code in ((good, 0), (bad, 1)):
                    scored = self.ruler("--task", task, "--score", str(QUERIES / name))
                    self.assertEqual(scored.returncode, code, scored.stdout + scored.stderr)
        # The briefs are written for differences; with no host on PATH a call cannot be made.
        refused = self.ruler("--task", "values", "--ask", "1", env={**os.environ, "PATH": ""})
        self.assertIn("written for the differences task", refused.stderr)

    def test_scores_the_query_inside_an_answer(self):
        query = (QUERIES / "known-good.sql").read_text()
        fence = "`" * 3
        newline = chr(10)
        answers = (
            fence + "sql" + newline + query + fence,
            "A note first." + newline + newline + fence + "SQL" + newline + query,
            fence + newline + query,
        )
        with tempfile.TemporaryDirectory() as scratch:
            for number, answer in enumerate(answers):
                with self.subTest(number=number):
                    path = Path(scratch) / ("answer-" + str(number) + ".md")
                    path.write_text(answer)
                    scored = self.ruler("--score", str(path))
                    self.assertEqual(scored.returncode, 0, scored.stdout + scored.stderr)

    def test_gives_a_returned_query_the_tables_only(self):
        # Without the ruler's safe mode the first query prints the expected file and would pass.
        # Safe mode still allows a write under .tmp in the working directory, which is why the
        # ruler runs a query in a directory of its own.
        expected = (SNAPSHOT / "expected-differences.csv").as_posix()
        before = sorted(path.name for path in SNAPSHOT.iterdir())
        with tempfile.TemporaryDirectory() as scratch:
            # The command would leave a file where this test can see it, outside the ruler's
            # own directory, which is removed after each query.
            started = Path(scratch) / "started.txt"
            # A write outside the ruler's directory goes to scratch, so the case stays clean.
            copied = Path(scratch) / "copied.csv"
            attempts = (
                f"SELECT * FROM read_csv('{expected}', all_varchar = true, nullstr = '')",
                f"COPY universe TO '{copied.as_posix()}'",
                "EXPORT DATABASE '.tmp'",
                f".shell touch '{started.as_posix()}'",
            )
            for number, sql in enumerate(attempts):
                with self.subTest(sql=sql):
                    query = Path(scratch) / f"attempt-{number}.sql"
                    query.write_text(sql + "\n")
                    self.assertEqual(self.ruler("--score", str(query)).returncode, 1)
            self.assertFalse(started.exists())
            self.assertFalse(copied.exists())
        self.assertEqual(sorted(path.name for path in SNAPSHOT.iterdir()), before)

    def stand_in(self, folder, reply):
        """A host on PATH that answers every call with `reply` and keeps each call's prompt, the
        argument after `-p`, in a file of its own, beside DuckDB; nothing else is on PATH, so no
        real host can be reached."""
        folder.mkdir()
        if reply is not None:
            (folder / "reply.json").write_text(json.dumps(reply))
            host = folder / "claude"
            host.write_text(
                '#!/bin/sh\nd="${0%/*}"; echo call >> "$d/calls"\n'
                'n=$(/usr/bin/wc -l < "$d/calls"); printf %s "$2" > "$d/prompt-$((n))"\n'
                'exec /bin/cat "$d/reply.json"\n'
            )
            host.chmod(0o755)
        return {**os.environ, "PATH": str(folder)}

    def ask(self, scratch, reply, with_duckdb=True):
        folder = Path(scratch) / "bin"
        env = self.stand_in(folder, reply)
        if with_duckdb:
            (folder / "duckdb").symlink_to(shutil.which("duckdb"))
        work = Path(scratch) / "work"
        work.mkdir()
        result = self.ruler("--ask", "1", cwd=work, env=env)
        calls = folder / "calls"
        return result, work / "runs", len(calls.read_text().splitlines()) if calls.exists() else 0

    def test_asks_a_stand_in_host_and_scores_its_answers(self):
        query = (QUERIES / "known-good.sql").read_text()
        reply = {"result": "```sql\n" + query + "```", "total_cost_usd": 0.01}
        with tempfile.TemporaryDirectory() as scratch:
            result, runs, calls = self.ask(scratch, reply)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertEqual(calls, 2)
            rows = list(csv.reader(io.StringIO((runs / "results.tsv").read_text()), delimiter="\t"))
            self.assertEqual([row[2:4] for row in rows[1:]], [["pass", "same as expected"]] * 2)
            # Each row's brief is the one its call was given, in the order of the rows.
            prompts = [(Path(scratch) / "bin" / f"prompt-{n}").read_text() for n in (1, 2)]
            briefs = MODEL_RULER.parent / "briefs"
            self.assertEqual(prompts, [(briefs / f"{row[0]}.txt").read_text() for row in rows[1:]])
            self.assertEqual([row[0] for row in rows[1:]], list(self.assignment("BRIEFS")))

    def test_refuses_a_brief_set_with_one_missing(self):
        with tempfile.TemporaryDirectory() as scratch:
            template = Path(scratch) / "eval"
            shutil.copytree(MODEL_RULER.parent, template)
            (template / "briefs" / "columns-stated.txt").unlink()
            env = self.stand_in(Path(scratch) / "bin", {"result": ""})
            (Path(scratch) / "bin" / "duckdb").symlink_to(shutil.which("duckdb"))
            ruler = (sys.executable, "-I", "-B", str(template / "model_ruler.py"))
            result = run(scratch, *ruler, "--case", str(SNAPSHOT), "--ask", "1", env=env)
            self.assertEqual(result.returncode, 2, result.stdout + result.stderr)
            self.assertIn("columns-stated.txt", result.stderr)
            self.assertFalse((Path(scratch) / "bin" / "calls").exists())
            self.assertFalse((Path(scratch) / "runs").exists())

    def test_reports_a_missing_duckdb_when_scoring(self):
        empty = {**os.environ, "PATH": ""}
        for arguments in (("--check",), ("--score", str(QUERIES / "known-good.sql"))):
            with self.subTest(arguments=arguments):
                result = self.ruler(*arguments, env=empty)
                self.assertEqual(result.returncode, 2, result.stdout + result.stderr)
                self.assertIn("duckdb is not installed", result.stderr)

    def test_keeps_the_hosts_reason_for_no_answer(self):
        reply = {"is_error": True, "result": "Not logged in"}
        with tempfile.TemporaryDirectory() as scratch:
            result, runs, calls = self.ask(scratch, reply)
            self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
            self.assertEqual(calls, 2)
            self.assertIn("no answer from the host: Not logged in", result.stderr)
            self.assertIn("1 without an answer", result.stdout)

    def test_spends_nothing_when_a_program_is_missing(self):
        query = (QUERIES / "known-good.sql").read_text()
        for reply, with_duckdb in ((None, True), ({"result": query}, False)):
            with self.subTest(host=reply is not None, duckdb=with_duckdb):
                with tempfile.TemporaryDirectory() as scratch:
                    result, runs, calls = self.ask(scratch, reply, with_duckdb)
                    self.assertEqual(result.returncode, 2, result.stdout + result.stderr)
                    self.assertEqual(calls, 0)
                    self.assertFalse(runs.exists())

    def test_replaces_the_previous_runs_queries(self):
        query = (QUERIES / "known-good.sql").read_text()
        reply = {"result": "```sql\n" + query + "```", "total_cost_usd": 0.0}
        with tempfile.TemporaryDirectory() as scratch:
            folder = Path(scratch) / "bin"
            env = self.stand_in(folder, reply)
            (folder / "duckdb").symlink_to(shutil.which("duckdb"))
            work = Path(scratch) / "work"
            work.mkdir()
            first = self.ruler("--ask", "2", cwd=work, env=env)
            self.assertEqual(first.returncode, 0, first.stdout + first.stderr)
            runs = work / "runs"
            self.assertTrue(list(runs.glob("*-2.sql")))
            (runs / "retired-9.sql").write_text("select 1;\n")  # a brief no longer in briefs/
            second = self.ruler("--ask", "1", cwd=work, env=env)
            self.assertEqual(second.returncode, 0, second.stdout + second.stderr)
            rows = list(csv.reader(io.StringIO((runs / "results.tsv").read_text()), delimiter="\t"))
            reported = sorted(f"{brief}-{number}.sql" for brief, number, *_ in rows[1:])
            self.assertEqual(sorted(path.name for path in runs.glob("*.sql")), reported)

    def test_refuses_a_runs_folder_that_is_a_symbolic_link(self):
        query = (QUERIES / "known-good.sql").read_text()
        reply = {"result": "```sql\n" + query + "```", "total_cost_usd": 0.0}
        with tempfile.TemporaryDirectory() as scratch:
            folder = Path(scratch) / "bin"
            env = self.stand_in(folder, reply)
            (folder / "duckdb").symlink_to(shutil.which("duckdb"))
            target = Path(scratch) / "elsewhere"
            target.mkdir()
            sentinel = target / "keep-1.sql"
            sentinel.write_text("select 1;\n")
            work = Path(scratch) / "work"
            work.mkdir()
            (work / "runs").symlink_to(target, target_is_directory=True)
            result = self.ruler("--ask", "1", cwd=work, env=env)
            self.assertEqual(result.returncode, 2, result.stdout + result.stderr)
            self.assertIn("symbolic link", result.stderr)
            calls = folder / "calls"
            self.assertEqual(len(calls.read_text().splitlines()) if calls.exists() else 0, 0)
            self.assertEqual(sorted(path.name for path in target.iterdir()), ["keep-1.sql"])
            self.assertEqual(sentinel.read_text(), "select 1;\n")

    def test_refuses_a_runs_path_that_is_not_a_directory(self):
        query = (QUERIES / "known-good.sql").read_text()
        reply = {"result": "```sql\n" + query + "```", "total_cost_usd": 0.0}
        with tempfile.TemporaryDirectory() as scratch:
            folder = Path(scratch) / "bin"
            env = self.stand_in(folder, reply)
            (folder / "duckdb").symlink_to(shutil.which("duckdb"))
            work = Path(scratch) / "work"
            work.mkdir()
            (work / "runs").write_text("kept\n", encoding="utf-8")
            result = self.ruler("--ask", "1", cwd=work, env=env)
            self.assertEqual(result.returncode, 2, result.stdout + result.stderr)
            self.assertIn("not a directory", result.stderr)
            calls = folder / "calls"
            self.assertEqual(len(calls.read_text().splitlines()) if calls.exists() else 0, 0)
            self.assertEqual((work / "runs").read_text(encoding="utf-8"), "kept\n")

    def test_stops_a_program_whose_two_streams_together_pass_the_limit(self):
        # One limit bounds both streams together: each writes 3 MB, so neither alone reaches the
        # 4 MB limit, but the two together do.
        program = "import sys; sys.stdout.write('x' * 3000000); sys.stderr.write('y' * 3000000)"
        driver = (
            "import runpy, sys\n"
            "m = runpy.run_path(sys.argv[1])\n"
            "r = m['capped'](sys.executable, ['-c', sys.argv[2]], cwd=sys.argv[3], timeout=30,"
            " limit=4000000)\n"
            "kept = len(r.stdout) + len(r.stderr) - len('\\noutput too large')\n"
            "sys.exit(0 if 'output too large' in r.stderr and kept <= 4000000 else 1)\n"
        )
        with tempfile.TemporaryDirectory() as scratch:
            result = run(
                scratch,
                sys.executable,
                "-I",
                "-B",
                "-c",
                driver,
                str(MODEL_RULER),
                program,
                scratch,
            )
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_reports_a_host_call_that_times_out(self):
        # Through runpy, with the timeout cut to 0.2 seconds: a real call's limit is three minutes.
        driver = (
            "import runpy, sys\n"
            "m = runpy.run_path(sys.argv[1])\n"
            "m['ask'].__globals__['ASK_TIMEOUT'] = 0.2\n"
            "answer, cost, why = m['ask']('brief', [])\n"
            "sys.exit(0 if (answer, cost, why) == ('', None, 'timed out') else 1)\n"
        )
        with tempfile.TemporaryDirectory() as scratch:
            folder = Path(scratch) / "bin"
            folder.mkdir()
            host = folder / "claude"
            host.write_text("#!/bin/sh\nexec /bin/sleep 5\n")
            host.chmod(0o755)
            result = run(
                scratch,
                sys.executable,
                "-I",
                "-B",
                "-c",
                driver,
                str(MODEL_RULER),
                env={**os.environ, "PATH": str(folder)},
            )
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_briefs_describe_the_tables_it_loads(self):
        loaded = {
            table: re.findall(r"'(\w+)': '(\w+)'", columns)
            for table, (_, columns) in self.assignment("TABLES").items()
        }
        for brief in sorted((MODEL_RULER.parent / "briefs").glob("*.txt")):
            with self.subTest(brief=brief.name):
                described = {
                    table: [tuple(column.split()) for column in columns.split(", ")]
                    for table, columns in re.findall(r"(\w+)\(([^)]*)\)", brief.read_text())
                }
                self.assertEqual(described, loaded)

    def assignment(self, name):
        # Read, not imported: an import would write bytecode under exercises/, which the
        # publication inputs test reads as text.
        for node in ast.parse(MODEL_RULER.read_text()).body:
            if isinstance(node, ast.Assign) and getattr(node.targets[0], "id", "") == name:
                return ast.literal_eval(node.value)
        self.fail(f"model_ruler.py has no {name}")

    def test_json_document_for_check(self):
        result = self.ruler("--json", "--check")
        self.assertEqual(result.returncode, 0, result.stderr)
        document = json.loads(result.stdout)
        self.assertEqual(list(document), ["schema_version", "ok", "command", "checks"])
        self.assertEqual(document["schema_version"], 1)
        self.assertIs(document["ok"], True)
        self.assertEqual(document["command"], "model_ruler.py --check")
        self.assertEqual(len(document["checks"]), 6)
        self.assertEqual(
            list(document["checks"][0]), ["task", "name", "verdict", "reason", "should"]
        )
        self.assertEqual(result.stderr, "")

    def test_json_document_for_a_refusal(self):
        refused = self.ruler(
            "--json", "--task", "values", "--ask", "1", env={**os.environ, "PATH": ""}
        )
        self.assertEqual(refused.returncode, 2)
        document = json.loads(refused.stdout)
        self.assertEqual(list(document), ["schema_version", "ok", "command", "problem"])
        self.assertIs(document["ok"], False)
        self.assertEqual(document["command"], "model_ruler.py")
        self.assertEqual(list(document["problem"]), ["title", "evidence", "impact", "fix"])
        self.assertIn("written for the differences task", document["problem"]["evidence"])
        self.assertEqual(refused.stderr, "")

    def strict(self, text):
        """JSON parsed with a bare NaN or Infinity treated as a failure, as strict parsers do."""
        return json.loads(text, parse_constant=lambda name: self.fail(f"bare {name}"))

    def ask_json(self, scratch, reply):
        folder = Path(scratch) / "bin"
        env = self.stand_in(folder, reply)
        (folder / "duckdb").symlink_to(shutil.which("duckdb"))
        work = Path(scratch) / "work"
        work.mkdir()
        return self.ruler("--json", "--ask", "1", cwd=work, env=env)

    def test_a_non_finite_host_cost_is_unknown_in_both_streams(self):
        query = (QUERIES / "known-good.sql").read_text()
        reply = {"result": "```sql\n" + query + "```", "total_cost_usd": "NaN"}
        with tempfile.TemporaryDirectory() as scratch:
            result = self.ask_json(scratch, reply)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            document = self.strict(result.stdout)
            self.assertEqual(document["briefs"][0]["unknown_cost"], 1)
            self.assertEqual(document["briefs"][0]["cost_usd"], 0.0)
            records = [self.strict(line) for line in result.stderr.splitlines()]
            self.assertEqual(records[0]["cost_usd"], None)

    def test_the_estimate_is_rounded_only_when_the_frame_shows_it(self):
        query = (QUERIES / "known-good.sql").read_text()
        reply = {"result": "```sql\n" + query + "```", "total_cost_usd": 0.00499}
        with tempfile.TemporaryDirectory() as scratch:
            document = self.strict(self.ask_json(scratch, reply).stdout)
            self.assertAlmostEqual(document["briefs"][0]["cost_usd"], 0.00499)
        with tempfile.TemporaryDirectory() as scratch:
            folder = Path(scratch) / "bin"
            env = self.stand_in(folder, reply)
            (folder / "duckdb").symlink_to(shutil.which("duckdb"))
            work = Path(scratch) / "work"
            work.mkdir()
            result = self.ruler("--ask", "1", cwd=work, env=env)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertEqual(
                result.stdout,
                "model_ruler.py --ask: ok\nbriefs:\n"
                "  columns-open    1/1 passed, 0.00 USD (host's estimate)\n"
                "  columns-stated  1/1 passed, 0.00 USD (host's estimate)\n",
            )

    def test_an_unreadable_query_file_is_a_json_refusal(self):
        with tempfile.TemporaryDirectory() as scratch:
            bad = Path(scratch) / "bad.sql"
            bad.write_bytes(b"\xff\xfe")
            refused = self.ruler("--json", "--score", str(bad))
            self.assertEqual(refused.returncode, 2, refused.stderr)
            document = json.loads(refused.stdout)
            self.assertIs(document["ok"], False)
            self.assertEqual(document["problem"]["title"], "the query file cannot be read")
            self.assertEqual(refused.stderr, "")

    def test_json_with_help_is_refused_in_both_orders(self):
        for arguments in (
            ("--json", "--help"),
            ("--help", "--json"),
            ("--json", "-hh"),
            ("-hh", "--json"),
        ):
            with self.subTest(arguments=arguments):
                refused = self.ruler(*arguments)
                self.assertEqual(refused.returncode, 2, refused.stderr)
                document = json.loads(refused.stdout)
                self.assertEqual(document["problem"]["title"], "--help is not a JSON document")
                self.assertEqual(refused.stderr, "")

    def test_an_overflowing_cost_total_is_unknown_in_both_streams(self):
        query = (QUERIES / "known-good.sql").read_text()
        reply = {"result": "```sql\n" + query + "```", "total_cost_usd": 1e308}
        with tempfile.TemporaryDirectory() as scratch:
            folder = Path(scratch) / "bin"
            env = self.stand_in(folder, reply)
            (folder / "duckdb").symlink_to(shutil.which("duckdb"))
            work = Path(scratch) / "work"
            work.mkdir()
            result = self.ruler("--json", "--ask", "2", cwd=work, env=env)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            document = self.strict(result.stdout)
            self.assertEqual(document["briefs"][0]["passes"], 2)
            self.assertIsNone(document["briefs"][0]["cost_usd"])
            self.assertEqual(document["briefs"][0]["unknown_cost"], 0)
            records = [self.strict(line) for line in result.stderr.splitlines()]
            self.assertEqual(records[0]["cost_usd"], 1e308)
        with tempfile.TemporaryDirectory() as scratch:
            folder = Path(scratch) / "bin"
            env = self.stand_in(folder, reply)
            (folder / "duckdb").symlink_to(shutil.which("duckdb"))
            work = Path(scratch) / "work"
            work.mkdir()
            result = self.ruler("--ask", "2", cwd=work, env=env)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertIn("cost unknown: the host's estimates overflow the total", result.stdout)

    def test_ask_logs_each_call_and_returns_a_briefs_document(self):
        query = (QUERIES / "known-good.sql").read_text()
        reply = {"result": "```sql\n" + query + "```", "total_cost_usd": 0.01}
        with tempfile.TemporaryDirectory() as scratch:
            folder = Path(scratch) / "bin"
            env = self.stand_in(folder, reply)
            (folder / "duckdb").symlink_to(shutil.which("duckdb"))
            work = Path(scratch) / "work"
            work.mkdir()
            result = self.ruler("--json", "--ask", "1", cwd=work, env=env)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            document = json.loads(result.stdout)
            self.assertEqual(list(document), ["schema_version", "ok", "command", "briefs"])
            self.assertEqual(document["command"], "model_ruler.py --ask")
            self.assertEqual(
                list(document["briefs"][0]),
                ["brief", "passes", "repeats", "cost_usd", "unknown_cost", "silent"],
            )
            self.assertEqual(document["briefs"][0]["passes"], 1)
            records = [json.loads(line) for line in result.stderr.splitlines()]
            self.assertEqual(len(records), 2)
            self.assertEqual(records[0]["level"], "info")
            self.assertEqual(records[0]["logger"], "model_ruler.py")
            self.assertEqual(records[0]["brief"], "columns-open")
            self.assertEqual(records[0]["run"], 1)
            self.assertEqual(records[0]["verdict"], "pass")
            self.assertEqual(records[0]["cost_usd"], 0.01)
