"""Exercise the synthetic teaching contracts through their installed native tools."""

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
            env=os.environ | {"EXPORT_MODULE": "export_bug", "PYTHON_COLORS": "0"},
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
            env=os.environ | {"EXPORT_MODULE": "export_fixed", "PYTHON_COLORS": "0"},
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Ran 2 tests", result.stderr)
        self.assertTrue(result.stderr.rstrip().endswith("OK"), result.stderr)

    def test_the_export_checks_pass_under_a_forced_colour_environment(self):
        for method in (
            "test_original_export_fails_only_the_nonmissing_return_contract",
            "test_fixed_export_passes_both_contracts",
        ):
            with self.subTest(method=method):
                result = run(
                    EXERCISES.parent,
                    sys.executable,
                    "-B",
                    "-m",
                    "unittest",
                    f"tests.test_exercises.CompanionExercises.{method}",
                    env=os.environ | {"FORCE_COLOR": "1"},
                )
                self.assertEqual(result.returncode, 0, result.stderr)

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

    def test_a_cutoff_read_as_a_naive_timestamp_shows_in_shanghai(self):
        # Between Shanghai's 09:00 read as a naive local time (01:00 UTC) and the UTC cutoff lies
        # 05:00 UTC. A revision published then is accepted at the cutoff in both zones, and its
        # value differs from the snapshot's, so S03 joins the differences.
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            for name in (
                "reconcile.sql",
                "source-observations.csv",
                "universe.csv",
                "research-snapshot.csv",
            ):
                shutil.copy2(SNAPSHOT / name, root / name)
            with (root / "source-observations.csv").open("a", encoding="utf-8") as rows:
                rows.write("99,S03,2026-10-30,2026-11-02T05:00:00Z,2026-11-02T05:05:00Z,2,999\n")
            plain = csv_rows((SNAPSHOT / "expected-differences.csv").read_text())
            answers = {}
            for timezone in ("UTC", "Asia/Shanghai"):
                with self.subTest(timezone=timezone):
                    result = run(
                        root,
                        "duckdb",
                        "-no-agent",
                        "-csv",
                        input=f"SET TimeZone='{timezone}';\n"
                        + (root / "reconcile.sql").read_text(),
                    )
                    self.assertEqual(result.returncode, 0, result.stderr)
                    answers[timezone] = csv_rows(result.stdout)
            revised = ["S03", "999", "60", "value_mismatch", "-939"]
            self.assertEqual(answers["UTC"], [*plain[:3], revised, *plain[3:]])
            self.assertEqual(answers["Asia/Shanghai"], answers["UTC"])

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
                self.assertEqual(len(rows), len(securities), "a security appears twice")
                value = header.index("pit_return_bps")
                snapshot = header.index("snapshot_return_bps")
                self.assertEqual(
                    {row[0]: (row[value], row[snapshot]) for row in rows},
                    {security: expected[security] for security in securities},
                )

    def test_agent_instructions_match_the_pack(self):
        text = (EXERCISES / "AGENTS.md").read_text(encoding="utf-8")
        for name in (
            "cases",
            "templates",
            "assessment/transfer-cases.zh.md",
            "assessment/*-cases.zh.md",
        ):
            with self.subTest(name=name):
                self.assertIn(name, text)
                self.assertTrue(any(EXERCISES.glob(name)))

    def test_the_instructions_are_read_in_utf8_under_a_non_utf8_locale(self):
        locale = {"LC_ALL": "C", "LANG": "C", "PYTHONCOERCECLOCALE": "0", "PYTHONUTF8": "0"}
        result = run(
            EXERCISES.parent,
            sys.executable,
            "-B",
            "-m",
            "unittest",
            "tests.test_exercises.CompanionExercises.test_agent_instructions_match_the_pack",
            env=os.environ | locale,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue(result.stderr.rstrip().endswith("OK"), result.stderr)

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
        for cases in sorted((EXERCISES / "assessment").glob("*-cases.zh.md")):
            text = cases.read_text(encoding="utf-8")
            for name in re.findall(r"[\w-]+-views\.zh\.md", text):
                with self.subTest(cases=cases.name, view=name):
                    self.assertTrue((cases.parent / name).is_file(), f"{name} is missing")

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
                expected = set()
                for sql in generator.parent.rglob("*.sql"):
                    text = sql.read_text(encoding="utf-8")
                    for name in re.findall(r"read_csv\('([^']+)'", text):
                        expected.add(((sql.parent / name).relative_to(generator.parent)).as_posix())
                if expected:
                    self.assertEqual(
                        {path.relative_to(written).as_posix() for path in files},
                        expected,
                        "the generator writes another set than the queries read",
                    )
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
