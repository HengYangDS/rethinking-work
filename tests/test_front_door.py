"""Hold README.md's reader section and CITATION.cff to the declarations they repeat, and
CHANGELOG.md's citations to what a clone holds.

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

The errata form the section's route names is held to the four fields its requirement pins, each
required: the edition's version, the page, the text as printed and the correction. The
issue-template configuration is held to disabling blank issues and the template folder to holding no
template beside the form, so the form is the issue page's only route.

CITATION.cff is the citation GitHub offers beside the front page. The `citation` task of
`publication/justfile` writes it from publication/citation.cff and the declarations that file
names; this test holds the committed file to what the task writes now, so a release or a changed
declaration that leaves it behind fails here.

A citation in CHANGELOG.md is a path under `openspec/changes/` or `build/evidence/` anywhere inside
an inline code span, an inline link target or a reference definition's target, with or without a
leading `./`; a link target may
carry a forge address, read from its `/blob/<ref>/` or `/tree/<ref>/` onward. Each cited Change is
at its archive folder: a tracked one, or the one a Change this tree still holds active will take.
A Change's current path is refused, since it moves at the archive, and so is any citation under
`build/evidence/`, which a clone does not hold. A path check cannot tell two archives of one name
apart, so a citation of the wrong date passes. A file outside `openspec/changes/` that an older
entry names and a later change removed is history, not checked.
"""

import functools
import posixpath
import re
import subprocess
import tempfile
import unittest
from pathlib import Path, PurePosixPath
from unittest import mock
from urllib.parse import unquote, urlsplit

from edition import QUIET, ROOT, evaluate, tracked

FORGE_PAGES = ("releases", "issues")
# Characters an address may hold (RFC 3986), and the punctuation that ends a sentence after one.
ADDRESS = r"https?://[A-Za-z0-9._~:/?#@!$&'*+,;=%-]+"
# A printed address may omit the scheme; the part before the first slash is a dotted host.
BARE_ADDRESS = (
    r"(?<![A-Za-z0-9_/@.:-])[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+(?:/[A-Za-z0-9._~:/?#@!$&'*+,;=%-]*)?"
)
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


def printed_addresses(text):
    """Every address printed in text, with or without a scheme, the scheme added."""
    with_scheme = [address.rstrip(TRAILING) for address in re.findall(ADDRESS, text)]
    without = ["https://" + address.rstrip(TRAILING) for address in re.findall(BARE_ADDRESS, text)]
    return with_scheme + without


def forge_addresses():
    """Every address of a release or issue page in the reader section, linked or printed."""
    return [
        address.rstrip("/")
        for address in link_targets() + printed_addresses(reader_section())
        if urlsplit(address).netloc
        and set(FORGE_PAGES) & set(PurePosixPath(urlsplit(address).path).parts)
    ]


def archive_name():
    """The archive's file name as publication/justfile builds it."""
    path = subprocess.run(
        ["just", "--justfile", "publication/justfile", "--evaluate", "archive"],
        cwd=ROOT,
        **QUIET,
        check=True,
    ).stdout.strip()
    version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
    name = PurePosixPath(path).name
    assert name.count(version) == 1, name
    return name


def names_archive(span):
    """Whether one code span names the archive the justfile builds: the built name, or the
    placeholder the reader page prints in its place."""
    name = archive_name()
    version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
    prefix, _, suffix = name.partition(version)
    return span in {name, f"{prefix}<版本号>{suffix}"}


def errata_fields():
    """The errata issue form's fields by their id, each with whether it is required."""
    text = (ROOT / ".github/ISSUE_TEMPLATE/errata.yml").read_text(encoding="utf-8")
    fields = {}
    for block in re.split(r"(?m)^(?=\s*- type: )", text):
        identifier = re.search(r"(?m)^\s+id: (\S+)\s*$", block)
        if identifier:
            fields[identifier.group(1)] = (
                re.search(r"(?m)^\s+required: true\s*$", block) is not None
            )
    return fields


