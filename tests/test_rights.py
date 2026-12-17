"""The rights notices against their sources.

The Neat Book notice is quoted verbatim from the release the package manifest pins; the notices
name every face the layout declares and every Typst package the manifest pins.
"""

import hashlib
import unittest

import edition

ROOT = edition.ROOT
NOTICES = ROOT / "publication/rights"
MANIFEST = ROOT / "publication/supply/typst-packages.sha256"


def unquoted(path):
    """The text under a blockquote's `> ` prefix, without the prefix."""
    body = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("> "):
            body.append(line[2:])
        elif line == ">":
            body.append("")
        else:
            raise AssertionError(f"{path.name} has a line outside the quotation: {line!r}")
    return "\n".join(body) + "\n"


def pinned():
    """Each file the package manifest pins, by its name in the package cache, to its SHA-256."""
    return {name: sha for sha, name in (line.split() for line in MANIFEST.read_text().splitlines())}


class RightsNotices(unittest.TestCase):
    def test_the_publisher_notice_is_the_pinned_original_verbatim(self):
        name = "preview/neat-book/0.1.0/THIRD_PARTY_NOTICES.md"
        body = unquoted(NOTICES / "neat-book-notice.md").encode("utf-8")
        self.assertEqual(hashlib.sha256(body).hexdigest(), pinned()[name])

    def test_the_notice_names_every_declared_face(self):
        text = (NOTICES / "third-party-notices.md").read_text(encoding="utf-8")
        for face in edition.declared()["declared faces"]:
            self.assertIn(face, text)

    def test_the_notices_name_every_pinned_package(self):
        text = "\n".join(
            path.read_text(encoding="utf-8")
            for path in (NOTICES / "third-party-notices.md", NOTICES / "neat-book-notice.md")
        ).lower()
        packages = {name.split("/")[1] for name in pinned() if name.startswith("preview/")}
        for package in sorted(packages):
            self.assertIn(package, text)
