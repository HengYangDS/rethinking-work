"""The one build of the edition that the document checks read.

The PDF is compiled once and every document fact is read from one `typst eval`, beside it, per test
process; each view of the PDF is read once. Both test modules that read the document share it, so
the book is laid out once however the checks are grouped. See tests/README.md.
"""

import atexit
import contextlib
import functools
import json
import os
import resource
import subprocess
import tempfile
import time
import types
import unittest
import xml.etree.ElementTree as ET
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from publication.diagnostics import page_diagnostics
from publication.diagnostics.page_diagnostics import NS, PLACE, typst_dictionary

ROOT = Path(__file__).resolve().parents[1]

BACK_MATTER_SECTIONS = ("run-conditions", "premises")

# Every document fact the checks read, by name, the layout rules' own among them. One `typst eval`
# reads them all from one layout of the book, beside the one compile of the PDF, instead of laying
# out the book once per fact.
FACTS = {
    **page_diagnostics.FACTS,
    "identity": "query(<edition-identity>).first().value",
    **{f"count {kind}": f"query({kind}).len()" for kind in ("heading", "raw", "table", "figure")},
    "paragraphs": f"query(par).map(it => {PLACE})",
    "openings": f"query(heading.where(level: 1)).map(it => {PLACE})",
    # Each table's columns, its cells as text without the title row, and the horizontal alignment
    # given to each column.
    "tables": '{ import "/publication/layout/style.typ": plain-text;'
    " query(table).map(t => (columns: t.columns.len(),"
    " cells: t.children"
    ".map(c => if c.func() == table.header { c.children } else { (c,) }).flatten()"
    '.filter(c => c.at("colspan", default: 1) == 1)'
    ".map(c => plain-text(c.body).trim()),"
    " align: range(t.columns.len()).map(x => repr((t.align)(x, 1).x)))) }",
    # Each numbered table in reading order: the page it starts on and its title.
    "table titles": '{ import "/publication/layout/style.typ": plain-text;'
    " query(<table-start>).map(it => (page:it.location().page(), title:plain-text(it.value))) }",
    # The index: the page it opens on, the sort key of each entry, and each mark's entry, the entry
    # it stands under, and its printed page.
    "index": '{ import "/book/index.typ": index-keys;'
    " (page: query(<book-index>).first().location().page(), keys: index-keys,"
    " marks: query(<index-mark>).map(m => (entry: m.value.entry, sub: m.value.sub,"
    " page: counter(page).at(m.location()).first()))) }",
    # Each figure drawn from `diagrams/`: the diagram it names and its alternative text.
    "figures": "query(figure.where(kind: image)).map(it => (source:"
    ' str(it.label).trim("diagram-", at: start), alt: it.alt))',
    # Each figure's caption, in order, and the places of the headings nearest before and after
    # it: the heading of the section that calls it and the next one.
    "figure sections": '{ import "/publication/layout/style.typ": plain-text;'
    " let place(h) = (page:h.location().page(), y:h.location().position().y.pt());"
    " query(figure.where(kind: image)).map(it => (caption: plain-text(it.caption.body),"
    " heading: place(query(selector(heading).before(it.location())).last()),"
    " next: place(query(selector(heading).after(it.location())).first()))) }",
    "case records page": "query(<case-records>).first().location().page()",
    **{
        f"section {label}": f"query(<{label}>).map(it => (level:it.level,"
        " page:it.location().page()))"
        for label in BACK_MATTER_SECTIONS
    },
    "chapters": '{ import "/publication/layout/style.typ": chapter-label;'
    " query(<chapter-navigation>).map(chapter-label) }",
    "contents page": "query(<contents>).first().location().page()",
    "internal links": "query(link).filter(it => type(it.dest) == location)"
    ".map(it => (page:it.location().page(), target:it.dest.page()))",
    # Each chapter in reading order, with its page and height on it, its title, the name of the
    # part it is in and whether that part is numbered.
    "chapter marks": '{ import "/publication/layout/style.typ":'
    " book-part, chapter-label, plain-text;"
    " query(<chapter-navigation>).map(it => (chapter:chapter-label(it),"
    " page:it.location().page(), y:it.location().position().y.pt(),"
    " part:book-part.at(it.location()).name,"
    " numbered:book-part.at(it.location()).number != none,"
    " title:plain-text(query(heading.where(level: 1).before(it.location())).last().body))) }",
    # Each 做法清单 card in reading order: its name and the number the count gives it; and the name
    # of every card the book prints, numbered or not.
    "checklists": "query(<checklist>).map(it => (name: it.value.name,"
    ' number: counter("checklist").at(it.location()).first(), page: it.location().page()))',
    "card names": "query(<card-name>).map(it => it.value)",
    # Each practice plan as declared, with its place, and the place of every question.
    "practice plans": "query(<practice-plan>).map(it => (time: it.value.time,"
    f" done: it.value.done, place: {PLACE}))",
    "questions": f'query(metadata.where(value: "question")).map(it => {PLACE})',
    # Each part's title page: the number and name its head carries, and the page it opens on.
    "part openings": "query(<part-opening>).map(it => (number: it.value.number,"
    " name: it.value.name, page: it.location().page()))",
    "closing page": "query(<closing>).first().location().page()",
    "colophon page": "query(<colophon>).first().location().page()",
    "practice page": "query(<practice-thinking>).first().location().page()",
    "openers": "query(heading.where(level: 1, outlined: true)).map(it => it.location().page())",
    "contents returns": "query(link).filter(it => it.dest == <contents>)"
    ".map(it => it.location().page())",
}