def is_tracked(relative):
    """A tracked file, or a folder that holds one, named with its exact case."""
    folder = relative.rstrip("/") + "/"
    return relative in tracked() or any(name.startswith(folder) for name in tracked())


class ReaderSection(unittest.TestCase):
    def test_the_release_and_issue_pages_are_those_of_the_declared_home(self):
        home = "https://" + identity()["home"]
        for page in FORGE_PAGES:
            self.assertIn(f"{home}/{page}", [target.rstrip("/") for target in link_targets()])
        for address in forge_addresses():
            self.assertTrue(address.startswith(home + "/"), address)

    def test_the_archive_it_names_is_the_one_the_justfile_builds(self):
        spans = re.findall(r"`([^`]+)`", reader_section())
        self.assertTrue(any(names_archive(span) for span in spans), archive_name())

    def test_a_printed_forge_address_without_a_scheme_is_held_like_a_link(self):
        other = "github.com/other/repo/releases"
        self.assertEqual(printed_addresses(f"见 {other}。"), ["https://" + other])
        self.assertEqual(printed_addresses(f"在发布页{other}下载"), ["https://" + other])

    def test_another_name_is_not_the_archive_the_justfile_builds(self):
        version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
        self.assertFalse(names_archive(archive_name().replace(version, "obsolete")))

    def test_the_names_are_the_declared_ones(self):
        names = identity()
        section = reader_section()
        _, _, rest = section.partition("\n")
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

    def test_the_errata_form_requires_the_edition_version_page_text_and_correction(self):
        form = ROOT / ".github/ISSUE_TEMPLATE/errata.yml"
        self.assertTrue(
            form.is_file(),
            f"the errata form the front page's errata route names is missing: {form}",
        )
        fields = errata_fields()
        for name in ("version", "page", "printed", "correction"):
            self.assertTrue(fields.get(name), f"the errata form's {name} field is not required")

    def test_the_issue_page_opens_no_issue_without_the_form(self):
        config = ROOT / ".github/ISSUE_TEMPLATE/config.yml"
        self.assertTrue(
            config.is_file(),
            f"the issue-template configuration is missing: {config}",
        )
        self.assertRegex(
            config.read_text(encoding="utf-8"),
            r"(?m)^blank_issues_enabled:\s*['\"]?(?i:false)['\"]?\s*(?:#.*)?$",
            f"the issue-template configuration allows a blank issue: {config}",
        )
        templates = sorted(path.name for path in config.parent.iterdir())
        self.assertEqual(
            templates,
            ["config.yml", "errata.yml"],
            f"the issue page offers a route besides the errata form: {config.parent}",
        )


class CitationFile(unittest.TestCase):
    maxDiff = None

    def test_it_is_what_the_citation_task_writes(self):
        with tempfile.TemporaryDirectory() as folder:
            written = Path(folder) / "CITATION.cff"
            task = subprocess.run(
                ["just", "--justfile", "publication/justfile", "citation", str(written)],
                cwd=ROOT,
                **QUIET,
            )
            self.assertEqual(task.returncode, 0, task.stderr)
            self.assertEqual(
                (ROOT / "CITATION.cff").read_text(encoding="utf-8"),
                written.read_text(encoding="utf-8"),
                "run `just --justfile publication/justfile citation`",
            )


def citation_scopes(text):
    """Each inline code span, inline link target and reference definition's target in a text."""
    inline = r"`([^`]+)`|\]\(\s*(?:<([^>]*)>|([^)\s]+))"
    for span, bracketed, bare in re.findall(inline, text):
        yield span or bracketed or bare
    yield from re.findall(r"(?m)^ {0,3}\[[^\]]+\]:\s*<?([^>\s]+)", text)


