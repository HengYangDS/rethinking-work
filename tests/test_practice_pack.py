"""Build the edition archive from a minimal copy, read it back and run its extracted exercises."""

import calendar
import functools
import hashlib
import json
import os
import re
import shlex
import shutil
import subprocess
import sys
import tarfile
import tempfile
import time
import unittest
from datetime import UTC, datetime
from pathlib import Path
from unittest import mock

from edition import QUIET, ROOT, evaluate

from publication.acceptance import record

NOTES = ("publication/notes/reader-start.zh.txt", "publication/notes/archive-start.zh.txt")


def release_reading(version, pdf):
    """A complete release entry for the record, as the writer's fields produce it."""
    return record.format_entry(
        "release",
        version=version,
        pdf=pdf,
        read=datetime(2026, 1, 2, tzinfo=UTC),
        verdict="no finding",
        settled=0,
        declined=0,
    )


# What the archive task and `_read-pdf` read besides the selected files: its tasks, the toolchain's
# Python line, the edition's identity, the reader notes and the record module `_read-pdf` imports.
INPUTS = (
    "publication/justfile",
    "publication/acceptance/record.py",
    "publication/presentation.py",
    ".config/mise/config.toml",
    "book/metadata.typ",
    *NOTES,
)
JUSTFILE = ("--justfile", "publication/justfile")
# The reader's whole check runs every exercise's tools in turn, each within the exercises' limit.
READER_CHECK_LIMIT = 120


@functools.cache
def archive_names():
    """The archive's names and the reader's command, as book/metadata.typ declares them."""
    return evaluate(
        '{ import "/book/metadata.typ": *; (folder: book-title, pdf: book-pdf, pack: book-pack,'
        " note: book-note, sums: book-sums, checks: book-checks, check: book-check) }",
        inputs=(),
        within=None,
    )


def run(arguments, cwd, **options):
    return subprocess.run(arguments, cwd=cwd, **(QUIET | options))


def reader_environment():
    """Return this environment without the test environment's own programs or Python paths.

    Under the proof the tests run inside the locked test environment, whose interpreter would
    otherwise answer the reader's command and could import the test packages. A reader's Python
    reads no PYTHONPATH, no PYTHONHOME and no user site-packages.
    """
    environment = dict(os.environ)
    if sys.prefix != sys.base_prefix:
        own = os.path.realpath(Path(sys.prefix, "bin"))
        environment["PATH"] = os.pathsep.join(
            entry
            for entry in environment["PATH"].split(os.pathsep)
            if os.path.realpath(entry) != own
        )
        environment.pop("VIRTUAL_ENV", None)
    for name in list(environment):
        if name.startswith("PYTHON"):
            environment.pop(name)
    environment["PYTHONNOUSERSITE"] = "1"
    return environment


class ReaderEnvironment(unittest.TestCase):
    def test_the_reader_environment_reads_no_inherited_python_path(self):
        inherited = {
            "PYTHONPATH": "/inherited",
            "PYTHONHOME": "/inherited",
            "PYTHONDONTWRITEBYTECODE": "1",
            "PYTHONUTF8": "0",
        }
        with mock.patch.dict(os.environ, inherited):
            environment = reader_environment()
        python = {name: value for name, value in environment.items() if name.startswith("PYTHON")}
        self.assertEqual(python, {"PYTHONNOUSERSITE": "1"})