# Every read of the built PDF the checks use, by name, with the PDF's place marked.
PDF_READS = {
    "metadata": ("pdfinfo", "-meta", "{pdf}"),
    "info": ("pdfinfo", "-isodates", "{pdf}"),
    "cover": ("pdftotext", "-f", "1", "-l", "1", "{pdf}", "-"),
    "layout": ("pdftotext", "-bbox-layout", "{pdf}", "-"),
    "text": ("pdftotext", "-layout", "{pdf}", "-"),
    "fonts": ("pdffonts", "{pdf}"),
}


# How every tool here runs: no input, its output kept as text, at most a minute.
QUIET = {"stdin": subprocess.DEVNULL, "capture_output": True, "text": True, "timeout": 60}

# What the layout (`publication/layout/style.typ`) declares for the checks, by name, lengths in
# pt and the justification's opening in em, the layout rules' own among them. A check reads a rule
# or a bound here and holds no copy of it.
DECLARED = {
    **page_diagnostics.DECLARED,
    "page ceiling": "page-ceiling",
    # The page's top margin: a running head stands above it.
    "top margin": "publisher-design.margin.y.pt()",
    # The index's columns, how many and the gap between two, and the text block they fill.
    "index columns": "index-columns",
    "index gutter": "index-gutter.pt()",
    "text width": "text-width.pt()",
    "declared faces": "declared-faces",
    "number pattern": "number-pattern",
    "language": "language.lang",
}


@functools.cache
def pdf_tools():
    """The declared Poppler executables, resolved once in the bundle's environment (`pdf-tool`)."""
    names = ("pdfinfo", "pdftotext", "pdffonts")
    # One name per call: POSIX defines `command -v` for one operand, and dash prints the first only.
    lookup = "for name in " + " ".join(names) + '; do command -v "$name" || exit 1; done'
    found = subprocess.run(
        ["just", "--justfile", "publication/justfile", "pdf-tool", "sh", "-c", lookup],
        cwd=ROOT,
        **QUIET,
        check=True,
    ).stdout.split()
    return dict(zip(names, found, strict=True))


@functools.cache
def tracked():
    """Every file Git tracks in the repository, by its exact name: what a clone and a build read.
    An ignored file, such as the bytecode Python writes beside a module the tests import, is not."""
    # Read as bytes: text mode would turn a carriage return in a file name into a newline.
    listed = subprocess.run(
        ["git", "ls-files", "-z"], cwd=ROOT, **{**QUIET, "text": False}, check=True
    ).stdout
    return {os.fsdecode(name) for name in listed.split(b"\0") if name}


def read_pdf(tool, *arguments):
    return subprocess.run([pdf_tools()[tool], *arguments], cwd=ROOT, **QUIET, check=True)


@functools.cache
def edition_inputs():
    """The edition's identity as every build passes it to Typst, from the justfile's one source."""
    command = ["just", "--justfile", "publication/justfile", "--evaluate", "edition_inputs"]
    return tuple(subprocess.run(command, cwd=ROOT, **QUIET, check=True).stdout.split())


def evaluate(expression, inputs=None, within="book/main.typ"):
    """Evaluate within the laid-out book, or, with `within=None`, alone, without a layout."""
    given = edition_inputs() if inputs is None else inputs
    place = ["--in", within] if within else []
    command = ["typst", "eval", "--root", str(ROOT), *given, *place, expression]
    result = subprocess.run(command, cwd=ROOT, **QUIET, check=False)
    if result.returncode:
        raise AssertionError(f"typst eval failed:\n{result.stderr}")
    return json.loads(result.stdout)


@functools.cache
def declared():
    """Every declaration of DECLARED, read in one evaluation of the layout that lays nothing out."""
    expression = '{ import "/publication/layout/style.typ": *; ' + typst_dictionary(DECLARED) + " }"
    return evaluate(expression, inputs=(), within=None)


@functools.cache
def package_folders():
    """The folders Typst reads packages from, as the compiler reports them and as a compile run from
    the root resolves them: its own package folder, which it reads first, and its package cache."""
    command = ["typst", "info", "--format", "json"]
    packages = json.loads(subprocess.run(command, cwd=ROOT, **QUIET, check=True).stdout)["packages"]
    if not packages.get("package-cache-path"):
        raise AssertionError(f"typst info reports no package cache: {packages}")
    folders = (packages.get(key) for key in ("package-path", "package-cache-path"))
    return tuple((ROOT / folder).resolve() for folder in folders if folder)


