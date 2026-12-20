"""The answers the book and the pack print for a changed input or a saved query, run again.

Each changed input is made on a temporary copy of its case, never on the shipped data, whose counts
the book prints. This module is not in the practice pack: one case reads a query from book/.
"""

import re
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

from test_exercises import EXPORT, RECONCILIATION, SNAPSHOT, TWO_SOURCES, csv_rows, run

ROOT = Path(__file__).resolve().parents[1]
OBSERVATIONS = "source-observations.csv"
EVENTS = "reference-events.csv"


def rows(case, query, *arguments):
    """The query's rows without the header, run in `case` as the reader runs it."""
    sql = (case / query).read_text() if query else None
    result = run(case, "duckdb", "-no-agent", "-csv", *arguments, input=sql)
    if result.returncode != 0:
        raise AssertionError(result.stderr)
    return csv_rows(result.stdout)[1:]


# (case, the file changed and how, the query, the rows the answer is about, the answer).
CHANGED = (
    # Transfer case 一: row 7 at 65 is the one taken, and swapping the two returns clears S03.
    (
        SNAPSHOT,
        {OBSERVATIONS: lambda t: t.replace("2,60\n8,", "2,65\n8,")},
        "reconcile.sql",
        "S03",
        [["S03", "65", "60", "value_mismatch", "-5"]],
    ),
    (
        SNAPSHOT,
        {OBSERVATIONS: lambda t: t.replace("2,60\n7,", "2,65\n7,")},
        "reconcile.sql",
        "S03",
        [],
    ),
    # A revision ingested at the cutoff is available ("不晚于"); an empty later revision stays
    # empty, with no fallback to the earlier value, so S06 is no longer a difference.
    (
        SNAPSHOT,
        {
            OBSERVATIONS: lambda t: (
                t
                + "12,S03,2026-10-30,2026-11-01T08:00:00Z,2026-11-02T09:00:00Z,3,70\n"
                + "13,S06,2026-10-30,2026-11-01T08:00:00Z,2026-11-01T08:05:00Z,2,\n"
            )
        },
        "reconcile.sql",
        ("S03", "S06"),
        [["S03", "70", "60", "value_mismatch", "-10"]],
    ),
    # A key on one side only is a row of its own, its difference taken against zero.
    (
        RECONCILIATION,
        {"entity-observed.csv": lambda t: t + "E03,500\n"},
        "entity-reconciliation.sql",
        "E03",
        [["E03", "NULL", "500", "500"]],
    ),
    # A security absent from B is explained only by its delisting, through its last trading day.
    (
        TWO_SOURCES,
        {EVENTS: lambda t: t.replace("T07,delisting,2026-03-06", "T07,delisting,2026-03-04")},
        "classify.sql",
        "not_on_b_list",
        [["not_on_b_list", "3", "1", "2026-03-02", "2026-03-04"]],
    ),
    (
        TWO_SOURCES,
        {EVENTS: lambda t: t.replace("T07,delisting", "T07,listing")},
        "classify.sql",
        "not_on_b_list",
        [],
    ),
)


class PrintedAnswers(unittest.TestCase):
    def test_answers_on_a_changed_input(self):
        for case, change, query, keys, expected in CHANGED:
            with self.subTest(case=case.name, expected=expected):
                with tempfile.TemporaryDirectory() as folder:
                    root = Path(folder) / case.name
                    shutil.copytree(case, root)
                    for name, edit in change.items():
                        (root / name).write_text(edit((root / name).read_text()))
                    found = [row for row in rows(root, query) if row[0] in keys]
                    self.assertEqual(found, expected)

    def test_the_review_chapters_wrong_query(self):
        # It loses S01 and S02, keeps the out-of-scope S99 and leaves S04 empty.
        chapter = (ROOT / "book/parts/practice-collaborating.typ").read_text()
        (wrong,) = re.findall(r"存为 `wrong.sql`：\n\n```sql\n(.*?)```", chapter, re.S)
        result = run(SNAPSHOT, "duckdb", "-no-agent", "-csv", input=wrong)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(
            [(row[0], row[2]) for row in csv_rows(result.stdout)[1:]],
            [("S03", "60"), ("S04", "NULL"), ("S06", "40"), ("S99", "30")],
        )

    def test_the_light_models_saved_query(self):
        # Loaded as session/README.md loads it, the first three securities agree with the answer,
        # and S05, with no version available at the cutoff, keeps its event date.
        tables = (
            "CREATE TABLE universe AS SELECT * FROM read_csv('universe.csv');",
            f"CREATE TABLE source_observations AS SELECT * FROM read_csv('{OBSERVATIONS}', "
            "types={'published_at': 'VARCHAR', 'ingested_at': 'VARCHAR'});",
            ".read session/control/model-light-query.sql",
        )
        found = rows(SNAPSHOT, None, *(part for step in tables for part in ("-c", step)))
        self.assertEqual(
            [(row[0], row[2]) for row in found],
            [("S01", "0"), ("S02", "-100"), ("S03", "60"), ("S04", "NULL"), ("S05", "NULL")]
            + [("S06", "40")],
        )
        self.assertEqual({row[1] for row in found}, {"2026-10-30"})

    def test_the_exports_of_rows_read_as_strings(self):
        # Transfer case 二: every value is a string; the old export keeps three rows, the new four.
        values = "[{'return_bps': v} for v in ('0', '50', '-100', '')]"
        for module, count in (("export_bug", "3"), ("export_fixed", "4")):
            with self.subTest(module=module):
                code = f"import {module}; print(len({module}.export_rows({values})))"
                result = run(EXPORT, sys.executable, "-B", "-c", code)
                self.assertEqual(
                    (result.returncode, result.stdout.strip()), (0, count), result.stderr
                )


if __name__ == "__main__":
    unittest.main()
