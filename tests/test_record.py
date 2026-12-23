"""Hold the writer of the review record to what the acceptance guide asks of it.

`publication/acceptance/record.py` appends a reviewer's fields as written and puts a release
reading in place of the last one, removing the reviews read before the head's `book/` tree was
first reviewed; a refusal writes nothing. The cases run it as a subprocess on a scratch Git
repository, as the proof's tests run the diagnostics module.
"""

import contextlib
import io
import json
import os
import shlex
import shutil
import subprocess
import sys
import tempfile
import tomllib
import unittest
from datetime import datetime
from pathlib import Path
from unittest import mock

from edition import QUIET, ROOT

from publication.acceptance import record

MODULE = ROOT / "publication/acceptance/record.py"
HEADER = "# The record's header, kept as it is.\n"
ENVIRONMENT = {
    **os.environ,
    "GIT_CONFIG_GLOBAL": os.devnull,
    "GIT_CONFIG_NOSYSTEM": "1",
    "GIT_AUTHOR_NAME": "t",
    "GIT_AUTHOR_EMAIL": "t@example.invalid",
    "GIT_COMMITTER_NAME": "t",
    "GIT_COMMITTER_EMAIL": "t@example.invalid",
}


def entry(kind, **fields):
    """One entry as the record writes it."""
    return record.format_entry(kind, **fields)


def git(root, *args):
    return subprocess.run(
        ["git", "-C", str(root), *args], check=True, env=ENVIRONMENT, **QUIET
    ).stdout.strip()


def commit(root, *args):
    """Commit under the scratch identity, unsigned whatever the host's configuration says."""
    identity = ("-c", "user.name=t", "-c", "user.email=t@example.invalid")
    git(root, *identity, "-c", "commit.gpgsign=false", "commit", "--quiet", *args)


def read_time(text):
    return datetime.fromisoformat(text)