def cpu_seconds():
    """CPU time of this process and its finished children; it changes little with host load."""
    own = resource.getrusage(resource.RUSAGE_SELF)
    children = resource.getrusage(resource.RUSAGE_CHILDREN)
    return own.ru_utime + own.ru_stime + children.ru_utime + children.ru_stime


def memoized(function):
    """Call `function` once; a failure is kept too, so a second caller raises the same one."""
    done = []

    @functools.wraps(function)
    def call():
        if not done:
            try:
                done.append((function(), None))
            except BaseException as error:
                done.append((None, error))
        value, error = done[0]
        if error is not None:
            raise error
        return value

    return call


@memoized
def build():
    """Compile the PDF and evaluate every fact, once per process."""
    workspace = ROOT / "build/runtime/work"
    workspace.mkdir(parents=True, exist_ok=True)
    scratch = tempfile.TemporaryDirectory(prefix="publication-tests-", dir=workspace)
    atexit.register(scratch.cleanup)
    try:
        return _build(scratch)
    except BaseException:
        scratch.cleanup()
        raise


def _build(scratch):
    """The one compile and evaluation, in the scratch folder that `build` removes on failure."""
    pdf = Path(scratch.name) / "edition.pdf"
    deps = Path(scratch.name) / "inputs.json"
    # The compile and the evaluation are independent; they run side by side. A fact that fails to
    # evaluate fails every check, with Typst's message, which points at that fact. The compile also
    # lists every file it read.
    deadline = time.monotonic() + QUIET["timeout"]
    with subprocess.Popen(
        [
            "typst",
            "compile",
            "--root",
            str(ROOT),
            *edition_inputs(),
            "--deps",
            str(deps),
            "book/main.typ",
            str(pdf),
        ],
        cwd=ROOT,
        stdin=subprocess.DEVNULL,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.PIPE,
        text=True,
    ) as compiling:
        try:
            started = cpu_seconds()
            facts = evaluate(typst_dictionary(FACTS))
            # The CPU time of one layout of the book, which the compile running beside it does not
            # enter: it is reaped only below.
            layout = cpu_seconds() - started
        finally:
            try:
                # The compile shares the minute's limit, which the evaluation has spent part of.
                errors = compiling.communicate(timeout=max(0.0, deadline - time.monotonic()))[1]
            except subprocess.TimeoutExpired:
                compiling.kill()
                compiling.communicate()
                raise
    if compiling.returncode:
        raise AssertionError(f"typst compile failed:\n{errors}")
    # The PDF reads are independent of each other and run at once. A read that fails raises in the
    # checks that use it, not here. The tools are resolved first, since first calls that overlap
    # each miss the cache and resolve them; a failure is raised again by each read.
    with contextlib.suppress(Exception):
        pdf_tools()
    with ThreadPoolExecutor(max_workers=len(PDF_READS)) as reading:
        reads = {
            name: reading.submit(read_pdf, *(a.format(pdf=pdf) for a in arguments))
            for name, arguments in PDF_READS.items()
        }
    inputs = json.loads(deps.read_text())["inputs"]
    return types.SimpleNamespace(
        facts=facts, reads=reads, warnings=errors, layout=layout, inputs=inputs
    )


class Edition(unittest.TestCase):
    """A check of the built edition: it reads the one build and may not lay out the book again."""

    @classmethod
    def setUpClass(cls):
        cls.edition = build()
        # Read once here, outside each check's CPU budget.
        declared()

    def setUp(self):
        self.started = cpu_seconds()

    def tearDown(self):
        # A check that laid out the book again would spend nearly one layout's CPU time; the checks
        # themselves spend a small fraction of it. Half a layout separates the two on any host.
        spent = cpu_seconds() - self.started
        self.assertLess(
            spent,
            self.edition.layout / 2,
            f"spent {spent:.1f} s of CPU; one layout of the book spent {self.edition.layout:.1f} s",
        )

    def fact(self, name):
        return self.edition.facts[name]

    def read(self, name):
        return self.edition.reads[name].result().stdout

    def pages(self):
        """Every page of the built PDF as read by `pdftotext -bbox-layout`, parsed once."""
        pages = getattr(self.edition, "parsed_pages", None)
        if pages is None:
            pages = ET.fromstring(self.read("layout")).findall(".//pdf:page", NS)
            self.edition.parsed_pages = pages
        return pages

    def layout_lines(self):
        """Every line of the built PDF as (page, text, left, top), and the left edge of the body."""
        paragraphs = self.fact("paragraphs")
        return page_diagnostics.page_lines(self.pages()), Counter(
            round(item["x"], 2) for item in paragraphs
        ).most_common(1)[0][0]
