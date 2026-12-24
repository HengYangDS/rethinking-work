"""The supply module against temporary caches and local archives, with no network.

`publication/supply/manifests.py` reads the four manifest kinds, checks every download and every
unpacked file against them, and fills a font directory and a Typst package cache only with files
that match. A fetch is the script this test passes; the archives and their addresses are local.
"""

import hashlib
import io
import json
import shlex
import shutil
import subprocess
import sys
import tarfile
import tempfile
import unittest
import zipfile
from pathlib import Path

from edition import QUIET, ROOT

from publication import presentation
from publication.supply import manifests

MODULE = ROOT / "publication/supply/manifests.py"
FAKE_FETCH = """
import json, pathlib, shutil, sys
sources, log, *args = sys.argv[1:]
target = pathlib.Path(args[args.index("--output") + 1])
url = args[-1]
with open(log, "a", encoding="utf-8") as stream:
    stream.write(url + "\\n")
shutil.copyfile(json.loads(pathlib.Path(sources).read_text())[url], target)
"""


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def write_zip(path: Path, members: dict[str, bytes]) -> None:
    with zipfile.ZipFile(path, "w") as archive:
        for name, data in members.items():
            archive.writestr(name, data)


def write_tar(path: Path, members: dict[str, bytes]) -> None:
    with tarfile.open(path, "w:gz") as archive:
        for name, data in members.items():
            info = tarfile.TarInfo(name)
            info.size = len(data)
            archive.addfile(info, io.BytesIO(data))