def unresolved_citations(text):
    """Citations of a Change or local evidence that a clone does not hold."""
    unresolved = []
    cited_paths = r"(?:\./)?((?:openspec/changes/|build/evidence/)[^\s`)\]]+)"
    for scope in citation_scopes(text):
        for cited in re.findall(cited_paths, scope):
            cited = re.split(r"[?#]", cited, maxsplit=1)[0].rstrip(".,;:。，；：、")
            archived = re.match(
                r"openspec/changes/archive/\d{4}-\d{2}-\d{2}-([^/]+)(?:/(.*))?$", cited
            )
            # An entry may name the archive path a Change still active in this tree will take,
            # the folder or the same file within it, which that Change must already hold.
            active = False
            if archived and not is_tracked(cited):
                name, rest = archived.group(1), (archived.group(2) or "").strip("/")
                same = (
                    f"openspec/changes/{name}/{rest}"
                    if rest
                    else f"openspec/changes/{name}/proposal.md"
                )
                active = is_tracked(same)
            if not (archived and (is_tracked(cited) or active)):
                unresolved.append(cited)
    return unresolved


class Changelog(unittest.TestCase):
    def test_it_cites_only_records_a_clone_holds(self):
        text = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
        self.assertEqual(
            unresolved_citations(text),
            [],
            "cite archived Changes at their archive path, and no local evidence",
        )

    def test_a_code_span_citing_local_evidence_is_refused(self):
        self.assertEqual(
            unresolved_citations(
                "see `./build/evidence/run.json` and [a record](./build/evidence/run.json)"
            ),
            ["build/evidence/run.json", "build/evidence/run.json"],
        )

    def test_a_reference_definition_citing_local_evidence_is_refused(self):
        self.assertEqual(
            unresolved_citations("see [the run][1].\n\n[1]: build/evidence/run.json\n"),
            ["build/evidence/run.json"],
        )

    def test_a_path_after_text_in_a_code_span_is_read(self):
        self.assertEqual(
            unresolved_citations("run `cat build/evidence/ci/verification.json` to see it"),
            ["build/evidence/ci/verification.json"],
        )

    def test_an_angle_bracketed_link_target_is_read(self):
        self.assertEqual(
            unresolved_citations("[a record](<build/evidence/ci/verification.json>)"),
            ["build/evidence/ci/verification.json"],
        )

    def test_a_forge_address_is_read_from_its_blob_or_tree_segment(self):
        archived = next(
            path
            for path in sorted(tracked())
            if path.startswith("openspec/changes/archive/") and path.endswith("/proposal.md")
        )
        self.assertEqual(
            unresolved_citations(f"[a Change](https://github.com/o/r/blob/main/{archived})"), []
        )
        self.assertEqual(
            unresolved_citations(f"[a Change](https://github.com/o/r/tree/main/{archived}.)"), []
        )
        self.assertEqual(
            unresolved_citations(f"[a Change](https://github.com/o/r/blob/main/{archived}#L1)"), []
        )
        self.assertEqual(
            unresolved_citations(
                "[a record](https://github.com/o/r/blob/main/build/evidence/run.json)"
            ),
            ["build/evidence/run.json"],
        )

    def test_an_active_change_holds_only_the_files_it_has(self):
        # A tree that holds one active Change, `example`, with its proposal and design.
        held = {"openspec/changes/example/proposal.md", "openspec/changes/example/design.md"}
        archive = "openspec/changes/archive/2026-12-17-example"
        with mock.patch(f"{__name__}.tracked", return_value=held):
            self.assertEqual(
                unresolved_citations(
                    f"[a]({archive}/) [b]({archive}/design.md) `{archive}/missing.md`"
                ),
                [f"{archive}/missing.md"],
            )

    def test_sentence_punctuation_after_a_citation_is_left_out(self):
        self.assertEqual(
            unresolved_citations("see `build/evidence/run.json.`"), ["build/evidence/run.json"]
        )
        self.assertEqual(
            unresolved_citations("见 `build/evidence/run.json。`"), ["build/evidence/run.json"]
        )


if __name__ == "__main__":
    unittest.main()
