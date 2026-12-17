"""Hold a head that changes the book's text or exercises to its recorded reviews.

`publication/acceptance/reviews.toml` records each review of the printed commands, each
reading of changed passages and each release reading, every entry with exactly its declared
fields: what was read, against what, when, the verdict and how many points were settled and
declined. The reviewers' findings stay in their local evidence folders and are neither named
nor copied; the record is what the proof and the CIs read. A head passes when its `book/` and
`exercises/` trees, the reader notes in `publication/notes/` and the Python line its printed
commands name are those of a commands review and its `book/` tree is that of a reading, and when
the latest commands review that covers it names the last release as its baseline.
See docs/publication-acceptance.md.
"""

import re
import subprocess
import tempfile
import tomllib
import unittest
from datetime import UTC, datetime
from itertools import pairwise
from pathlib import Path

from edition import QUIET, ROOT

RECORD = ROOT / "publication/acceptance/reviews.toml"
# The fields of each kind of entry, and no others, each value in its shape: a record holds no
# reviewer's words and no path.
REVIEW = {"read", "verdict", "settled", "declined"}
FIELDS = {
    "commands": {
        "book",
        "exercises",
        "notes",
        "python",
        "subject",
        "blocks_against",
        "prose_against",
        "pdf",
    }
    | REVIEW,
    "reading": {"book", "subject", "against"} | REVIEW,
    "release": {"version", "pdf"} | REVIEW,
}
COMMIT = r"[0-9a-f]{7,40}"
HEX40 = r"[0-9a-f]{40}"
HEX64 = r"[0-9a-f]{64}"
# Each kind's string fields in their shapes: a release always records the PDF's SHA-256, while a
# commands review of printed text alone may hold "none".
SHAPES = {
    "commands": {
        "book": HEX40,
        "exercises": HEX40,
        # A review read before the notes were reviewed with the trees records none.
        "notes": f"{HEX40}|none",
        "python": r"\d+\.\d+",
        "subject": COMMIT,
        "blocks_against": r"v\d+\.\d+\.\d+",
        "prose_against": COMMIT,
        "pdf": f"{HEX64}|none",
        "verdict": r"no finding|settled",
    },
    "reading": {
        "book": HEX40,
        "subject": COMMIT,
        "against": COMMIT,
        "verdict": r"no finding|settled",
    },
    "release": {
        "version": r"\d+\.\d+\.\d+",
        "pdf": HEX64,
        "verdict": r"no finding|settled",
    },
}


def git(*args, root=ROOT, check=True):
    """A git command run at a repository root."""
    return subprocess.run(
        ["git", *args],
        cwd=root,
        check=check,
        **QUIET,
    )


def blob_at(commit, path, root=ROOT):
    """The blob of one tracked path at a commit, or None when the commit is not in this clone."""
    found = git("rev-parse", f"{commit}:{path}", root=root, check=False)
    return found.stdout.strip() or None


def check_file():
    """The exercise check file the reader note counts its tests from, as book/metadata.typ
    declares it."""
    declared = git("show", "HEAD:book/metadata.typ").stdout
    match = re.search(r'(?m)^#let book-checks = "([^"]+)"', declared)
    if match is None:
        raise AssertionError("book/metadata.typ declares no book-checks file")
    return match.group(1)


def shape_problems(kind, entry):
    """The string fields of an entry that hold a value outside the shape its kind declares."""
    return [
        field
        for field, shape in SHAPES[kind].items()
        if field in entry
        and not (isinstance(entry[field], str) and re.fullmatch(shape, entry[field]))
    ]


def comments_in_entries(text):
    """The line numbers of `#` inside the record's entries; the header above the first entry may
    hold comments."""
    lines = text.splitlines()
    first = next(
        (index for index, line in enumerate(lines) if line.lstrip().startswith("[[")), len(lines)
    )
    return [number for number, line in enumerate(lines[first:], first + 1) if "#" in line]