class RecordWriter(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        """One scratch repository per class; each test works on a copy of its own."""
        cls.workspace = ROOT / "build/runtime/work"
        cls.workspace.mkdir(parents=True, exist_ok=True)
        scratch = tempfile.TemporaryDirectory(prefix="record-", dir=cls.workspace)
        cls.addClassCleanup(scratch.cleanup)
        cls.template = Path(scratch.name)
        (cls.template / "book").mkdir()
        (cls.template / "book/main.typ").write_text("text\n")
        (cls.template / "VERSION").write_text("1.2.3\n")
        git(cls.template, "init", "--quiet")
        git(cls.template, "add", ".")
        commit(cls.template, "-m", "base")
        cls.book = git(cls.template, "rev-parse", "HEAD:book")
        cls.subject = git(cls.template, "rev-parse", "--short", "HEAD")

    def setUp(self):
        scratch = tempfile.TemporaryDirectory(prefix="record-", dir=self.workspace)
        self.addCleanup(scratch.cleanup)
        self.root = Path(scratch.name)
        shutil.copytree(self.template, self.root, dirs_exist_ok=True)
        self.old = entry(
            "reading",
            book="0" * 40,
            subject="aaaaaaa",
            against="aaaaaaa",
            read=read_time("2026-01-01T00:00:00+08:00"),
            verdict="no finding",
            settled=0,
            declined=0,
        )
        self.ours = entry(
            "reading",
            book=self.book,
            subject="bbbbbbb",
            against="aaaaaaa",
            read=read_time("2026-02-01T00:00:00+08:00"),
            verdict="no finding",
            settled=0,
            declined=0,
        )
        # Read later than `ours` though its local date is earlier: the bound compares times.
        self.west = entry(
            "reading",
            book="2" * 40,
            subject="ccccccc",
            against="aaaaaaa",
            read=read_time("2026-01-31T23:30:00-01:00"),
            verdict="no finding",
            settled=0,
            declined=0,
        )
        self.later_fields = {
            "book": self.book,
            "exercises": "1" * 40,
            "notes": "2" * 40,
            "python": "3.14",
            "subject": self.subject,
            "blocks_against": "v1.2.2",
            "prose_against": "aaaaaaa",
            "pdf": "none",
            "read": read_time("2026-03-01T00:00:00+08:00"),
            "verdict": "settled",
            "settled": 1,
            "declined": 0,
        }
        self.later = entry("commands", **self.later_fields)
        self.last = entry(
            "release",
            version="1.2.2",
            pdf="0" * 64,
            read=read_time("2025-12-01T00:00:00+08:00"),
            verdict="no finding",
            settled=0,
            declined=0,
        )
        self.record = self.root / "publication/acceptance/reviews.toml"
        self.record.parent.mkdir(parents=True)
        self.record.write_text(
            HEADER + "\n" + "\n\n".join([self.last, self.old, self.ours, self.west]) + "\n"
        )

    def writer(self, *arguments):
        return subprocess.run(
            [sys.executable, "-I", str(MODULE), "--root", str(self.root), *arguments],
            check=False,
            env=ENVIRONMENT,
            **QUIET,
        )

    def run_writer(self, kind, fields, check=None, json_output=False):
        given = self.root / "fields.toml"
        given.write_text(fields + "\n")
        options = ["--check", check] if check else []
        if json_output:
            options.append("--json")
        return self.writer(*options, kind, str(given))

    def release_reading(self, **changed):
        fields = {
            "version": "1.2.3",
            "pdf": "1" * 64,
            "read": read_time("2026-04-01T00:00:00+08:00"),
            "verdict": "no finding",
            "settled": 0,
            "declined": 0,
        } | changed
        return entry("release", **fields)


class RecordEntries(RecordWriter):
    def test_a_review_is_appended_as_written_and_the_rest_kept(self):
        before = self.record.read_text()
        written = self.run_writer("review", self.later)
        self.assertEqual(written.returncode, 0, written.stderr)
        self.assertEqual(self.record.read_text(), before + "\n" + self.later + "\n")
        self.assertEqual(len(tomllib.loads(self.record.read_text())["commands"]), 1)

    def test_a_release_replaces_the_last_and_drops_the_reviews_before_the_trees(self):
        self.run_writer("review", self.later)
        reading = self.release_reading()
        written = self.run_writer("release", reading)
        self.assertEqual(written.returncode, 0, written.stderr)
        self.assertEqual(
            self.record.read_text(),
            HEADER + "\n" + "\n\n".join([reading, self.ours, self.west, self.later]) + "\n",
        )

    def test_a_record_without_a_header_keeps_one_release(self):
        self.record.write_text("\n\n".join([self.last, self.ours]) + "\n")
        reading = self.release_reading()
        written = self.run_writer("release", reading)
        self.assertEqual(written.returncode, 0, written.stderr)
        self.assertEqual(self.record.read_text(), "\n\n".join([reading, self.ours]) + "\n")

    def test_a_refusal_writes_nothing(self):
        before = self.record.read_text()
        other_kind = self.release_reading()
        other_version = self.release_reading(version="1.2.4")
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
        commit(self.root, "-am", "change")
        before = self.record.read_text()
        reading = self.release_reading()
        refused = self.run_writer("release", reading)
        self.assertEqual(refused.returncode, 2, refused.stderr)
        self.assertEqual(self.record.read_text(), before)

    def test_a_fields_file_that_is_not_a_table_entry_is_refused(self):
        before = self.record.read_text()
        inline = 'reading = [{ book = "' + self.book + '", subject = "bbbbbbb" }]'
        written = self.run_writer("review", inline)
        self.assertEqual(written.returncode, 2, written.stderr)
        self.assertEqual(self.record.read_text(), before)

    def reading_entry(self, **changed):
        fields = {
            "book": self.book,
            "subject": "ddddddd",
            "against": "aaaaaaa",
            "read": read_time("2026-01-01T00:00:00+08:00"),
            "verdict": "no finding",
            "settled": 0,
            "declined": 0,
        } | changed
        return entry("reading", **fields)

    def test_a_record_review_without_a_read_with_an_offset_is_refused(self):
        before = self.record.read_text()
        for read in ("2026-01-01T00:00:00", '"yesterday"'):
            with self.subTest(read=read):
                self.record.write_text(
                    HEADER
                    + "\n"
                    + self.reading_entry().replace("2026-01-01T00:00:00+08:00", read)
                    + "\n"
                )
                refused = self.run_writer("release", self.release_reading())
                self.assertEqual(refused.returncode, 2, refused.stderr)
        self.record.write_text(before)

    def test_a_record_review_without_a_read_is_refused(self):
        lines = self.reading_entry().splitlines()
        self.record.write_text(
            HEADER
            + "\n"
            + "\n".join(line for line in lines if not line.startswith("read ="))
            + "\n"
        )
        before = self.record.read_text()
        refused = self.run_writer("release", self.release_reading())
        self.assertEqual(refused.returncode, 2, refused.stderr)
        self.assertEqual(self.record.read_text(), before)

    def test_a_failed_check_restores_the_record(self):
        before = self.record.read_text()
        check = shlex.join([sys.executable, "-c", "import sys; sys.exit(3)"])
        written = self.run_writer("review", self.later, check=check)
        self.assertEqual(written.returncode, 1, written.stderr)
        self.assertIn("restored", written.stdout)
        self.assertEqual(self.record.read_text(), before)
        self.assertEqual([path.name for path in self.record.parent.iterdir()], [self.record.name])

    def test_a_check_that_cannot_start_restores_the_record(self):
        before = self.record.read_text()
        for name, check in (
            ("a command that does not exist", "/no/such/command"),
            ("an unbalanced quote", "'unbalanced"),
            ("an empty command", "   "),
        ):
            with self.subTest(name):
                written = self.run_writer("review", self.later, check=check)
                self.assertEqual(written.returncode, 1, written.stderr)
                self.assertIn("restored", written.stdout)
                self.assertEqual(self.record.read_text(), before)

    def test_a_passing_check_keeps_the_written_record(self):
        before = self.record.read_text()
        check = shlex.join([sys.executable, "-c", "import sys; sys.exit(0)"])
        written = self.run_writer("review", self.later, check=check)
        self.assertEqual(written.returncode, 0, written.stderr)
        self.assertEqual(self.record.read_text(), before + "\n" + self.later + "\n")

    def test_a_failed_write_leaves_no_temporary_and_the_record_as_it_was(self):
        before = self.record.read_text()
        with (
            mock.patch.object(Path, "replace", side_effect=OSError("disk full")),
            self.assertRaises(OSError),
        ):
            record.write(self.record, HEADER, [self.ours])
        self.assertEqual(self.record.read_text(), before)
        self.assertEqual([path.name for path in self.record.parent.iterdir()], [self.record.name])

    def test_an_entry_outside_its_kind_is_refused(self):
        before = self.record.read_text()
        cases = {
            "reading without against": (
                "review",
                entry(
                    "reading",
                    book=self.book,
                    subject="ddddddd",
                    read=read_time("2026-01-01T00:00:00+08:00"),
                    verdict="no finding",
                    settled=0,
                    declined=0,
                ),
            ),
            "reading with a naive time": (
                "review",
                self.reading_entry(subject="ddddddd", read=datetime(2026, 1, 1, 0, 0, 0)),
            ),
            "reading with a verdict that counts nothing": (
                "review",
                self.reading_entry(verdict="settled", settled=0),
            ),
            "commands with a python line outside its shape": (
                "review",
                entry("commands", **(self.later_fields | {"python": "3"})),
            ),
            "commands whose read is a string": (
                "review",
                entry(
                    "commands",
                    **(self.later_fields | {"read": "2026-03-01T00:00:00+08:00"}),
                ),
            ),
            "release with a missing pdf": ("release", self.release_reading(pdf="none")),
        }
        for name, (kind, fields) in cases.items():
            with self.subTest(name):
                refused = self.run_writer(kind, fields)
                self.assertEqual(refused.returncode, 2, refused.stderr)
                self.assertEqual(self.record.read_text(), before)

    def test_the_release_pdf_digest_is_read_through_the_module(self):
        written = self.run_writer("release", self.release_reading(pdf="a" * 64))
        self.assertEqual(written.returncode, 0, written.stderr)
        self.assertEqual(record.release_pdf(self.root), "a" * 64)

    def test_a_record_without_a_release_pdf_digest_is_refused(self):
        without_pdf = entry(
            "release",
            version="1.2.3",
            read=read_time("2026-04-01T00:00:00+08:00"),
            verdict="no finding",
            settled=0,
            declined=0,
        )
        self.record.write_text(HEADER + "\n" + self.ours + "\n")
        for text in (
            HEADER + "\n" + self.ours + "\n",
            HEADER + "\n" + self.release_reading(pdf="none") + "\n",
            HEADER + "\n" + without_pdf + "\n",
            HEADER + '\n[release]\npdf = "abc"\n',
        ):
            with self.subTest(text=text[:80]):
                self.record.write_text(text)
                with contextlib.redirect_stderr(io.StringIO()) as errors:
                    with self.assertRaises(SystemExit) as caught:
                        record.release_pdf(self.root)
                self.assertEqual(caught.exception.code, 2)
                self.assertIn("record.py: refused", errors.getvalue())

    def test_json_document_for_a_review(self):
        written = self.run_writer("review", self.later, json_output=True)
        self.assertEqual(written.returncode, 0, written.stderr)
        document = json.loads(written.stdout)
        self.assertEqual(list(document), ["schema_version", "ok", "command", "record", "appended"])
        self.assertEqual(document["schema_version"], 1)
        self.assertIs(document["ok"], True)
        self.assertEqual(document["command"], "record.py review")
        self.assertEqual(document["record"], "publication/acceptance/reviews.toml")
        self.assertEqual(document["appended"], 1)
        self.assertTrue(written.stdout.endswith("}\n"))
        self.assertEqual(written.stderr, "")

    def test_json_document_for_a_release(self):
        written = self.run_writer("release", self.release_reading(), json_output=True)
        self.assertEqual(written.returncode, 0, written.stderr)
        document = json.loads(written.stdout)
        self.assertEqual(
            list(document),
            ["schema_version", "ok", "command", "record", "version", "before", "removed"],
        )
        self.assertEqual(document["command"], "record.py release")
        self.assertEqual(document["version"], "1.2.3")
        self.assertEqual(document["before"], "2026-02-01T00:00:00+08:00")
        self.assertEqual(document["removed"], 1)

    def test_a_refusal_is_a_json_document_with_a_problem(self):
        before = self.record.read_text()
        refused = self.run_writer("review", self.release_reading(), json_output=True)
        self.assertEqual(refused.returncode, 2)
        document = json.loads(refused.stdout)
        self.assertEqual(list(document), ["schema_version", "ok", "command", "problem"])
        self.assertIs(document["ok"], False)
        self.assertEqual(document["command"], "record.py review")
        self.assertEqual(list(document["problem"]), ["title", "evidence", "impact", "fix"])
        self.assertEqual(document["problem"]["impact"], "nothing was written")
        self.assertEqual(refused.stderr, "")
        self.assertEqual(self.record.read_text(), before)

    def test_a_refusal_speaks_as_a_human_frame(self):
        refused = self.run_writer("review", self.release_reading())
        self.assertEqual(refused.returncode, 2)
        self.assertEqual(refused.stdout, "")
        lines = refused.stderr.splitlines()
        self.assertEqual(lines[0], "record.py review: refused")
        for label in ("title:", "evidence:", "impact:", "fix:"):
            self.assertTrue(any(line.startswith(label) for line in lines), label)

    def test_a_failed_check_is_a_failed_json_document(self):
        before = self.record.read_text()
        check = shlex.join([sys.executable, "-c", "import sys; sys.exit(3)"])
        written = self.run_writer("review", self.later, check=check, json_output=True)
        self.assertEqual(written.returncode, 1)
        document = json.loads(written.stdout)
        self.assertEqual(list(document), ["schema_version", "ok", "command", "problem"])
        self.assertIs(document["ok"], False)
        self.assertEqual(document["command"], "record.py review")
        self.assertIn("restored", document["problem"]["impact"])
        self.assertEqual(written.stderr, "")
        self.assertEqual(self.record.read_text(), before)


class CheckOutputAndRefusals(RecordWriter):
    def test_a_noisy_check_keeps_standard_output_for_the_document(self):
        before = self.record.read_text()
        check = shlex.join([sys.executable, "-c", "print('checked')"])
        written = self.run_writer("review", self.later, check=check, json_output=True)
        self.assertEqual(written.returncode, 0, written.stderr)
        document = json.loads(written.stdout)
        self.assertEqual(document["command"], "record.py review")
        records = [json.loads(line) for line in written.stderr.splitlines()]
        self.assertEqual(records[-1]["message"], "the check printed")
        self.assertEqual(records[-1]["output"], "checked")
        self.assertEqual(records[-1]["logger"], "record.py")
        self.assertEqual(self.record.read_text(), before + "\n" + self.later + "\n")

    def test_a_noisy_failed_check_puts_its_output_in_the_problem(self):
        before = self.record.read_text()
        check = shlex.join([sys.executable, "-c", "import sys; print('oops'); sys.exit(3)"])
        written = self.run_writer("review", self.later, check=check, json_output=True)
        self.assertEqual(written.returncode, 1, written.stderr)
        document = json.loads(written.stdout)
        self.assertIn("oops", document["problem"]["evidence"])
        self.assertIn("exited 3", document["problem"]["evidence"])
        self.assertIn("restored", document["problem"]["impact"])
        self.assertEqual(self.record.read_text(), before)

    def test_an_unreadable_fields_file_is_a_json_refusal(self):
        given = self.root / "fields.toml"
        given.write_bytes(b"\xff\xfe")
        refused = self.writer("--json", "review", str(given))
        self.assertEqual(refused.returncode, 2, refused.stderr)
        document = json.loads(refused.stdout)
        self.assertEqual(document["problem"]["title"], "the fields file cannot be read")
        self.assertEqual(refused.stderr, "")

    def test_a_missing_record_is_a_json_refusal(self):
        self.record.unlink()
        written = self.run_writer("review", self.later, json_output=True)
        self.assertEqual(written.returncode, 2, written.stderr)
        document = json.loads(written.stdout)
        self.assertEqual(document["problem"]["title"], "the record cannot be read")

    def test_a_double_dash_ends_the_options_so_json_names_no_flag(self):
        run = self.writer("review", "--", "--json")
        self.assertEqual(run.returncode, 2, run.stderr)
        self.assertEqual(run.stdout, "")
        self.assertIn("record.py review: refused", run.stderr)


if __name__ == "__main__":
    unittest.main()
