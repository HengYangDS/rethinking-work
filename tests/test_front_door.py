"""Hold README.md's reader section to the declarations it repeats.

README.md's first section is the reader's: the book's title and author, where the latest edition is
downloaded, how an error is reported, how the book is cited, where the exercises, the conditions of
the book's runs and the grounds of its main conclusions are, where a contributor starts, and the
licence. Markdown cannot read the edition's declarations, so this test holds what the section
repeats from `book/metadata.typ`: the release and issue pages are those of the declared address and
of no other; the line under the heading gives the declared title and subtitle as the book's name
and the declared author; the folder, the archive's note, the practice pack and the companion
appendix are named in quotation marks by their declared names; and the archive it names is the one
`publication/justfile` builds. Every repository path the section links to is tracked, the licence
file among them. Links are read in their inline form, and README.md may use no other; a forge
address printed in the section is held like a link. The other appendix title it quotes is not a
declaration; that title and the rest of the prose are read, not tested.

CITATION.cff is the citation GitHub offers beside the front page. It repeats the declared title and
subtitle, the author and the address, the version in VERSION, the date of that version's Changelog
section and the licence pyproject.toml names, at the top and in the book it prefers to be cited as;
this test holds those, and leaves its message to be read.
"""

import functools
import posixpath
import re
import subprocess
import tomllib
import unittest
from pathlib import PurePosixPath
from urllib.parse import unquote, urlsplit

from edition import QUIET, ROOT, evaluate

FORGE_PAGES = ("releases", "issues")
# Characters an address may hold (RFC 3986), and the punctuation that ends a sentence after one.
ADDRESS = r"https?://[A-Za-z0-9._~:/?#@!$&'*+,;=%-]+"
TRAILING = ".,;:!?*_~'"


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


def without_code(text):
    """Markdown text without fenced code blocks and comments."""
    return re.sub(r"^(```|~~~).*?^\1[`~]*$|<!--.*?-->", "", text, flags=re.MULTILINE | re.DOTALL)


def readme():
    return without_code((ROOT / "README.md").read_text(encoding="utf-8"))


def reader_section():
    """README.md's first second-level section, without code blocks and comments."""
    sections = re.split(r"^(?=## )", readme(), flags=re.MULTILINE)
    assert len(sections) > 1, "README.md has no second-level section"
    return sections[1]


def link_targets():
    """Every inline link target in the reader section, outside code spans, without a title."""
    prose = re.sub(r"`[^`]*`", "", reader_section())
    return [
        bracketed or bare
        for bracketed, bare in re.findall(r"\]\(\s*(?:<([^>]*)>|([^)\s]+))", prose)
    ]


def forge_addresses():
    """Every address of a release or issue page in the reader section, linked or printed."""
    printed = [address.rstrip(TRAILING) for address in re.findall(ADDRESS, reader_section())]
    return [
        address.rstrip("/")
        for address in link_targets() + printed
        if set(FORGE_PAGES) & set(PurePosixPath(urlsplit(address).path).parts)
    ]


def archive_name():
    """The archive's file name as publication/justfile builds it, around the version it carries."""
    path = subprocess.run(
        ["just", "--justfile", "publication/justfile", "--evaluate", "archive"],
        cwd=ROOT,
        **QUIET,
        check=True,
    ).stdout.strip()
    version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
    name = PurePosixPath(path).name
    assert name.count(version) == 1, name
    return name.split(version)


@functools.cache
def tracked():
    """Every file Git tracks in the repository, by its exact name."""
    listed = subprocess.run(["git", "ls-files", "-z"], cwd=ROOT, **QUIET, check=True).stdout
    return {name for name in listed.split("\0") if name}


def is_tracked(relative):
    """A tracked file, or a folder that holds one, named with its exact case."""
    folder = relative.rstrip("/") + "/"
    return relative in tracked() or any(name.startswith(folder) for name in tracked())