def out_of_order(times):
    """The adjacent pairs of review times that do not come strictly after one another."""
    return [(before, after) for before, after in pairwise(times) if after <= before]


def main_ref(root=ROOT):
    """The ref naming the publication peer's `main`: the remote-tracking branch when the clone
    has one, else the local branch. A local branch can lag the peer's main, where a fetched
    release tag sits merged and would then read as outside main."""
    refs = git(
        "for-each-ref", "--format=%(refname)", "refs/heads/main", "refs/remotes/*/main", root=root
    ).stdout.split()
    if not refs:
        raise AssertionError("no ref names main in this clone; fetch main")
    return next((ref for ref in refs if ref.startswith("refs/remotes/")), refs[0])


def head_tree(directory):
    """The git tree of a directory at the checked-out head."""
    return git("rev-parse", f"HEAD:{directory}").stdout.strip()


def head_python_line():
    """The Python line the toolchain declares at the checked-out head. The book and the reader
    note print the exercise command on it (`book-check` in book/metadata.typ), so it belongs to
    what a commands review reads, beside the trees."""
    declared = git("show", "HEAD:.config/mise/config.toml").stdout
    return tomllib.loads(declared)["tools"]["python"]


def version_tags(root=ROOT, merged=None):
    """Every tag named like a version, newest first: its tag date (None for a tag that carries
    none) and whether it carries a signature. `merged` keeps only tags on that ref. The CI's
    checkout fetches every tag (`fetch-depth: 0`)."""
    signed = "%(if)%(contents:signature)%(then)signed%(else)unsigned%(end)"
    tags = git(
        "for-each-ref",
        *([f"--merged={merged}"] if merged else []),
        "--sort=-version:refname",
        "--sort=-taggerdate",
        f"--format=%(taggerdate:unix) %(refname:lstrip=2) {signed}",
        "refs/tags/v[0-9]*",
        root=root,
    ).stdout.split("\n")
    found = []
    for line in filter(None, tags):
        made, name, state = line.rsplit(" ", 2)
        if re.fullmatch(r"v\d+\.\d+\.\d+", name):
            found.append((int(made) if made else None, name, state))
    return found


def releases(root=ROOT):
    """The tags that are releases: the signed, dated version tags on `main`, the one branch a
    version is released from; a signed tag on a lane is not a release (edition-delivery)."""
    return [
        (made, name)
        for made, name, state in version_tags(root, merged=main_ref(root))
        if made and state == "signed"
    ]


def unreadable_releases(root=ROOT):
    """Release-named tags no check can read as a release. Skipping one would let a head pass
    against an older release's baseline, so the check that reads the baseline names it."""
    return [
        f"{name} ({'no signature' if state != 'signed' else 'no tag date'})"
        for made, name, state in version_tags(root)
        if not made or state != "signed"
    ]


def covers(review, read, checks):
    """Whether a commands review covers the head: its recorded trees, notes and Python line are
    the head's, and the declared exercise check file, whose test count the reader note prints, is
    the same at the reviewed commit as at the head."""
    return all(review.get(name) == value for name, value in read.items()) and (
        blob_at(review["subject"], check_file()) == checks
    )


def last_release(read, tags):
    """The release whose printed commands a review read at `read` compares with: the latest
    release made no later than the reading. Releases are tagged in turn on `main`, so the time
    alone names it; neither the reviewed commit, which a rewritten lane leaves on no fetched
    ref, nor the head, which a rebase can move past a later release, enters."""
    return next((name for made, name in tags if made <= read.timestamp()), None)


def latest_reviews(reviews):
    """Every review read at the latest instant: a tie holds all of them, not only the first."""
    latest = max(review["read"] for review in reviews)
    return [review for review in reviews if review["read"] == latest]


