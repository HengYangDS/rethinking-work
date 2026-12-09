"""Exercise the synthetic teaching contracts through their installed native tools."""

import ast
import csv
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

EXERCISES = Path(__file__).resolve().parents[1] / "exercises"
CASES = EXERCISES / "cases"
SNAPSHOT = CASES / "historical-snapshot"
EXPORT = CASES / "export-regression"
API = CASES / "api-evolution"
SOURCE_SELECTION = CASES / "source-selection"
RECONCILIATION = CASES / "keyed-reconciliation"
MAPPING = CASES / "effective-date-mapping"
TWO_SOURCES = CASES / "two-source-differences"
MODEL_RULER = EXERCISES / "templates" / "eval" / "model_ruler.py"
QUERIES = MODEL_RULER.parent / "queries"


def run(case, *arguments, input=None, env=None):
    # A reader's own ~/.duckdbrc (a timer, a prompt) must not change what a check sees.
    if arguments[:1] == ("duckdb",):
        arguments = ("duckdb", "-no-init", *arguments[1:])
    return subprocess.run(
        arguments,
        cwd=case,
        input=input,
        stdin=subprocess.DEVNULL if input is None else None,
        capture_output=True,
        text=True,
        timeout=60,
        env=env,
        check=False,
    )


def csv_rows(text):
    return list(csv.reader(io.StringIO(text)))