def citation():
    """CITATION.cff as the scalars under each key path, such as `preferred-citation.authors.alias`.

    The file keeps YAML's block style, one key to a line and list items as `- key: value`, so
    reading it by indentation is enough; a key that occurs twice under one path keeps both values.
    """
    values, keys = {}, []
    for line in (ROOT / "CITATION.cff").read_text(encoding="utf-8").splitlines():
        body = line.strip()
        if not body or body.startswith("#"):
            continue
        indent = len(line) - len(line.lstrip(" "))
        if body.startswith("- "):
            body, indent = body[2:], indent + 2
        key, _, value = body.partition(":")
        keys = [(depth, name) for depth, name in keys if depth < indent]
        if value.strip():
            path = ".".join([name for _, name in keys] + [key])
            values.setdefault(path, []).append(value.strip().strip('"'))
        else:
            keys.append((indent, key))
    return values


def changelog_date(version):
    """The date of the Changelog section headed by `version`."""
    text = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    dates = re.findall(
        rf"^## \[{re.escape(version)}\] - (\d{{4}}-\d{{2}}-\d{{2}})$", text, re.MULTILINE
    )
    assert len(dates) == 1, f"one dated section for {version}"
    return dates[0]


class ReaderSection(unittest.TestCase):
    def test_the_release_and_issue_pages_are_those_of_the_declared_home(self):
        home = "https://" + identity()["home"]
        for page in FORGE_PAGES:
            self.assertIn(f"{home}/{page}", [target.rstrip("/") for target in link_targets()])
        for address in forge_addresses():
            self.assertTrue(address.startswith(home + "/"), address)

    def test_the_archive_it_names_is_the_one_the_justfile_builds(self):
        prefix, suffix = archive_name()
        pattern = re.escape(prefix) + r"\S+" + re.escape(suffix)
        spans = re.findall(r"`([^`]+)`", reader_section())
        self.assertTrue(any(re.fullmatch(pattern, span) for span in spans), pattern)

    def test_the_names_are_the_declared_ones(self):
        names = identity()
        section = reader_section()
        heading, _, rest = section.partition("\n")
        first = rest.strip().split("\n\n", 1)[0]
        self.assertIn(f"《{names['title']}：{names['subtitle']}》", first, "title and subtitle")
        self.assertIn(names["author"], first, "author")
        for name in ("title", "note", "pack", "companion"):
            self.assertIn(f"“{names[name]}”", section, name)

    def test_the_repository_paths_it_links_to_are_tracked(self):
        paths = [
            posixpath.normpath(unquote(urlsplit(target).path))
            for target in link_targets()
            if not urlsplit(target).scheme and urlsplit(target).path
        ]
        self.assertIn("LICENSE", paths)
        for relative in paths:
            self.assertFalse(relative.startswith(("../", "/")) or relative == "..", relative)
            self.assertTrue(is_tracked(relative), relative)

    def test_every_link_is_inline(self):
        self.assertNotRegex(readme(), r"(?m)^ {0,3}\[[^\]]+\]:")


class CitationFile(unittest.TestCase):
    """CITATION.cff repeats the edition's declarations at its top and in its preferred citation."""

    WORK = ("", "preferred-citation.")

    def test_it_names_the_declared_book_and_author(self):
        names, values = identity(), citation()
        self.assertEqual(values.get("cff-version"), ["1.2.0"])
        self.assertTrue(values.get("message"), "message")
        self.assertEqual(values.get("preferred-citation.type"), ["book"])
        for prefix in self.WORK:
            self.assertEqual(
                values.get(prefix + "title"), [f"{names['title']}：{names['subtitle']}"], prefix
            )
            self.assertEqual(values.get(prefix + "authors.alias"), [names["author"]], prefix)

    def test_it_cites_the_version_in_version_with_its_changelog_date(self):
        version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
        home, values = "https://" + identity()["home"], citation()
        for prefix in self.WORK:
            self.assertEqual(values.get(prefix + "version"), [version], prefix)
            self.assertEqual(
                values.get(prefix + "date-released"), [changelog_date(version)], prefix
            )
        self.assertEqual(values.get("repository-code"), [home])
        self.assertEqual(values.get("preferred-citation.url"), [f"{home}/releases/tag/v{version}"])

    def test_its_licence_is_the_one_the_project_names(self):
        project = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))["project"]
        self.assertEqual(
            citation().get("license"), [project["license"].removeprefix("LicenseRef-")]
        )


if __name__ == "__main__":
    unittest.main()
