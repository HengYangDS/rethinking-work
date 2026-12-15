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
import tomllib
import unittest
from datetime import datetime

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
SHAPES = {
    "book": r"[0-9a-f]{40}",
    "exercises": r"[0-9a-f]{40}",
    # A review read before the notes were reviewed with the trees records none.
    "notes": r"[0-9a-f]{40}|none",
    "python": r"\d+\.\d+",
    "subject": COMMIT,
    "against": COMMIT,
    "prose_against": COMMIT,
    "blocks_against": r"v\d+\.\d+\.\d+",
    "pdf": r"[0-9a-f]{64}|none",
    "version": r"\d+\.\d+\.\d+",
    "verdict": r"no finding|settled",
}


def git(*args, check=True):
    """A git command run at the repository root."""
    return subprocess.run(
        ["git", *args],
        cwd=ROOT,
        check=check,
        **QUIET,
    )


def head_tree(directory):
    """The git tree of a directory at the checked-out head."""
    return git("rev-parse", f"HEAD:{directory}").stdout.strip()


def head_python_line():
    """The Python line the toolchain declares at the checked-out head. The book and the reader
    note print the exercise command on it (`book-check` in book/metadata.typ), so it belongs to
    what a commands review reads, beside the trees."""
    declared = git("show", "HEAD:.config/mise/config.toml").stdout
    return tomllib.loads(declared)["tools"]["python"]


def release_tags():
    """Every tag named like a release, newest first: its tag date (None for a tag that carries
    none) and whether it carries a signature. The CIs fetch every tag (`GIT_FETCH_EXTRA_FLAGS`
    on GitLab)."""
    signed = "%(if)%(contents:signature)%(then)signed%(else)unsigned%(end)"
    tags = git(
        "for-each-ref",
        "--sort=-version:refname",
        "--sort=-taggerdate",
        f"--format=%(taggerdate:unix) %(refname:lstrip=2) {signed}",
        "refs/tags/v[0-9]*",
    ).stdout.split("\n")
    found = []
    for line in filter(None, tags):
        made, name, state = line.rsplit(" ", 2)
        if re.fullmatch(r"v\d+\.\d+\.\d+", name):
            found.append((int(made) if made else None, name, state))
    return found


def releases():
    """The tags that are releases: the ones that carry a signature and a tag date."""
    return [(made, name) for made, name, state in release_tags() if made and state == "signed"]


def unreadable_releases():
    """Release-named tags no check can read as a release. Skipping one would let a head pass
    against an older release's baseline, so the check that reads the baseline names it."""
    return [
        f"{name} ({'no signature' if state != 'signed' else 'no tag date'})"
        for made, name, state in release_tags()
        if not made or state != "signed"
    ]


def last_release(read, tags):
    """The release whose printed commands a review read at `read` compares with: the latest
    release made no later than the reading. Releases are tagged in turn on `main`, so the time
    alone names it; neither the reviewed commit, which a rewritten lane leaves on no fetched
    ref, nor the head, which a rebase can move past a later release, enters."""
    return next((name for made, name in tags if made <= read.timestamp()), None)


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
        cls.covering = [
            review
            for review in cls.record["commands"]
            if all(review.get(name) == value for name, value in cls.read.items())
        ]

    def test_the_record_holds_only_its_kinds(self):
        self.assertLessEqual(self.record.keys(), FIELDS.keys())
        self.assertLessEqual(len(self.record.get("release", [])), 1, "one release reading")

    def test_an_entry_holds_exactly_its_fields_in_their_shapes(self):
        for kind, fields in FIELDS.items():
            for entry in self.record.get(kind, []):
                with self.subTest(kind=kind, entry=entry.get("subject", entry.get("version"))):
                    self.assertEqual(set(entry), fields)
                    for field, shape in SHAPES.items():
                        if field in entry:
                            self.assertIsInstance(entry[field], str, field)
                            self.assertRegex(entry[field], rf"\A(?:{shape})\Z", field)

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
        # order of reading shows it.
        times = [review["read"] for review in self.record["commands"]]
        self.assertEqual(times, sorted(times))

    def test_the_latest_commands_review_of_the_head_names_the_last_release(self):
        # "Run every changed command, old against new": the old commands are the last release's.
        # A baseline copied from an older record names an older tag and fails here. When later
        # reviews cover the same trees, only the one read last is held.
        if not self.covering:
            self.skipTest("no commands review covers the head; the test above fails")
        review = max(self.covering, key=lambda item: item["read"])
        tags = releases()
        names = [name for _, name in tags]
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
