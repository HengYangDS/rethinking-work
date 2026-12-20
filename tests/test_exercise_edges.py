"""Each exercise query on a copy of its case holding the edge row that once changed its answer.

A NULL on one side, a duplicate key, an empty value or another event date: each test fails on the
query before the 2026-12-20 corrections and passes after them.
"""

import shutil
import tempfile
import unittest
from pathlib import Path

from test_exercises import MAPPING, SNAPSHOT, TWO_SOURCES, csv_rows, run


def append(*rows):
    return lambda text: text + "".join(f"{row}\n" for row in rows)


class EdgeRows(unittest.TestCase):
    """Each query on a copy of its case that holds the row which once changed its answer: a NULL
    on one side, a duplicate key, an empty value or another event date."""

    def answer(self, case, edits, sql, prefix=""):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder) / case.name
            shutil.copytree(case, root)
            for name, edit in edits.items():
                path = root / name
                path.write_text(edit(path.read_text(encoding="utf-8")), encoding="utf-8")
            result = run(
                root, "duckdb", "-no-agent", "-csv", input=prefix + (root / sql).read_text()
            )
        self.assertEqual(result.returncode, 0, result.stderr)
        return csv_rows(result.stdout)

    def test_a_mapping_without_an_owner_still_makes_an_overlap_ambiguous(self):
        rows = self.answer(
            MAPPING,
            {"entity-mappings.csv": append("PAT01,,2024-01-01T00:00:00Z,2024-07-01T00:00:00Z")},
            "entity-mapping.sql",
        )
        self.assertEqual(rows[1], ["EV01", "NULL", "ambiguous"])

    def test_duplicate_and_other_date_rows_leave_both_snapshot_answers_unchanged(self):
        edits = {
            "universe.csv": append("S05"),
            "research-snapshot.csv": append("S01,2026-10-30,5"),
            "source-observations.csv": append(
                "12,S98,2026-10-29,2026-10-29T18:00:00Z,2026-10-29T18:05:00Z,1,30"
            ),
        }
        for sql, expected in (
            ("quality.sql", "expected-quality.csv"),
            ("reconcile.sql", "expected-differences.csv"),
        ):
            with self.subTest(sql=sql):
                self.assertEqual(
                    self.answer(SNAPSHOT, edits, sql),
                    csv_rows((SNAPSHOT / expected).read_text()),
                )

    def test_a_close_empty_in_a_is_named_so(self):
        rows = self.answer(
            TWO_SOURCES,
            {
                "source-a.csv": lambda text: text.replace(
                    "T01,2026-03-02,16.9490", "T01,2026-03-02,"
                )
            },
            "compare.sql",
        )
        self.assertIn(["T01", "2026-03-02", "NULL", "16.9500", "empty_in_a"], rows)

    def test_the_session_query_reads_its_own_dates_and_the_point_in_time_row(self):
        other_date = "12,S06,2026-10-29,2026-10-29T18:00:00Z,2026-10-29T18:05:00Z,1,70"
        rows = self.answer(
            SNAPSHOT, {"source-observations.csv": append(other_date)}, "session/query.sql"
        )[1:]
        self.assertEqual(
            [row[:2] for row in rows], [[s, "2026-10-30"] for s in ("S01", "S02", "S03")]
        )
        # S04's latest available version holds no value and the snapshot has no row; S05 has no
        # version available at the cutoff and the snapshot holds a value.
        full = self.session_comparison({})
        self.assertEqual(full["S04"], "match: null, no snapshot row")
        self.assertEqual(full["S05"], "DIFF: snapshot has a value, point-in-time has no version")
        # The same two cases against a snapshot that holds a null row keep apart: no version
        # available, and an available version whose value is null.
        no_version = self.session_comparison(
            {
                "research-snapshot.csv": lambda text: text.replace(
                    "S05,2026-10-30,20", "S05,2026-10-30,"
                )
            }
        )
        self.assertEqual(no_version["S05"], "match: no version, snapshot null row")
        both_nulls = self.session_comparison({"research-snapshot.csv": append("S04,2026-10-30,")})
        self.assertEqual(both_nulls["S04"], "match: null in both")

    def session_comparison(self, edits):
        """The whole-universe session comparison label per security, edits applied to the case."""
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder) / SNAPSHOT.name
            shutil.copytree(SNAPSHOT, root)
            for name, edit in edits.items():
                path = root / name
                path.write_text(edit(path.read_text(encoding="utf-8")), encoding="utf-8")
            sql = (
                (root / "session" / "query.sql")
                .read_text()
                .replace("    WHERE security_id IN ('S01', 'S02', 'S03')\n", "")
            )
            result = run(root, "duckdb", "-no-agent", "-csv", input=sql)
        self.assertEqual(result.returncode, 0, result.stderr)
        header, *rows = csv_rows(result.stdout)
        return {row[0]: row[header.index("comparison")] for row in rows}


if __name__ == "__main__":
    unittest.main()