class CompanionExercises(unittest.TestCase):
    def test_snapshot_differences_match_complete_expected_csv(self):
        result = run(
            SNAPSHOT,
            "duckdb",
            "-no-agent",
            "-csv",
            input=(SNAPSHOT / "reconcile.sql").read_text(),
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(
            csv_rows(result.stdout),
            csv_rows((SNAPSHOT / "expected-differences.csv").read_text()),
        )

    def test_quality_exceptions_match_complete_expected_csv(self):
        result = run(
            SNAPSHOT,
            "duckdb",
            "-no-agent",
            "-csv",
            input=(SNAPSHOT / "quality.sql").read_text(),
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(
            csv_rows(result.stdout),
            csv_rows((SNAPSHOT / "expected-quality.csv").read_text()),
        )

    def test_cutoff_preserves_values_and_universe_coverage(self):
        sql = (SNAPSHOT / "reconcile.sql").read_text()
        result = run(
            SNAPSHOT,
            "duckdb",
            "-no-agent",
            "-csv",
            input=sql + "\nSELECT security_id,return_bps FROM accepted ORDER BY security_id;\n",
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        rows = csv_rows(result.stdout)
        header = rows.index(["security_id", "return_bps"])
        accepted = rows[header + 1 :]
        self.assertEqual(accepted, [["S01", "0"], ["S02", "-100"], ["S03", "60"], ["S06", "40"]])
        universe = csv_rows((SNAPSHOT / "universe.csv").read_text())[1:]
        self.assertEqual((len(accepted), len(universe)), (4, 6))

    def test_original_export_fails_only_the_nonmissing_return_contract(self):
        result = run(
            EXPORT,
            sys.executable,
            "-B",
            "-m",
            "unittest",
            "-v",
            "test_export.py",
            env=os.environ | {"EXPORT_MODULE": "export_bug"},
        )
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertIn(
            "test_empty_input (test_export.ExportContract.test_empty_input) ... ok",
            result.stderr,
        )
        self.assertIn("FAIL: test_keeps_zero_and_negative_return", result.stderr)
        self.assertIn("Ran 2 tests", result.stderr)
        self.assertIn("FAILED (failures=1)", result.stderr)

    def test_fixed_export_passes_both_contracts(self):
        result = run(
            EXPORT,
            sys.executable,
            "-B",
            "-m",
            "unittest",
            "-v",
            "test_export.py",
            env=os.environ | {"EXPORT_MODULE": "export_fixed"},
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Ran 2 tests", result.stderr)
        self.assertTrue(result.stderr.rstrip().endswith("OK"), result.stderr)

    def test_structural_search_finds_the_selected_expression(self):
        result = run(
            EXPORT,
            "ast-grep",
            "run",
            "--lang",
            "python",
            "--pattern",
            'row["return_bps"]',
            "--json=compact",
            "export_bug.py",
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        matches = json.loads(result.stdout)
        self.assertEqual(len(matches), 1)
        self.assertEqual(matches[0]["text"], 'row["return_bps"]')
        self.assertEqual(Path(matches[0]["file"]).name, "export_bug.py")

    def test_removed_api_path_is_a_breaking_change(self):
        result = run(
            API,
            "oasdiff",
            "breaking",
            "openapi-before.yaml",
            "openapi-after.yaml",
            "--format",
            "json",
            "--allow-external-refs=false",
            "--fail-on",
            "ERR",
        )
        self.assertEqual(result.returncode, 1, result.stderr)
        findings = json.loads(result.stdout)
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["id"], "api-path-removed-without-deprecation")
        self.assertEqual(
            (findings[0]["operation"], findings[0]["path"]),
            ("GET", "/research-snapshot"),
        )

    def test_unchanged_api_is_the_control(self):
        result = run(
            API,
            "oasdiff",
            "breaking",
            "openapi-before.yaml",
            "openapi-before.yaml",
            "--format",
            "json",
            "--allow-external-refs=false",
            "--fail-on",
            "ERR",
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout), [])

    def test_explicit_utc_cutoff_is_independent_of_session_timezone(self):
        for timezone in ("UTC", "Asia/Shanghai"):
            with self.subTest(timezone=timezone):
                result = run(
                    SNAPSHOT,
                    "duckdb",
                    "-no-agent",
                    "-csv",
                    input=f"SET TimeZone='{timezone}';\n"
                    "SELECT TIMESTAMPTZ '2026-11-02 05:00:00+00' "
                    "<= TIMESTAMPTZ '2026-11-02 09:00:00+00' AS eligible;\n",
                )
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(csv_rows(result.stdout), [["eligible"], ["true"]])

    def test_naive_cutoff_changes_the_teaching_answer(self):
        for timezone, expected in (("UTC", "true"), ("Asia/Shanghai", "false")):
            with self.subTest(timezone=timezone):
                result = run(
                    SNAPSHOT,
                    "duckdb",
                    "-no-agent",
                    "-csv",
                    input=f"SET TimeZone='{timezone}';\n"
                    "SELECT TIMESTAMPTZ '2026-11-02 05:00:00+00' "
                    "<= TIMESTAMP '2026-11-02 09:00:00' AS eligible;\n",
                )
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(csv_rows(result.stdout), [["eligible"], [expected]])

    def test_snapshot_values_agree_in_both_session_timezones(self):
        for timezone in ("UTC", "Asia/Shanghai"):
            with self.subTest(timezone=timezone):
                result = run(
                    SNAPSHOT,
                    "duckdb",
                    "-no-agent",
                    "-csv",
                    input=f"SET TimeZone='{timezone}';\n"
                    + (SNAPSHOT / "reconcile.sql").read_text(),
                )
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(
                    csv_rows(result.stdout),
                    csv_rows((SNAPSHOT / "expected-differences.csv").read_text()),
                )

    def test_source_selection_changes_only_when_decisive_evidence_changes(self):
        sql = (SOURCE_SELECTION / "source-selection.sql").read_text()
        cases = (
            ("", [["new_vendor", "5"]]),
            (
                "UPDATE candidates SET covered_securities=6 WHERE source_id='incumbent';",
                [["incumbent", "1"]],
            ),
            (
                "UPDATE candidates SET use_allowed=false WHERE source_id='new_vendor';",
                [],
            ),
        )
        for evidence, expected in cases:
            with self.subTest(evidence=evidence):
                result = run(
                    SOURCE_SELECTION,
                    "duckdb",
                    "-no-agent",
                    "-csv",
                    input=sql
                    + evidence
                    + "\nSELECT source_id, onboarding_days FROM selected ORDER BY source_id;\n",
                )
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(
                    csv_rows(result.stdout),
                    [["source_id", "onboarding_days"]] + expected,
                )

    def test_equal_totals_do_not_hide_swapped_entity_values(self):
        result = run(
            RECONCILIATION,
            "duckdb",
            "-no-agent",
            "-csv",
            input=(RECONCILIATION / "entity-reconciliation.sql").read_text(),
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(
            csv_rows(result.stdout),
            [
                [
                    "entity_id",
                    "expected_value",
                    "observed_value",
                    "observed_minus_expected",
                ],
                ["E01", "6000", "4000", "-2000"],
                ["E02", "4000", "6000", "2000"],
            ],
        )
        for filename in ("entity-expected.csv", "entity-observed.csv"):
            with (RECONCILIATION / filename).open() as source:
                values = list(csv.DictReader(source))
            self.assertEqual((len(values), sum(int(row["value"]) for row in values)), (2, 10000))

    def test_mapping_uses_event_time_and_excludes_the_old_boundary(self):
        sql = (MAPPING / "entity-mapping.sql").read_text()
        result = run(MAPPING, "duckdb", "-no-agent", "-csv", input=sql)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(
            csv_rows(result.stdout),
            [
                ["event_id", "owner_id", "mapping_status"],
                ["EV01", "OWNER_A", "resolved"],
                ["EV02", "OWNER_B", "resolved"],
                ["EV03", "NULL", "unmapped"],
            ],
        )

    def test_session_query_reproduces_the_first_batch_and_the_universe(self):
        sql = (SNAPSHOT / "session" / "query.sql").read_text()
        batch_filter = "    WHERE security_id IN ('S01', 'S02', 'S03')\n"
        self.assertEqual(sql.count(batch_filter), 1)
        expected = {
            "S01": ("0", "5"),
            "S02": ("-100", "-80"),
            "S03": ("60", "60"),
            "S04": ("NULL", "NULL"),
            "S05": ("NULL", "20"),
            "S06": ("40", "NULL"),
        }
        for query, securities in (
            (sql, ["S01", "S02", "S03"]),
            (sql.replace(batch_filter, ""), sorted(expected)),
        ):
            with self.subTest(securities=securities):
                result = run(SNAPSHOT, "duckdb", "-no-agent", "-csv", input=query)
                self.assertEqual(result.returncode, 0, result.stderr)
                header, *rows = csv_rows(result.stdout)
                value = header.index("pit_return_bps")
                snapshot = header.index("snapshot_return_bps")
                self.assertEqual(
                    {row[0]: (row[value], row[snapshot]) for row in rows},
                    {security: expected[security] for security in securities},
                )

    def test_agent_instructions_match_the_pack(self):
        text = (EXERCISES / "AGENTS.md").read_text()
        for name in (
            "cases",
            "templates",
            "assessment/transfer-cases.zh.md",
            "assessment/*-cases.zh.md",
        ):
            with self.subTest(name=name):
                self.assertIn(name, text)
                self.assertTrue(any(EXERCISES.glob(name)))

    def test_every_question_has_its_reference_view(self):
        def headings(path):
            return [
                line
                for line in path.read_text(encoding="utf-8").splitlines()
                if line.startswith("### ")
            ]

        views = sorted((EXERCISES / "assessment").glob("*-views.zh.md"))
        self.assertTrue(views)
        for view in views:
            with self.subTest(view=view.name):
                cases = view.with_name(view.name.replace("-views.", "-cases."))
                self.assertTrue(headings(cases))
                self.assertEqual(headings(view), headings(cases))

    def query(self, folder, name):
        result = run(folder, "duckdb", "-no-agent", "-csv", input=(folder / name).read_text())
        self.assertEqual(result.returncode, 0, result.stderr)
        return csv_rows(result.stdout)

    def test_every_two_source_difference_has_one_class(self):
        classes = self.query(TWO_SOURCES, "classify.sql")
        self.assertEqual(
            classes, csv_rows((TWO_SOURCES / "expected-difference-classes.csv").read_text())
        )
        differences = self.query(TWO_SOURCES, "compare.sql")
        self.assertEqual(sum(int(row[1]) for row in classes[1:]), len(differences) - 1)
        # The exercise needs each kind of difference: one side only, an empty value, two values, and
        # a row that no convention accounts for.
        self.assertEqual(
            {row[4] for row in differences[1:]}, {"only_in_a", "empty_in_b", "values_differ"}
        )
        self.assertIn("unexplained", {row[0] for row in classes[1:]})

    def test_generated_inputs_equal_what_their_generator_writes(self):
        generators = sorted(CASES.glob("*/make_inputs.py"))
        self.assertIn(TWO_SOURCES / "make_inputs.py", generators)
        for generator in generators:
            with tempfile.TemporaryDirectory() as written:
                made = run(written, sys.executable, "-I", "-B", str(generator), ".")
                self.assertEqual(made.returncode, 0, made.stderr)
                files = [path for path in Path(written).rglob("*") if path.is_file()]
                self.assertTrue(files, generator)
                for path in files:
                    name = path.relative_to(written)
                    with self.subTest(case=generator.parent.name, name=str(name)):
                        self.assertEqual(path.read_bytes(), (generator.parent / name).read_bytes())

    def test_the_conventions_predict_the_next_batch(self):
        following = TWO_SOURCES / "next"
        observed = self.query(following, "observe.sql")
        self.assertEqual(
            observed, csv_rows((following / "expected-next-differences.csv").read_text())
        )
        self.assertEqual(self.query(following, "predict.sql"), observed)
        self.assertEqual(
            {row[2] for row in observed[1:]}, {"only_in_a", "empty_in_b", "values_differ"}
        )

    def ruler(self, *arguments, cwd=SNAPSHOT, env=None):
        ruler = (sys.executable, "-I", "-B", str(MODEL_RULER), "--case", str(SNAPSHOT))
        return run(cwd, *ruler, *arguments, env=env)

    def test_model_ruler_tells_each_tasks_known_queries_apart(self):
        result = self.ruler("--check")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        for task, (standard, good, bad) in self.ruler_assignment("TASKS").items():
            with self.subTest(task=task):
                self.assertIn(f"{task:<12}known-bad   fail  (rows differ;", result.stdout)
                for name, code in ((good, 0), (bad, 1)):
                    scored = self.ruler("--task", task, "--score", str(QUERIES / name))
                    self.assertEqual(scored.returncode, code, scored.stdout + scored.stderr)
        # The briefs are written for differences; with no host on PATH a call cannot be made.
        refused = self.ruler("--task", "values", "--ask", "1", env={**os.environ, "PATH": ""})
        self.assertIn("written for the differences task", refused.stderr)

    def test_model_ruler_scores_the_query_inside_an_answer(self):
        query = (MODEL_RULER.parent / "queries" / "known-good.sql").read_text()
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

    def test_model_ruler_gives_a_returned_query_the_tables_only(self):
        # Without the ruler's safe mode the first query prints the expected file and would pass.
        # Safe mode still allows a write under .tmp in the working directory, which is why the
        # ruler runs a query in a directory of its own.
        expected = (SNAPSHOT / "expected-differences.csv").as_posix()
        before = sorted(path.name for path in SNAPSHOT.iterdir())
        with tempfile.TemporaryDirectory() as scratch:
            # The command would leave a file where this test can see it, outside the ruler's
            # own directory, which is removed after each query.
            started = Path(scratch) / "started.txt"
            attempts = (
                f"SELECT * FROM read_csv('{expected}', all_varchar = true, nullstr = '')",
                f"COPY universe TO '{SNAPSHOT.as_posix()}/copied.csv'",
                "EXPORT DATABASE '.tmp'",
                f".shell touch '{started.as_posix()}'",
            )
            for number, sql in enumerate(attempts):
                with self.subTest(sql=sql):
                    query = Path(scratch) / f"attempt-{number}.sql"
                    query.write_text(sql + "\n")
                    self.assertEqual(self.ruler("--score", str(query)).returncode, 1)
            self.assertFalse(started.exists())
        self.assertEqual(sorted(path.name for path in SNAPSHOT.iterdir()), before)

    def stand_in(self, folder, reply):
        """A host on PATH that answers every call with `reply` and counts the calls, beside
        DuckDB; nothing else is on PATH, so no real host can be reached."""
        folder.mkdir()
        if reply is not None:
            (folder / "reply.json").write_text(json.dumps(reply))
            host = folder / "claude"
            host.write_text(
                '#!/bin/sh\necho call >> "${0%/*}/calls"\nexec /bin/cat "${0%/*}/reply.json"\n'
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

    def test_model_ruler_asks_a_stand_in_host_and_scores_its_answers(self):
        query = (MODEL_RULER.parent / "queries" / "known-good.sql").read_text()
        reply = {"result": "```sql\n" + query + "```", "total_cost_usd": 0.01}
        with tempfile.TemporaryDirectory() as scratch:
            result, runs, calls = self.ask(scratch, reply)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertEqual(calls, 2)
            rows = list(csv.reader(io.StringIO((runs / "results.tsv").read_text()), delimiter="\t"))
            self.assertEqual([row[2:4] for row in rows[1:]], [["pass", "same as expected"]] * 2)

    def test_model_ruler_keeps_the_hosts_reason_for_no_answer(self):
        reply = {"is_error": True, "result": "Not logged in"}
        with tempfile.TemporaryDirectory() as scratch:
            result, runs, calls = self.ask(scratch, reply)
            self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
            self.assertEqual(calls, 2)
            self.assertIn("no answer from the host: Not logged in", result.stdout)
            self.assertIn("1 without an answer", result.stdout)

    def test_model_ruler_spends_nothing_when_a_program_is_missing(self):
        query = (MODEL_RULER.parent / "queries" / "known-good.sql").read_text()
        for reply, with_duckdb in ((None, True), ({"result": query}, False)):
            with self.subTest(host=reply is not None, duckdb=with_duckdb):
                with tempfile.TemporaryDirectory() as scratch:
                    result, runs, calls = self.ask(scratch, reply, with_duckdb)
                    self.assertEqual(result.returncode, 2, result.stdout + result.stderr)
                    self.assertEqual(calls, 0)
                    self.assertFalse(runs.exists())

    def test_model_ruler_briefs_describe_the_tables_it_loads(self):
        loaded = {
            table: re.findall(r"'(\w+)': '(\w+)'", columns)
            for table, (_, columns) in self.ruler_assignment("TABLES").items()
        }
        for brief in sorted((MODEL_RULER.parent / "briefs").glob("*.txt")):
            with self.subTest(brief=brief.name):
                described = {
                    table: [tuple(column.split()) for column in columns.split(", ")]
                    for table, columns in re.findall(r"(\w+)\(([^)]*)\)", brief.read_text())
                }
                self.assertEqual(described, loaded)

    def ruler_assignment(self, name):
        # Read, not imported: an import would write bytecode under exercises/, which the
        # publication inputs test reads as text.
        for node in ast.parse(MODEL_RULER.read_text()).body:
            if isinstance(node, ast.Assign) and getattr(node.targets[0], "id", "") == name:
                return ast.literal_eval(node.value)
        self.fail(f"model_ruler.py has no {name}")

    def test_overlapping_mapping_is_reported_not_arbitrarily_selected(self):
        sql = (MAPPING / "entity-mapping.sql").read_text()
        setup, query = sql.split("-- Resolve event ownership", 1)
        result = run(
            MAPPING,
            "duckdb",
            "-no-agent",
            "-csv",
            input=setup + "INSERT INTO mappings VALUES ('PAT01', 'OWNER_C', "
            "TIMESTAMPTZ '2024-01-01 00:00:00+00', TIMESTAMPTZ '2025-01-01 00:00:00+00');\n"
            + query,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(csv_rows(result.stdout)[1], ["EV01", "NULL", "ambiguous"])


if __name__ == "__main__":
    unittest.main()