class Supply(unittest.TestCase):
    def setUp(self):
        scratch = tempfile.TemporaryDirectory(prefix="supply-")
        self.addCleanup(scratch.cleanup)
        self.root = Path(scratch.name)
        self.manifests = self.root / "manifests"
        self.manifests.mkdir()
        self.fonts = self.root / "fonts"
        self.cache = self.root / "cache"
        self.log = self.root / "fetched.log"
        self.sources = self.root / "sources.json"
        self.fetcher = self.root / "fetch.py"
        self.fetcher.write_text(FAKE_FETCH, encoding="utf-8")
        self.mapping: dict[str, str] = {}

    def fetch_command(self):
        # The stand-in needs the standard library alone; without -S coverage would attach to it.
        script = [str(self.fetcher), str(self.sources), str(self.log)]
        return shlex.join([sys.executable, "-S", *script])

    def fetched(self):
        return self.log.read_text().split() if self.log.exists() else []

    def write_manifests(self, archive: Path, faces: dict[str, str], **options):
        """Write the three font manifests for one archive; `faces` maps archive name to the
        manifest's face file name, and `options` may replace the faces or archive checksums."""
        address = archive.as_posix()
        self.mapping[address] = str(archive)
        self.sources.write_text(json.dumps(self.mapping))
        (self.manifests / "sample.url").write_text(address + "\n")
        archive_digest = options.get("archive_digest", sha256(archive.read_bytes()))
        (self.manifests / "ci-sample.sha256").write_text(
            f"{archive_digest}  build/runtime/work/ci-supply/sample/Sample.zip\n"
        )
        data = options.get("members", {})
        lines = []
        for archive_name, face in faces.items():
            digest = options.get("face_digest", sha256(data.get(archive_name, b"")))
            lines.append(f"{digest}  fonts/{face}\n")
        (self.manifests / "sample-faces.sha256").write_text("".join(lines))

    def run_module(self, *arguments):
        return subprocess.run(
            [sys.executable, "-I", str(MODULE), "--root", str(self.root), *arguments],
            check=False,
            **QUIET,
        )

    def fonts_command(self):
        return self.run_module(
            "fonts",
            "--manifests",
            str(self.manifests),
            "--fonts",
            str(self.fonts),
            "--fetch",
            self.fetch_command(),
        )

    def packages_command(self):
        return self.run_module(
            "packages",
            "--manifests",
            str(self.manifests),
            "--cache",
            str(self.cache),
            "--fetch",
            self.fetch_command(),
        )

    def sample_archive(self, members):
        archive = self.root / "Sample.zip"
        write_zip(archive, members)
        return archive

    def test_fonts_are_downloaded_checked_and_installed(self):
        members = {"Sample/Fonts/Regular.ttf": b"regular"}
        archive = self.sample_archive(members)
        self.write_manifests(archive, {"Sample/Fonts/Regular.ttf": "Regular.ttf"}, members=members)
        result = self.fonts_command()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("sample faces: installed", result.stdout)
        self.assertEqual((self.fonts / "Regular.ttf").read_bytes(), b"regular")
        self.assertEqual(self.fetched(), [archive.as_posix()])

    def test_fonts_already_present_are_not_downloaded(self):
        members = {"Sample/Fonts/Regular.ttf": b"regular"}
        archive = self.sample_archive(members)
        self.write_manifests(archive, {"Sample/Fonts/Regular.ttf": "Regular.ttf"}, members=members)
        self.assertEqual(self.fonts_command().returncode, 0)
        before = self.fetched()
        result = self.fonts_command()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("sample faces: present", result.stdout)
        self.assertEqual(self.fetched(), before)

    def test_a_face_in_the_archive_twice_is_refused(self):
        members = {"a/Regular.ttf": b"regular", "b/Regular.ttf": b"regular"}
        archive = self.sample_archive(members)
        self.write_manifests(archive, {"a/Regular.ttf": "Regular.ttf"}, members=members)
        result = self.fonts_command()
        self.assertEqual(result.returncode, 1)
        self.assertIn("2 times", result.stderr)
        self.assertFalse((self.fonts / "Regular.ttf").exists())

    def test_a_face_with_another_checksum_is_refused(self):
        members = {"Sample/Regular.ttf": b"regular"}
        archive = self.sample_archive(members)
        self.write_manifests(
            archive,
            {"Sample/Regular.ttf": "Regular.ttf"},
            members=members,
            face_digest="0" * 64,
        )
        result = self.fonts_command()
        self.assertEqual(result.returncode, 1)
        self.assertIn("Regular.ttf", result.stderr)
        self.assertFalse((self.fonts / "Regular.ttf").exists())

    def test_a_download_with_another_checksum_is_refused_before_unpacking(self):
        members = {"Sample/Regular.ttf": b"regular"}
        archive = self.sample_archive(members)
        self.write_manifests(
            archive,
            {"Sample/Regular.ttf": "Regular.ttf"},
            members=members,
            archive_digest="0" * 64,
        )
        result = self.fonts_command()
        self.assertEqual(result.returncode, 1)
        self.assertIn("manifest says", result.stderr)
        self.assertFalse((self.fonts / "Regular.ttf").exists())
        self.assertFalse((self.root / "build/runtime/work/ci-supply/sample-staged").exists())

    def test_a_face_manifest_with_no_faces_is_refused(self):
        archive = self.sample_archive({"Sample/Regular.ttf": b"regular"})
        self.write_manifests(archive, {})
        result = self.fonts_command()
        self.assertEqual(result.returncode, 1)
        self.assertIn("no faces listed", result.stderr)

    def test_a_download_path_that_leaves_the_root_is_refused(self):
        archive = self.sample_archive({"Sample/Regular.ttf": b"regular"})
        self.write_manifests(
            archive,
            {"Sample/Regular.ttf": "Regular.ttf"},
            members={"Sample/Regular.ttf": b"regular"},
        )
        (self.manifests / "ci-sample.sha256").write_text(
            f"{sha256(archive.read_bytes())}  ../escape.zip\n"
        )
        result = self.fonts_command()
        self.assertEqual(result.returncode, 1)
        self.assertIn("inside its root", result.stderr)
        self.assertFalse((self.root.parent / "escape.zip").exists())

    def test_checksums_refuse_a_malformed_line_and_a_repeated_path(self):
        good = f"{'a' * 64}  preview/pkg/1.0.0/typst.toml\n"
        for name, text in (
            ("malformed", "not a checksum\n"),
            ("repeated", good + f"{'b' * 64}  preview/pkg/1.0.0/typst.toml\n"),
        ):
            with self.subTest(name):
                manifest = self.root / f"{name}.sha256"
                manifest.write_text(text)
                with self.assertRaises(presentation.Refused) as caught:
                    manifests.checksums(manifest)
                self.assertEqual(caught.exception.status, 1)
                self.assertTrue(caught.exception.problem.title)

    def packages_manifest(self, members: dict[str, bytes], **changed):
        lines = []
        for name, data in members.items():
            digest = changed.get(name, sha256(data))
            lines.append(f"{digest}  {name}\n")
        (self.manifests / "typst-packages.sha256").write_text("".join(lines))

    def package_archive(self, package="pkg", version="1.0.0", members=None):
        archive = self.root / f"{package}-{version}.tar.gz"
        write_tar(
            archive, members or {"typst.toml": b"name = 'pkg'\n", "src/a.typ": b"#let a = 1\n"}
        )
        url = f"https://packages.typst.org/preview/{package}-{version}.tar.gz"
        self.mapping[url] = str(archive)
        self.sources.write_text(json.dumps(self.mapping))
        return archive

    def test_packages_are_unpacked_checked_and_installed(self):
        members = {
            "preview/pkg/1.0.0/typst.toml": b"name = 'pkg'\n",
            "preview/pkg/1.0.0/src/a.typ": b"#let a = 1\n",
        }
        self.package_archive()
        self.packages_manifest(members)
        result = self.packages_command()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("preview/pkg/1.0.0: installed", result.stdout)
        target = self.cache / "preview/pkg/1.0.0"
        self.assertEqual(
            (target / "typst.toml").read_bytes(), members["preview/pkg/1.0.0/typst.toml"]
        )
        self.assertEqual(
            (target / "src/a.typ").read_bytes(), members["preview/pkg/1.0.0/src/a.typ"]
        )
        self.assertEqual(self.fetched(), ["https://packages.typst.org/preview/pkg-1.0.0.tar.gz"])

    def test_packages_already_present_are_not_downloaded(self):
        members = {"preview/pkg/1.0.0/typst.toml": b"name = 'pkg'\n"}
        self.package_archive(members={"typst.toml": b"name = 'pkg'\n"})
        self.packages_manifest(members)
        self.assertEqual(self.packages_command().returncode, 0)
        before = self.fetched()
        result = self.packages_command()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("manifests.py packages: ok", result.stdout)
        self.assertIn("preview/pkg/1.0.0: present", result.stdout)
        self.assertEqual(self.fetched(), before)

    def test_a_package_file_with_another_checksum_is_refused_before_install(self):
        members = {
            "preview/pkg/1.0.0/typst.toml": b"name = 'pkg'\n",
            "preview/pkg/1.0.0/src/a.typ": b"#let a = 1\n",
        }
        self.package_archive()
        self.packages_manifest(members, **{"preview/pkg/1.0.0/src/a.typ": "0" * 64})
        result = self.packages_command()
        self.assertEqual(result.returncode, 1)
        self.assertIn("src/a.typ", result.stderr)
        self.assertFalse((self.cache / "preview/pkg/1.0.0").exists())
        self.assertEqual(list(self.cache.rglob("*.tmp")), [])

    def test_a_package_missing_a_listed_file_is_refused(self):
        members = {"preview/pkg/1.0.0/typst.toml": b"name = 'pkg'\n"}
        self.package_archive(members={"typst.toml": b"name = 'pkg'\n"})
        self.packages_manifest({**members, "preview/pkg/1.0.0/src/a.typ": b"#let a = 1\n"})
        result = self.packages_command()
        self.assertEqual(result.returncode, 1)
        self.assertIn("is not in the archive", result.stderr)
        self.assertFalse((self.cache / "preview/pkg/1.0.0").exists())

    def test_an_archive_member_that_leaves_its_directory_is_refused(self):
        members = {
            "typst.toml": b"name = 'pkg'\n",
            "../escape.txt": b"outside\n",
        }
        self.package_archive(members=members)
        self.packages_manifest({"preview/pkg/1.0.0/typst.toml": b"name = 'pkg'\n"})
        result = self.packages_command()
        self.assertEqual(result.returncode, 1)
        self.assertIn("cannot be unpacked", result.stderr)
        self.assertFalse((self.root / "build/runtime/work/escape.txt").exists())
        self.assertFalse((self.cache / "preview/pkg/1.0.0").exists())

    def test_json_document_for_fonts(self):
        members = {"Sample/Fonts/Regular.ttf": b"regular"}
        archive = self.sample_archive(members)
        self.write_manifests(archive, {"Sample/Fonts/Regular.ttf": "Regular.ttf"}, members=members)
        result = self.run_module(
            "--json",
            "fonts",
            "--manifests",
            str(self.manifests),
            "--fonts",
            str(self.fonts),
            "--fetch",
            self.fetch_command(),
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        document = json.loads(result.stdout)
        self.assertEqual(list(document), ["schema_version", "ok", "command", "fonts"])
        self.assertEqual(document["schema_version"], 1)
        self.assertIs(document["ok"], True)
        self.assertEqual(document["command"], "manifests.py fonts")
        self.assertEqual(document["fonts"], [{"name": "sample", "state": "installed"}])
        self.assertTrue(result.stdout.endswith("}\n"))
        self.assertEqual(result.stderr, "")

    def test_a_refusal_is_a_json_document_with_a_problem(self):
        archive = self.sample_archive({"Sample/Regular.ttf": b"regular"})
        self.write_manifests(archive, {})
        result = self.run_module(
            "--json",
            "fonts",
            "--manifests",
            str(self.manifests),
            "--fonts",
            str(self.fonts),
            "--fetch",
            self.fetch_command(),
        )
        self.assertEqual(result.returncode, 1)
        document = json.loads(result.stdout)
        self.assertEqual(list(document), ["schema_version", "ok", "command", "problem"])
        self.assertIs(document["ok"], False)
        self.assertEqual(document["command"], "manifests.py fonts")
        self.assertEqual(list(document["problem"]), ["title", "evidence", "impact", "fix"])
        self.assertIn("no faces listed", document["problem"]["evidence"])
        self.assertEqual(result.stderr, "")

    def test_a_refusal_speaks_as_a_human_frame(self):
        archive = self.sample_archive({"Sample/Regular.ttf": b"regular"})
        self.write_manifests(archive, {})
        result = self.fonts_command()
        self.assertEqual(result.returncode, 1)
        self.assertEqual(result.stdout, "")
        lines = result.stderr.splitlines()
        self.assertEqual(lines[0], "manifests.py fonts: refused")
        for label in ("title:", "evidence:", "impact:", "fix:"):
            self.assertTrue(any(line.startswith(label) for line in lines), label)


class FetchFailures(Supply):
    def fonts_json(self, fetch):
        return self.run_module(
            "--json",
            "fonts",
            "--manifests",
            str(self.manifests),
            "--fonts",
            str(self.fonts),
            "--fetch",
            fetch,
        )

    def test_a_fetch_command_that_cannot_start_is_a_json_refusal(self):
        members = {"Sample/Fonts/Regular.ttf": b"regular"}
        archive = self.sample_archive(members)
        self.write_manifests(archive, {"Sample/Fonts/Regular.ttf": "Regular.ttf"}, members=members)
        result = self.fonts_json("/no/such/command")
        self.assertEqual(result.returncode, 1, result.stderr)
        document = json.loads(result.stdout)
        self.assertEqual(document["problem"]["title"], "the fetch command cannot start")
        self.assertEqual(result.stderr, "")

    def test_a_fetch_command_that_does_not_parse_is_a_json_refusal(self):
        members = {"Sample/Fonts/Regular.ttf": b"regular"}
        archive = self.sample_archive(members)
        self.write_manifests(archive, {"Sample/Fonts/Regular.ttf": "Regular.ttf"}, members=members)
        result = self.fonts_json("'unbalanced")
        self.assertEqual(result.returncode, 1, result.stderr)
        document = json.loads(result.stdout)
        self.assertEqual(document["problem"]["title"], "the fetch command cannot start")
        self.assertEqual(result.stderr, "")

    def test_a_fetch_that_writes_no_file_is_a_json_refusal(self):
        members = {"Sample/Fonts/Regular.ttf": b"regular"}
        archive = self.sample_archive(members)
        self.write_manifests(archive, {"Sample/Fonts/Regular.ttf": "Regular.ttf"}, members=members)
        result = self.fonts_json("true")
        self.assertEqual(result.returncode, 1, result.stderr)
        document = json.loads(result.stdout)
        self.assertEqual(document["problem"]["title"], "a download wrote no file")
        self.assertIn("wrote no file", document["problem"]["evidence"])

    def test_a_failed_fetch_puts_its_output_in_the_problem(self):
        members = {"Sample/Fonts/Regular.ttf": b"regular"}
        archive = self.sample_archive(members)
        self.write_manifests(archive, {"Sample/Fonts/Regular.ttf": "Regular.ttf"}, members=members)
        result = self.fonts_json(shlex.join(["sh", "-c", "echo boom >&2; exit 4"]))
        self.assertEqual(result.returncode, 1, result.stderr)
        document = json.loads(result.stdout)
        self.assertEqual(document["problem"]["title"], "a download failed")
        self.assertIn("exit 4", document["problem"]["evidence"])
        self.assertIn("boom", document["problem"]["evidence"])

    def test_a_noisy_fetch_keeps_standard_output_for_the_document(self):
        members = {"Sample/Fonts/Regular.ttf": b"regular"}
        archive = self.sample_archive(members)
        self.write_manifests(archive, {"Sample/Fonts/Regular.ttf": "Regular.ttf"}, members=members)
        noisy = self.root / "noisy-fetch.py"
        noisy.write_text(
            "import runpy, sys\n"
            "print('status 200')\n"
            "sys.argv = [sys.argv[1], *sys.argv[2:]]\n"
            "runpy.run_path(sys.argv[0], run_name='__main__')\n",
            encoding="utf-8",
        )
        fetch = shlex.join(
            [sys.executable, str(noisy), str(self.fetcher), str(self.sources), str(self.log)]
        )
        result = self.fonts_json(fetch)
        self.assertEqual(result.returncode, 0, result.stderr)
        document = json.loads(result.stdout)
        self.assertEqual(document["fonts"], [{"name": "sample", "state": "installed"}])
        records = [json.loads(line) for line in result.stderr.splitlines()]
        self.assertEqual(records[-1]["message"], "the fetch command printed")
        self.assertIn("status 200", records[-1]["output"])

    def test_a_file_left_by_an_earlier_download_is_not_taken_for_this_one(self):
        members = {"Sample/Fonts/Regular.ttf": b"regular"}
        archive = self.sample_archive(members)
        self.write_manifests(archive, {"Sample/Fonts/Regular.ttf": "Regular.ttf"}, members=members)
        self.assertEqual(self.fonts_command().returncode, 0)
        shutil.rmtree(self.fonts)
        result = self.fonts_json("true")
        self.assertEqual(result.returncode, 1, result.stderr)
        document = json.loads(result.stdout)
        self.assertEqual(document["problem"]["title"], "a download wrote no file")
        self.assertIn("wrote no file", document["problem"]["evidence"])
        self.assertEqual(list((self.root / "build").rglob("*.fetch")), [])
        self.assertFalse((self.fonts / "Regular.ttf").exists())

    def test_a_package_archive_left_by_an_earlier_download_is_not_taken_for_this_one(self):
        members = {"preview/pkg/1.0.0/typst.toml": b"name = 'pkg'\n"}
        self.package_archive(members={"typst.toml": b"name = 'pkg'\n"})
        self.packages_manifest(members)
        self.assertEqual(self.packages_command().returncode, 0)
        shutil.rmtree(self.cache)
        result = self.run_module(
            "--json",
            "packages",
            "--manifests",
            str(self.manifests),
            "--cache",
            str(self.cache),
            "--fetch",
            "true",
        )
        self.assertEqual(result.returncode, 1, result.stderr)
        document = json.loads(result.stdout)
        self.assertEqual(document["problem"]["title"], "a download wrote no file")
        self.assertFalse((self.cache / "preview/pkg/1.0.0").exists())

    def test_a_later_font_failure_keeps_the_earlier_font_and_says_so(self):
        first = {"Sample/Fonts/Regular.ttf": b"regular"}
        archive = self.sample_archive(first)
        self.write_manifests(archive, {"Sample/Fonts/Regular.ttf": "Regular.ttf"}, members=first)
        self.assertEqual(self.fonts_command().returncode, 0)
        second = self.root / "Second.zip"
        second_members = {"Second/Fonts/Second.ttf": b"second"}
        write_zip(second, second_members)
        (self.manifests / "second.url").write_text(second.as_posix() + "\n")
        (self.manifests / "ci-second.sha256").write_text(
            f"{sha256(second.read_bytes())}  build/runtime/work/ci-supply/second/Second.zip\n"
        )
        (self.manifests / "second-faces.sha256").write_text(
            f"{sha256(second_members['Second/Fonts/Second.ttf'])}  fonts/Second.ttf\n"
        )
        result = self.fonts_json("true")
        self.assertEqual(result.returncode, 1, result.stderr)
        document = json.loads(result.stdout)
        self.assertEqual(document["problem"]["title"], "a download wrote no file")
        self.assertEqual(
            document["problem"]["impact"],
            "nothing from the failed item was installed; earlier work remains",
        )
        self.assertTrue((self.fonts / "Regular.ttf").is_file())
        self.assertFalse((self.fonts / "Second.ttf").exists())

    def test_an_address_with_a_nul_byte_is_a_json_refusal(self):
        members = {"Sample/Fonts/Regular.ttf": b"regular"}
        archive = self.sample_archive(members)
        self.write_manifests(archive, {"Sample/Fonts/Regular.ttf": "Regular.ttf"}, members=members)
        (self.manifests / "sample.url").write_bytes(archive.as_posix().encode() + b"\x00\n")
        result = self.fonts_json(self.fetch_command())
        self.assertEqual(result.returncode, 1, result.stderr)
        document = json.loads(result.stdout)
        self.assertEqual(document["problem"]["title"], "the fetch command cannot start")
        self.assertEqual(result.stderr, "")

    def test_two_streams_of_a_failed_fetch_keep_a_line_between_them(self):
        members = {"Sample/Fonts/Regular.ttf": b"regular"}
        archive = self.sample_archive(members)
        self.write_manifests(archive, {"Sample/Fonts/Regular.ttf": "Regular.ttf"}, members=members)
        code = (
            "import sys; sys.stdout.write('status: 1'); "
            "sys.stderr.write('connection reset'); sys.exit(4)"
        )
        result = self.fonts_json(shlex.join([sys.executable, "-c", code]))
        self.assertEqual(result.returncode, 1, result.stderr)
        document = json.loads(result.stdout)
        evidence = document["problem"]["evidence"]
        self.assertEqual(
            evidence,
            f"fetching {archive.as_posix()} failed with exit 4: status: 1\nconnection reset",
        )


if __name__ == "__main__":
    unittest.main()