class EditionArchive(unittest.TestCase):
    def test_archive_pairs_the_pdf_and_exercises_under_one_version(self):
        workspace = ROOT / "build/runtime/work"
        workspace.mkdir(parents=True, exist_ok=True)
        names = archive_names()
        folder_name, pack, note_name = names["folder"], names["pack"], names["note"]
        with tempfile.TemporaryDirectory(prefix="edition-tests-", dir=workspace) as tmp:
            root = Path(tmp)
            listed = run(
                ["git", "ls-files", "-z", "VERSION", "LICENSE", "exercises", names["checks"]],
                ROOT,
                check=True,
                text=False,
            ).stdout
            selected = [os.fsdecode(name) for name in listed.split(b"\0") if name]
            for relative in [*selected, *INPUTS]:
                target = root / relative
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(ROOT / relative, target)
            # The release record the edition's date comes from: one dated section for the version,
            # on a day the tag below is not made on, so the record, not the tag, dates it.
            version = (root / "VERSION").read_text(encoding="utf-8").strip()
            # A heading with trailing text is not a dated section: the record's date is 2026-01-02.
            (root / "CHANGELOG.md").write_text(
                f"# Changelog\n\n## [{version}] - 2026-01-02\n"
                f"\n## [{version}] - 2026-01-02 (final)\n",
                encoding="utf-8",
            )
            identity = {
                "GIT_AUTHOR_NAME": "Test",
                "GIT_AUTHOR_EMAIL": "test@example.invalid",
                "GIT_COMMITTER_NAME": "Test",
                "GIT_COMMITTER_EMAIL": "test@example.invalid",
                "GIT_CONFIG_GLOBAL": "/dev/null",
                "GIT_CONFIG_NOSYSTEM": "1",
                "PATH": os.environ["PATH"],
            }
            run(["git", "init", "--quiet"], root, check=True, env=identity)
            run(
                ["git", "add", "--", *selected, "CHANGELOG.md", "publication", "book", ".config"],
                root,
                check=True,
                env=identity,
            )
            run(
                ["git", "commit", "--quiet", "--no-gpg-sign", "-m", "fixture"],
                root,
                check=True,
                env=identity,
            )
            commit = run(["git", "rev-parse", "HEAD"], root, check=True).stdout.strip()
            # The commit as the archive task names a draft by it.
            inputs = run(["just", *JUSTFILE, "--evaluate", "edition_inputs"], root, check=True)
            named_commit = dict(
                item.split("=", 1) for item in inputs.stdout.split() if "=" in item
            )["commit"]
            self.assertTrue(named_commit)
            self.assertTrue(commit.startswith(named_commit), named_commit)
            (root / "exercises/untracked.txt").write_text("Not a publication input\n")
            # The build's outputs, as the justfile names them.
            named = {
                name: root / run(["just", *JUSTFILE, "--evaluate", name], root, check=True).stdout
                for name in ("pdf", "archive")
            }
            pdf = named["pdf"]

            def stand_in(recorded):
                # A stand-in PDF and the build record the pdf task leaves beside it.
                pdf.parent.mkdir(parents=True, exist_ok=True)
                pdf.write_bytes(b"%PDF-1.7 stand-in for the built edition\n")
                (pdf.parent / "compile.log").write_text("")
                (pdf.parent / "compile.inputs").write_text(recorded)
                (pdf.parent / "compile.deps").write_text(
                    json.dumps({"inputs": ["book/metadata.typ", "VERSION"], "outputs": [pdf.name]})
                )

            stand_in(inputs.stdout + "\n")
            # An earlier release's archive, built here and never attached: this build leaves it.
            earlier = named["archive"].parent / "rethinking-work-0.0.0.tgz"
            earlier.parent.mkdir(parents=True, exist_ok=True)
            earlier.write_bytes(b"an earlier release's archive\n")

            built = run(["just", *JUSTFILE, "edition-archive"], root)
            self.assertEqual(built.returncode, 0, built.stderr)
            self.assertEqual(earlier.read_bytes(), b"an earlier release's archive\n")
            version = (root / "VERSION").read_text().strip()
            archive = named["archive"]
            first = archive.read_bytes()
            rebuilt = run(["just", *JUSTFILE, "edition-archive"], root)
            self.assertEqual(rebuilt.returncode, 0, rebuilt.stderr)
            self.assertEqual(archive.read_bytes(), first, "the archive is not reproducible")

            # The gzip header carries no timestamp, and every entry is dated to the edition's day,
            # read from the inputs the build recorded and set in UTC as the task sets it.
            self.assertEqual(archive.read_bytes()[4:8], b"\0\0\0\0")
            day = evaluate(
                '{ import "/book/metadata.typ": book-date;'
                ' book-date.display("[year]-[month]-[day]") }',
                inputs=tuple(inputs.stdout.split()),
                within=None,
            )
            stamp = calendar.timegm(time.strptime(day, "%Y-%m-%d"))
            extracted = root / "extracted"
            with tarfile.open(archive, "r:gz") as package:
                members = package.getmembers()
                self.assertEqual(
                    [item.name for item in members], sorted(item.name for item in members)
                )
                for item in members:
                    self.assertTrue(item.isfile() or item.isdir(), item.name)
                    self.assertTrue(
                        item.name == folder_name or item.name.startswith(folder_name + "/"),
                        item.name,
                    )
                    # A name beyond ASCII travels as UTF-8 in a pax header; no host user enters.
                    if not item.name.isascii():
                        self.assertEqual(item.pax_headers.get("path", "").rstrip("/"), item.name)
                    self.assertEqual((item.uid, item.gid, item.uname, item.gname), (0, 0, "", ""))
                    self.assertEqual(item.mode, 0o755 if item.isdir() else 0o644, item.name)
                    self.assertEqual(item.mtime, stamp, item.name)
                package.extractall(extracted, filter="data")
            folder = extracted / folder_name
            files = {p.relative_to(folder).as_posix() for p in folder.rglob("*") if p.is_file()}
            expected = {f"{pack}/{name}" for name in selected}
            expected |= {f"{pack}/{note_name}", note_name, names["pdf"], names["sums"], "LICENSE"}
            self.assertEqual(files, expected)
            self.assertIn(version, names["pdf"])
            for name in selected:
                self.assertEqual(
                    (folder / pack / name).read_bytes(), (root / name).read_bytes(), name
                )
            self.assertEqual((folder / names["pdf"]).read_bytes(), pdf.read_bytes())
            self.assertEqual((folder / "LICENSE").read_bytes(), (root / "LICENSE").read_bytes())
            self.assertIn("LICENSE", (folder / note_name).read_text(encoding="utf-8"))

            listed = {}
            for line in (folder / names["sums"]).read_text(encoding="utf-8").splitlines():
                digest, name = line.split("  ", 1)
                listed[name] = digest
            self.assertEqual(set(listed), expected - {names["sums"]})
            for name, digest in listed.items():
                self.assertEqual(
                    hashlib.sha256((folder / name).read_bytes()).hexdigest(), digest, name
                )
            # Each command the note prints whose program this system has, run as printed, passes on
            # every line.
            printed = (folder / note_name).read_text(encoding="utf-8").splitlines()
            verifies = [
                line
                for line in printed
                if line.startswith(("shasum", "sha256sum")) and shutil.which(line.split()[0])
            ]
            self.assertTrue(verifies, printed)
            for verify in verifies:
                checked = run(shlex.split(verify), folder)
                self.assertEqual(checked.returncode, 0, verify + checked.stdout + checked.stderr)
                self.assertEqual(checked.stdout.count(": OK"), len(listed), checked.stdout)

            # The fixture's commit carries no tag v<VERSION>: both notes call the archive a draft
            # and name its commit, and every token of their templates is filled.
            draft_edition = f"{version} 草稿 · 提交 {named_commit}"
            drafts = {
                name: (folder / name).read_text(encoding="utf-8")
                for name in (note_name, f"{pack}/{note_name}")
            }
            for name, text in drafts.items():
                self.assertIn(draft_edition, text, name)
                self.assertEqual(re.findall(r"@[A-Z_]+@", text), [], name)
            self.assertIn(commit, (folder / note_name).read_text(encoding="utf-8"))
            self.assertIn(names["pdf"], (folder / note_name).read_text(encoding="utf-8"))

            # The reader's command, as the pack's note prints it on a line of its own.
            note = (folder / pack / note_name).read_text(encoding="utf-8")
            self.assertEqual(note.splitlines().count(names["check"]), 1, note)
            result = run(
                shlex.split(names["check"]),
                folder / pack,
                timeout=READER_CHECK_LIMIT,
                env=reader_environment(),
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            checks = (folder / pack / names["checks"]).read_text(encoding="utf-8")
            count = len(re.findall(r"^    def test_", checks, re.MULTILINE))
            self.assertGreater(count, 0)
            self.assertIn(f"Ran {count} tests", result.stderr)
            self.assertIn("OK", result.stderr)
            self.assertIn(f"Ran {count} tests", note)
            self.assertEqual(
                list((root / "build/runtime/work").glob("edition-archive.*")),
                [],
                "a staging folder was left behind",
            )

            # Only a signed tag names a release edition: an unsigned annotated tag and a
            # lightweight tag both leave the build a draft.
            self.assertIn("--input released=false", inputs.stdout)
            tagged_draft = inputs.stdout.replace("released=false", "released=true").split()
            tagged = {**identity, "GIT_COMMITTER_DATE": "2026-01-03T08:00:00+08:00"}
            for options in (["--annotate", "--no-sign", "-m", "edition"], []):
                run(
                    ["git", "tag", *options, f"v{version}"],
                    root,
                    check=True,
                    env=tagged,
                )
                probed = run(
                    ["just", *JUSTFILE, "--evaluate", "edition_inputs"], root, check=True
                ).stdout
                # The draft's inputs, now naming the version as tagged.
                self.assertEqual(probed.split(), tagged_draft, options)
                run(["git", "tag", "--delete", f"v{version}"], root, check=True, env=identity)
            # A tag outside the draft's history is a parallel line: the draft leads to the version.
            parallel = run(
                ["git", "commit-tree", "HEAD^{tree}", "-m", "parallel"],
                root,
                check=True,
                env=tagged,
            ).stdout.strip()
            run(
                ["git", "tag", "--annotate", "--no-sign", "-m", "edition", f"v{version}", parallel],
                root,
                check=True,
                env=tagged,
            )
            probed = run(
                ["just", *JUSTFILE, "--evaluate", "edition_inputs"], root, check=True
            ).stdout
            self.assertEqual(probed.split(), inputs.stdout.split())
            run(["git", "tag", "--delete", f"v{version}"], root, check=True, env=identity)
            key = root / "signing-key"
            subprocess.run(
                ["ssh-keygen", "-q", "-t", "ed25519", "-N", "", "-f", str(key)], check=True, **QUIET
            )
            run(
                [
                    "git",
                    "-c",
                    "gpg.format=ssh",
                    "-c",
                    f"user.signingkey={key}.pub",
                    "tag",
                    "--sign",
                    "-m",
                    "edition",
                    f"v{version}",
                ],
                root,
                check=True,
                env=tagged,
            )
            # The tag's build records the release's inputs, dated by the recorded section and not
            # by the tag's day; the archive reads its facts from that record.
            release_inputs = run(
                ["just", *JUSTFILE, "--evaluate", "edition_inputs"], root, check=True
            ).stdout.split()
            self.assertIn("edition=release", release_inputs)
            self.assertIn("date=2026-01-02", release_inputs)
            # The pre-tag release build takes the recorded date and refuses another, so a reading
            # is of the edition the tag's checkout builds.
            mismatch = run(["just", *JUSTFILE, "pdf", "", "2026-01-03"], root)
            self.assertNotEqual(mismatch.returncode, 0, mismatch.stdout)
            self.assertIn("CHANGELOG.md records, 2026-01-02", mismatch.stderr)
            # No dated section is refused with its count; the trailing-text heading above left the
            # release date as 2026-01-02 in edition_inputs and in the `_recorded-date` task alike.
            changelog = root / "CHANGELOG.md"
            dated = changelog.read_text(encoding="utf-8")
            self.assertEqual(
                run(
                    ["just", *JUSTFILE, "_recorded-date", str(root)], root, check=True
                ).stdout.strip(),
                "2026-01-02",
            )
            changelog.write_text(f"# Changelog\n\n## [{version}] - undated\n", encoding="utf-8")
            undated = run(["just", *JUSTFILE, "_recorded-date", str(root)], root)
            self.assertNotEqual(undated.returncode, 0, undated.stdout)
            self.assertIn("has 0 dated sections", undated.stderr)
            changelog.write_text(dated, encoding="utf-8")
            (pdf.parent / "compile.inputs").write_text(
                run(["just", *JUSTFILE, "--evaluate", "edition_inputs"], root, check=True).stdout
                + "\n"
            )
            released = run(["just", *JUSTFILE, "edition-archive"], root)
            self.assertEqual(released.returncode, 0, released.stderr)
            with tarfile.open(archive, "r:gz") as package:
                notes = {
                    name: package.extractfile(f"{folder_name}/{name}").read().decode("utf-8")
                    for name in (note_name, f"{pack}/{note_name}")
                }
            # The release's notes are the draft's, with the release named where the draft was: the
            # recorded date stands although the tag was made the next day.
            for name, text in notes.items():
                released_edition = f"{version} 版 · 2026 年 1 月 2 日"
                self.assertEqual(text, drafts[name].replace(draft_edition, released_edition), name)

            # The tag ships only the PDF its release reading read: `_read-pdf` refuses any other.
            record_file = root / "publication/acceptance/reviews.toml"
            record_file.parent.mkdir(parents=True, exist_ok=True)
            read = hashlib.sha256(pdf.read_bytes()).hexdigest()
            for recorded, code in (("0" * 64, 1), (read, 0)):
                record_file.write_text(release_reading(version, recorded))
                checked = run(["just", *JUSTFILE, "_read-pdf"], root)
                self.assertEqual(checked.returncode, code, checked.stderr)
                if code == 0:
                    # The step names the hash it matched so the tag job's log records it.
                    self.assertIn(read, checked.stdout)

            # A source removed after the build leaves the PDF unsettled: no archive from it.
            shared = root / "book/metadata.typ"
            kept = shared.stat()
            try:
                os.utime(shared, None)
                stale = run(["just", *JUSTFILE, "edition-archive"], root)
                self.assertNotEqual(stale.returncode, 0, stale.stdout)
                self.assertIn("book/metadata.typ", stale.stderr)
                shared.unlink()
                missing = run(["just", *JUSTFILE, "edition-archive"], root)
                self.assertNotEqual(missing.returncode, 0, missing.stdout)
                self.assertIn("book/metadata.typ", missing.stderr)
            finally:
                shared.write_bytes((ROOT / "book/metadata.typ").read_bytes())
                os.utime(shared, (kept.st_atime, kept.st_mtime))
            deps = pdf.parent / "compile.deps"
            deps.unlink()
            incomplete = run(["just", *JUSTFILE, "edition-archive"], root)
            self.assertNotEqual(incomplete.returncode, 0, incomplete.stdout)
            self.assertIn("build record", incomplete.stderr)
            deps.write_text(
                json.dumps({"inputs": ["book/metadata.typ", "VERSION"], "outputs": [pdf.name]})
            )

            # A PDF whose build record names other inputs than this checkout's is another edition.
            record_inputs = pdf.parent / "compile.inputs"
            recorded = record_inputs.read_text()
            record_inputs.write_text("--input edition=draft --input commit=0000000\n")
            other = run(["just", *JUSTFILE, "edition-archive"], root)
            self.assertNotEqual(other.returncode, 0, other.stdout)
            self.assertIn("not as this checkout's edition", other.stderr)
            # The record is compared as exact text: spacing that splits the same words is not the
            # edition the checkout gives.
            record_inputs.write_text(recorded.replace(" --input ", "  --input ", 1))
            spaced = run(["just", *JUSTFILE, "edition-archive"], root)
            self.assertNotEqual(spaced.returncode, 0, spaced.stdout)
            self.assertIn("not as this checkout's edition", spaced.stderr)
            record_inputs.write_text(recorded)

            # A tracked input whose name contains a newline is refused before staging. Staging it
            # changes the tree, so the build record is rewritten with the inputs the tree now gives.
            odd = root / "exercises/odd\nname.txt"
            odd.parent.mkdir(parents=True, exist_ok=True)
            odd.write_text("odd name\n")
            run(["git", "add", "--", str(odd.relative_to(root))], root, check=True, env=identity)
            staged_inputs = run(
                ["just", *JUSTFILE, "--evaluate", "edition_inputs"], root, check=True
            )
            record_inputs.write_text(staged_inputs.stdout + "\n")
            refused = run(["just", *JUSTFILE, "edition-archive"], root)
            self.assertNotEqual(refused.returncode, 0, refused.stdout)
            self.assertIn("newline", refused.stderr)
            run(
                ["git", "rm", "--cached", "--quiet", "--", str(odd.relative_to(root))],
                root,
                check=True,
                env=identity,
            )
            odd.unlink()
            record_inputs.write_text(recorded)

            # A release-assets rerun clears the previous release's attachments before any later
            # step runs; a PDF other than the recorded one is refused after the clearing, and a
            # rerun that fails leaves none of the previous attachments.
            attached = root / "build/artifacts/release"
            attached.mkdir(parents=True, exist_ok=True)
            (attached / "rethinking-work-0.0.0.tgz").write_bytes(b"an earlier release's archive\n")
            (attached / "SHA256SUMS").write_text("stale\n")
            record_file.write_text(release_reading(version, "0" * 64))
            run(["just", *JUSTFILE, "_clear-release-assets"], root, check=True)
            refused = run(["just", *JUSTFILE, "_read-pdf"], root)
            self.assertNotEqual(refused.returncode, 0, refused.stdout)
            self.assertIn("SHA-256", refused.stderr)
            self.assertEqual(list(attached.iterdir()), [])
            (attached / "rethinking-work-0.0.0.tgz").write_bytes(b"an earlier release's archive\n")
            (attached / "SHA256SUMS").write_text("stale\n")
            rerun = run(["just", *JUSTFILE, "release-assets"], root)
            self.assertNotEqual(rerun.returncode, 0, rerun.stdout)
            self.assertEqual(list(attached.iterdir()), [])
            # The failed rerun's build removed the stand-in PDF and its record; restore them so
            # the fill step below runs.
            stand_in(inputs.stdout + "\n")

            # A placeholder outside the declared names stops the archive instead of passing through.
            template = root / NOTES[0]
            template.write_text(
                template.read_text(encoding="utf-8") + "@FOO-BAR@\n", encoding="utf-8"
            )
            run(["git", "add", "--", NOTES[0]], root, check=True, env=identity)
            run(
                ["git", "commit", "--quiet", "--no-gpg-sign", "-m", "placeholder"],
                root,
                check=True,
                env=identity,
            )
            staged_inputs = run(
                ["just", *JUSTFILE, "--evaluate", "edition_inputs"], root, check=True
            )
            record_inputs.write_text(staged_inputs.stdout + "\n")
            malformed = run(["just", *JUSTFILE, "edition-archive"], root)
            self.assertNotEqual(malformed.returncode, 0, malformed.stdout)
            self.assertIn("names no declared value for @FOO-BAR@", malformed.stderr)


if __name__ == "__main__":
    unittest.main()