class RecordedReviews(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.record = tomllib.loads(RECORD.read_text(encoding="utf-8"))
        cls.trees = {name: head_tree(name) for name in ("book", "exercises")}
        cls.read = {
            **cls.trees,
            "notes": head_tree("publication/notes"),
            "python": head_python_line(),
        }
        cls.checks = blob_at("HEAD", check_file())
        cls.covering = [
            review for review in cls.record["commands"] if covers(review, cls.read, cls.checks)
        ]

    def test_the_record_holds_only_its_kinds(self):
        self.assertLessEqual(self.record.keys(), FIELDS.keys())
        self.assertLessEqual(len(self.record.get("release", [])), 1, "one release reading")

    def test_an_entry_holds_exactly_its_fields_in_their_shapes(self):
        for kind, fields in FIELDS.items():
            self.assertEqual(set(SHAPES[kind]), fields - {"read", "settled", "declined"})
            for entry in self.record.get(kind, []):
                with self.subTest(kind=kind, entry=entry.get("subject", entry.get("version"))):
                    self.assertEqual(set(entry), fields)
                    self.assertEqual(shape_problems(kind, entry), [])

    def test_a_release_entry_records_the_pdf_digest(self):
        release = {
            "version": "1.2.3",
            "pdf": "none",
            "read": datetime(2026, 1, 1, tzinfo=UTC),
            "verdict": "no finding",
            "settled": 0,
            "declined": 0,
        }
        self.assertEqual(shape_problems("release", release), ["pdf"])
        commands = {
            "book": "0" * 40,
            "exercises": "0" * 40,
            "notes": "none",
            "python": "3.14",
            "subject": "aaaaaaa",
            "blocks_against": "v1.0.0",
            "prose_against": "aaaaaaa",
            "pdf": "none",
            "read": release["read"],
            "verdict": "no finding",
            "settled": 0,
            "declined": 0,
        }
        self.assertEqual(shape_problems("commands", commands), [])

    def test_the_record_holds_no_comment_inside_an_entry(self):
        text = RECORD.read_text(encoding="utf-8")
        self.assertEqual(comments_in_entries(text), [])
        self.assertIn("declined = 0", text)
        edited = text.replace("declined = 0", "declined = 0 # see /local/reviewer/findings.txt", 1)
        self.assertEqual(len(comments_in_entries(edited)), 1)

    def test_a_review_tied_at_the_latest_instant_is_held_with_its_tie(self):
        first = {"read": datetime(2026, 1, 1, tzinfo=UTC), "blocks_against": "v1.0.1"}
        tie = {"read": first["read"], "blocks_against": "v1.0.0"}
        self.assertEqual(out_of_order([first["read"], tie["read"]]), [(first["read"], tie["read"])])
        self.assertEqual(latest_reviews([first, tie]), [first, tie])

    def test_a_local_main_behind_the_peers_main_keeps_the_peers_release(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            person = ["-c", "user.name=t", "-c", "user.email=t@example.invalid"]
            git("init", "-q", "-b", "main", root=root)
            git(*person, "commit", "-q", "--allow-empty", "-m", "old main", root=root)
            git("checkout", "-q", "-b", "release", root=root)
            git(*person, "commit", "-q", "--allow-empty", "-m", "released", root=root)
            git("checkout", "-q", "main", root=root)
            git("update-ref", "refs/remotes/github/main", "release", root=root)
            key = root / "key"
            subprocess.run(
                ["ssh-keygen", "-q", "-t", "ed25519", "-N", "", "-f", str(key)], check=True, **QUIET
            )
            signed = ["-c", "gpg.format=ssh", "-c", f"user.signingkey={key}.pub"]
            git(
                *person,
                *signed,
                "tag",
                "-s",
                "-m",
                "release",
                "v1.2.2",
                "refs/remotes/github/main",
                root=root,
            )
            self.assertEqual(main_ref(root), "refs/remotes/github/main")
            self.assertEqual([name for _, name in releases(root)], ["v1.2.2"])

    def test_a_review_of_another_exercise_check_file_does_not_cover(self):
        review = {**self.read, "subject": "HEAD"}
        self.assertTrue(covers(review, self.read, self.checks))
        older = {**self.read, "subject": "29ffabd4b410ecd51c3b7554f3fda817e154f966"}
        self.assertFalse(covers(older, self.read, self.checks))

    def test_a_signed_version_tag_outside_main_is_not_a_release(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            person = ["-c", "user.name=t", "-c", "user.email=t@example.invalid"]
            git("init", "-q", "-b", "main", root=root)
            git(*person, "commit", "-q", "--allow-empty", "-m", "main", root=root)
            git("checkout", "-q", "-b", "lane", root=root)
            git(*person, "commit", "-q", "--allow-empty", "-m", "lane", root=root)
            key = root / "key"
            subprocess.run(
                ["ssh-keygen", "-q", "-t", "ed25519", "-N", "", "-f", str(key)], check=True, **QUIET
            )
            signed = ["-c", "gpg.format=ssh", "-c", f"user.signingkey={key}.pub"]
            git(*person, *signed, "tag", "-s", "-m", "lane", "v1.2.3", root=root)
            git(*person, *signed, "tag", "-s", "-m", "main", "v1.2.2", "main", root=root)
            self.assertEqual([name for _, name in releases(root)], ["v1.2.2"])
            self.assertEqual(unreadable_releases(root), [])

    def test_a_verdict_agrees_with_its_points(self):
        # "no finding" counts no point; "settled" counts each point settled, or declined with its
        # reason. The counts cannot show an open point: a review with one is not recorded.
        for kind in FIELDS:
            for entry in self.record.get(kind, []):
                with self.subTest(kind=kind, entry=entry.get("subject", entry.get("version"))):
                    counts = (entry["settled"], entry["declined"])
                    self.assertTrue(all(type(n) is int and n >= 0 for n in counts), counts)
                    self.assertEqual(entry["verdict"] == "settled", sum(counts) > 0)

    def test_the_head_has_a_commands_review_of_its_text_and_exercises(self):
        self.assertTrue(
            self.covering,
            f"no commands review records the trees, the notes and the Python line {self.read}",
        )

    def test_a_review_time_carries_its_offset(self):
        # A time without its offset would be read in the runner's own time zone.
        for kind in FIELDS:
            for review in self.record.get(kind, []):
                with self.subTest(kind=kind, entry=review.get("subject", review.get("version"))):
                    self.assertIsInstance(review["read"], datetime)
                    self.assertIsNotNone(review["read"].utcoffset(), "read carries no offset")

    def test_commands_reviews_are_recorded_in_the_order_they_were_read(self):
        # A record copied whole from an older one carries the older time and its baseline; the
        # order of reading shows it, and two reviews read at one instant hide the second behind
        # the first.
        times = [review["read"] for review in self.record["commands"]]
        self.assertEqual(out_of_order(times), [])

    def test_the_latest_commands_review_of_the_head_names_the_last_release(self):
        # "Run every changed command, old against new": the old commands are the last release's.
        # A baseline copied from an older record names an older tag and fails here. When later
        # reviews cover the same trees, every review read at the latest instant is held.
        if not self.covering:
            self.skipTest("no commands review covers the head; the test above fails")
        tags = releases()
        names = [name for _, name in tags]
        for review in latest_reviews(self.covering):
            self.assertIn(
                review["blocks_against"], names, "not a release in this clone; fetch the tags"
            )
            self.assertEqual(review["blocks_against"], last_release(review["read"], tags))

    def test_every_release_tag_carries_a_signature_and_a_date(self):
        # A lightness or unsigned tag named like a release is invisible to `releases()`, so a head
        # recording it as its baseline would silently pass against an older release's.
        self.assertEqual(unreadable_releases(), [], "release-named tags no check can read")

    def test_the_head_has_a_reading_of_its_text(self):
        covered = [
            item["subject"] for item in self.record["reading"] if item["book"] == self.trees["book"]
        ]
        self.assertTrue(covered, f"no reading records book/ {self.trees['book']}")


if __name__ == "__main__":
    unittest.main()
