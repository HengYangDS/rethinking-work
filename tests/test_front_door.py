"""Hold README.md's reader section to the declarations it repeats.

README.md's first section is the reader's: where the latest edition is downloaded, how an error
is reported, how the book is cited, and the licence. Markdown cannot read the edition's
declarations, so this test holds what the section repeats from `book/metadata.typ`: the release
and issue pages are those of the declared address and of no other, and the title, the subtitle,
the author, the companion appendix's title and the names of the archive's note and practice pack
are the declared ones, and the archive it names is the one `publication/justfile` builds. Every
repository path the section links to exists, and the licence file is among them. Links are read
in their inline form, and the section may use no other; a forge address printed in the section
is held like a link. The other appendix title it quotes is not a declaration; that title and the
rest of the prose are read, not tested.
"""

import functools
import re
import unittest
from pathlib import PurePosixPath
from urllib.parse import unquote, urlsplit

from edition import ROOT, evaluate

FORGE_PAGES = ("releases", "issues")


@functools.cache
def identity():
    """The address and the names of the edition, as book/metadata.typ declares them."""
    return evaluate(
        '{ import "/book/metadata.typ": *; (home: book-home, title: book-title,'
        " subtitle: book-subtitle, author: book-author, companion: book-companion,"
        " note: book-note, pack: book-pack) }",
        inputs=(),
        within=None,
    )


def reader_section():
    """README.md's first second-level section, without code blocks and comments."""
    text = (ROOT / "README.md").read_text(encoding="utf-8")
    text = re.sub(r"^```.*?^```$|<!--.*?-->", "", text, flags=re.MULTILINE | re.DOTALL)
    sections = re.split(r"^(?=## )", text, flags=re.MULTILINE)
    assert len(sections) > 1, "README.md has no second-level section"
    return sections[1]


def link_targets():
    """The target of every inline link in the reader section, without a title."""
    return re.findall(r"\]\(\s*<?([^)\s>]+)>?[^)]*\)", reader_section())


def forge_addresses():
    """Every address of a release or issue page in the reader section, linked or printed."""
    printed = re.findall(r"https://[^\s)`>]+", reader_section())
    return [
        address.rstrip("/")
        for address in link_targets() + printed
        if set(FORGE_PAGES) & set(PurePosixPath(urlsplit(address).path).parts)
    ]


def archive_name():
    """The project name and the extension the edition archive takes in publication/justfile."""
    text = (ROOT / "publication/justfile").read_text(encoding="utf-8")
    project = re.search(r'^project := "([^"]+)"$', text, re.MULTILINE).group(1)
    extension = re.search(r'^archive := .*"(\.[a-z.]+)"$', text, re.MULTILINE).group(1)
    return project, extension


class ReaderSection(unittest.TestCase):
    def test_the_release_and_issue_pages_are_those_of_the_declared_home(self):
        home = "https://" + identity()["home"]
        for page in FORGE_PAGES:
            self.assertIn(f"{home}/{page}", [target.rstrip("/") for target in link_targets()])
        for address in forge_addresses():
            self.assertTrue(address.startswith(home + "/"), address)

    def test_the_archive_it_names_is_the_one_the_justfile_builds(self):
        project, extension = archive_name()
        pattern = re.escape(project) + r"-\S+" + re.escape(extension)
        spans = re.findall(r"`([^`]+)`", reader_section())
        self.assertTrue(any(re.fullmatch(pattern, span) for span in spans), pattern)

    def test_the_names_are_the_declared_ones(self):
        section = reader_section()
        for name in ("title", "subtitle", "author", "companion", "note", "pack"):
            self.assertIn(identity()[name], section, name)

    def test_the_repository_paths_it_links_to_exist(self):
        paths = [
            unquote(urlsplit(target).path)
            for target in link_targets()
            if not urlsplit(target).scheme and urlsplit(target).path
        ]
        self.assertIn("LICENSE", paths)
        for relative in paths:
            path = (ROOT / relative).resolve()
            self.assertTrue(path.is_relative_to(ROOT) and path.exists(), relative)

    def test_every_link_is_inline(self):
        heading = reader_section().splitlines()[0]
        self.assertNotRegex(reader_section(), r"(?m)^\[[^\]]+\]:\s", heading)


if __name__ == "__main__":
    unittest.main()
