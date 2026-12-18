"""Hold the writer of the review record to what the acceptance guide asks of it.

`publication/acceptance/record.py` appends a reviewer's fields as written and puts a release
reading in place of the last one, removing the reviews read before the head's `book/` tree was
first reviewed; a refusal writes nothing. The cases run it as a subprocess on a scratch Git
repository, as the proof's tests run the diagnostics module.
"""

import os
import subprocess
import sys
import tempfile
import tomllib
import unittest
from pathlib import Path

from edition import QUIET, ROOT

MODULE = ROOT / "publication/acceptance/record.py"
HEADER = "# The record's header, kept as it is.\n"


def entry(kind, **fields):
    """One entry as the record writes it: its table line, then one `key = value` line per field."""
    lines = [f"[[{kind}]]"]
    for name, value in fields.items():
        lines.append(
            f"{name} = {value}"
            if name in ("read", "settled", "declined")
            else f'{name} = "{value}"'
        )
    return "\n".join(lines)


class RecordWriter(unittest.TestCase):
    def setUp(self):
        workspace = ROOT / "build/runtime/work"
        workspace.mkdir(parents=True, exist_ok=True)
        scratch = tempfile.TemporaryDirectory(prefix="record-", dir=workspace)
        self.addCleanup(scratch.cleanup)
        self.root = Path(scratch.name)
        (self.root / "book").mkdir()
        (self.root / "book/main.typ").write_text("text\n")
        (self.root / "VERSION").write_text("1.2.3\n")
        self.environment = {
            **os.environ,
            "GIT_CONFIG_GLOBAL": os.devnull,
            "GIT_CONFIG_NOSYSTEM": "1",
            "GIT_AUTHOR_NAME": "t",
            "GIT_AUTHOR_EMAIL": "t@example.invalid",
            "GIT_COMMITTER_NAME": "t",
            "GIT_COMMITTER_EMAIL": "t@example.invalid",
        }
        self.git("init", "--quiet")
        self.git("add", ".")
        self.git(
            "-c",
            "user.name=t",
            "-c",
            "user.email=t@example.invalid",
            "-c",
            "commit.gpgsign=false",
            "commit",
            "--quiet",
            "-m",
            "base",
        )
        self.book = self.git("rev-parse", "HEAD:book").stdout.strip()
        self.old = entry(
            "reading",
            book="0" * 40,
            subject="aaaaaaa",
            read="2026-01-01T00:00:00+08:00",
            settled=0,
            declined=0,
        )
        self.ours = entry(
            "reading",
            book=self.book,
            subject="bbbbbbb",
            read="2026-02-01T00:00:00+08:00",
            settled=0,
            declined=0,
        )
        # Read later than `ours` though its local date is earlier: the bound compares times.
        self.west = entry(
            "reading",
            book="2" * 40,
            subject="ccccccc",
            read="2026-01-31T23:30:00-01:00",
            settled=0,
            declined=0,
        )
        self.later = entry(
            "commands",
            book=self.book,
            subject=self.git("rev-parse", "--short", "HEAD").stdout.strip(),
            read="2026-03-01T00:00:00+08:00",
            settled=1,
            declined=0,
        )
        self.last = entry(
            "release", version="1.2.2", read="2025-12-01T00:00:00+08:00", settled=0, declined=0
        )
        self.record = self.root / "publication/acceptance/reviews.toml"
        self.record.parent.mkdir(parents=True)
        self.record.write_text(
            HEADER + "\n" + "\n\n".join([self.last, self.old, self.ours, self.west]) + "\n"
        )

    def git(self, *args):
        return subprocess.run(
            ["git", "-C", str(self.root), *args],
            check=True,
            env=self.environment,
            **QUIET,
        )

    def run_writer(self, kind, fields):
        given = self.root / "fields.toml"
        given.write_text(fields + "\n")
        return subprocess.run(
            [sys.executable, "-I", str(MODULE), "--root", str(self.root), kind, str(given)],
            check=False,
            env=self.environment,
            **QUIET,
        )

    def test_a_review_is_appended_as_written_and_the_rest_kept(self):
        before = self.record.read_text()
        written = self.run_writer("review", self.later)
        self.assertEqual(written.returncode, 0, written.stderr)
        self.assertEqual(self.record.read_text(), before + "\n" + self.later + "\n")
        self.assertEqual(len(tomllib.loads(self.record.read_text())["commands"]), 1)

    def test_a_release_replaces_the_last_and_drops_the_reviews_before_the_trees(self):
        self.run_writer("review", self.later)
        reading = entry(
            "release", version="1.2.3", read="2026-04-01T00:00:00+08:00", settled=0, declined=0
        )
        written = self.run_writer("release", reading)
        self.assertEqual(written.returncode, 0, written.stderr)
        self.assertEqual(
            self.record.read_text(),
            HEADER + "\n" + "\n\n".join([reading, self.ours, self.west, self.later]) + "\n",
        )

    def test_a_record_without_a_header_keeps_one_release(self):
        self.record.write_text("\n\n".join([self.last, self.ours]) + "\n")
        reading = entry(
            "release", version="1.2.3", read="2026-04-01T00:00:00+08:00", settled=0, declined=0
        )
        written = self.run_writer("release", reading)
        self.assertEqual(written.returncode, 0, written.stderr)
        self.assertEqual(self.record.read_text(), "\n\n".join([reading, self.ours]) + "\n")

    def test_a_refusal_writes_nothing(self):
        before = self.record.read_text()
        other_kind = entry(
            "release", version="1.2.3", read="2026-04-01T00:00:00+08:00", settled=0, declined=0
        )
        other_version = entry(
            "release", version="1.2.4", read="2026-04-01T00:00:00+08:00", settled=0, declined=0
        )
        cases = {
            "review of another kind": ("review", other_kind),
            "review with a comment": ("review", self.later + "\n# a reviewer's words"),
            "review fields that are not an array of tables": ("review", "commands = { a = 1 }"),
            "release of another version": ("release", other_version),
            "release of two tables": ("release", other_kind + "\n\n" + other_kind),
            "release fields that are a plain list": ("release", "release = [1]"),
            "release fields that are an empty list": ("release", "release = []"),
            "release fields that are not TOML": ("release", "[[release\ntitle = "),
        }
        for name, (kind, fields) in cases.items():
            with self.subTest(name):
                refused = self.run_writer(kind, fields)
                self.assertEqual(refused.returncode, 2, refused.stderr)
                self.assertEqual(self.record.read_text(), before)

    def test_an_indented_entry_is_read_and_written_out_unindented(self):
        indented = "  " + self.ours
        self.record.write_text(
            HEADER + "\n" + "\n\n".join([self.last, self.old, indented, self.west]) + "\n"
        )
        written = self.run_writer("review", self.later)
        self.assertEqual(written.returncode, 0, written.stderr)
        self.assertEqual(
            self.record.read_text(),
            HEADER
            + "\n"
            + "\n\n".join([self.last, self.old, self.ours, self.west, self.later])
            + "\n",
        )

    def test_the_record_is_replaced_by_a_rename(self):
        before = self.record.stat().st_ino
        written = self.run_writer("review", self.later)
        self.assertEqual(written.returncode, 0, written.stderr)
        self.assertNotEqual(self.record.stat().st_ino, before)
        self.assertEqual([path.name for path in self.record.parent.iterdir()], [self.record.name])

    def test_a_release_of_an_unreviewed_tree_is_refused(self):
        (self.root / "book/main.typ").write_text("changed\n")
        self.git(
            "-c",
            "user.name=t",
            "-c",
            "user.email=t@example.invalid",
            "-c",
            "commit.gpgsign=false",
            "commit",
            "--quiet",
            "-am",
            "change",
        )
        before = self.record.read_text()
        reading = entry(
            "release", version="1.2.3", read="2026-04-01T00:00:00+08:00", settled=0, declined=0
        )
        refused = self.run_writer("release", reading)
        self.assertEqual(refused.returncode, 2, refused.stderr)
        self.assertEqual(self.record.read_text(), before)

    def test_a_fields_file_that_is_not_a_table_entry_is_refused(self):
        before = self.record.read_text()
        inline = 'reading = [{ book = "' + self.book + '", subject = "bbbbbbb" }]'
        written = self.run_writer("review", inline)
        self.assertEqual(written.returncode, 2, written.stderr)
        self.assertEqual(self.record.read_text(), before)

    def test_a_record_review_without_a_read_with_an_offset_is_refused(self):
        before = self.record.read_text()
        for read in ("2026-01-01T00:00:00", '"yesterday"'):
            with self.subTest(read=read):
                self.record.write_text(
                    HEADER
                    + "\n"
                    + entry(
                        "reading",
                        book=self.book,
                        subject="ddddddd",
                        read=read,
                        settled=0,
                        declined=0,
                    )
                    + "\n"
                )
                reading = entry(
                    "release",
                    version="1.2.3",
                    read="2026-04-01T00:00:00+08:00",
                    settled=0,
                    declined=0,
                )
                refused = self.run_writer("release", reading)
                self.assertEqual(refused.returncode, 2, refused.stderr)
        self.record.write_text(before)

    def test_a_record_review_without_a_read_is_refused(self):
        self.record.write_text(
            HEADER
            + "\n"
            + entry("reading", book=self.book, subject="ddddddd", settled=0, declined=0)
            + "\n"
        )
        before = self.record.read_text()
        reading = entry(
            "release", version="1.2.3", read="2026-04-01T00:00:00+08:00", settled=0, declined=0
        )
        refused = self.run_writer("release", reading)
        self.assertEqual(refused.returncode, 2, refused.stderr)
        self.assertEqual(self.record.read_text(), before)


if __name__ == "__main__":
    unittest.main()
