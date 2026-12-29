"""The one build of the edition that the document checks read.

The PDF is compiled once and every document fact is read from one `typst eval`, beside it, per test
process; each view of the PDF is read once. The test modules that read the document share it, so
the book is laid out once however the checks are grouped. `conftest.py` starts the two when a run
needs them, and the first check collects them. See tests/README.md.
"""

import atexit
import contextlib
import functools
import json
import os
import resource
import signal
import subprocess
import tempfile
import threading
import types
import unittest
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from publication.diagnostics import layout_rules, page_reports
from publication.diagnostics.page_reports import NS, PLACE, typst_dictionary

ROOT = Path(__file__).resolve().parents[1]

BACK_MATTER_SECTIONS = ("run-conditions", "premises")

# Every document fact the checks read, by name, the layout rules' own among them. One `typst eval`
# reads them all from one layout of the book, beside the one compile of the PDF, instead of laying
# out the book once per fact.
FACTS = {
    **page_reports.FACTS,
    "identity": "query(<edition-identity>).first().value",
    **{f"count {kind}": f"query({kind}).len()" for kind in ("heading", "raw", "table", "figure")},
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
    "case records page": "query(<case-records>).first().location().page()",
    **{
        f"section {label}": f"query(<{label}>).map(it => (level:it.level,"
        " page:it.location().page()))"
        for label in BACK_MATTER_SECTIONS
    },
    "chapters": '{ import "/publication/layout/style.typ": chapter-label;'
    " query(<chapter-navigation>).map(chapter-label) }",
    "contents page": "query(<contents>).first().location().page()",
    # Each row of the contents that heads a group: its title, in reading order.
    "contents groups": "query(<contents-group>).map(it => it.value)",
    "internal links": "query(link).filter(it => type(it.dest) == location)"
    ".map(it => (page:it.location().page(), target:it.dest.page()))",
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
    "colophon page": "query(<colophon>).first().location().page()",
    "openers": "query(heading.where(level: 1, outlined: true)).map(it => it.location().page())",
    # Each section heading: its page and its text, as the running head prints the section name.
    "sections": '{ import "/publication/layout/style.typ": plain-text;'
    " query(heading.where(level: 2)).map(it => (page: it.location().page(),"
    " text: plain-text(it.body))) }",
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
    **page_reports.DECLARED,
    "page ceiling": "page-ceiling",
    # The page's top margin: a running head stands above it.
    "top margin": "publisher-design.margin.y.pt()",
    # The index's columns, how many and the gap between two, and the text block they fill.
    "index columns": "index-columns",
    "index gutter": "index-gutter.pt()",
    # The contents' columns, how many and the gap between two; the sizes of its entries; its steps
    # and the gap before its page numbers, its number column and its indent.
    "contents columns": "contents-columns",
    "contents gutter": "contents-gutter.pt()",
    "contents size": "type-size.contents.pt()",
    "contents section size": "type-size.contents-section.pt()",
    "contents step section": "contents-step.section.pt()",
    "contents step chapter above": "contents-step.chapter-above.pt()",
    "contents step chapter below": "contents-step.chapter-below.pt()",
    "contents step group above": "contents-step.group-above.pt()",
    "contents step group below": "contents-step.group-below.pt()",
    "contents gap": "contents-gap.pt()",
    "contents number width": "contents-number-width.pt()",
    "contents indent": "contents-indent.pt()",
    "text width": "text-width.pt()",
    "declared faces": "declared-faces",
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


def evaluation(expression, inputs=None, within: str | None = "book/main.typ"):
    """The command that evaluates within the laid-out book, or, with `within=None`, alone."""
    given = edition_inputs() if inputs is None else inputs
    place = ["--in", within] if within else []
    return ["typst", "eval", "--root", str(ROOT), *given, *place, expression]


def evaluate(expression, inputs=None, within: str | None = "book/main.typ"):
    """Evaluate within the laid-out book, or, with `within=None`, alone, without a layout."""
    command = evaluation(expression, inputs, within)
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
def layout():
    """The rules' package: every fact, the declarations, and the PDF's pages and text, read once."""
    built = build()
    pages = ET.fromstring(built.reads["layout"].result().stdout).findall(".//pdf:page", NS)
    text = built.reads["text"].result().stdout.split("\f")
    return layout_rules.Layout.of(built.facts, declared(), pages, text)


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
def start():
    """Start the one compile and the one evaluation, side by side, and wait for neither."""
    workspace = ROOT / "build/runtime/work"
    workspace.mkdir(parents=True, exist_ok=True)
    scratch = tempfile.TemporaryDirectory(prefix="publication-tests-", dir=workspace)
    atexit.register(scratch.cleanup)
    folder = Path(scratch.name)
    pdf, deps = folder / "edition.pdf", folder / "inputs.json"
    # The compile also lists every file it read.
    listing = ["--deps", str(deps)]
    compile_ = ["typst", "compile", "--root", str(ROOT), *edition_inputs(), *listing]
    commands = {
        "compile": [*compile_, "book/main.typ", str(pdf)],
        "facts": evaluation(typst_dictionary(FACTS)),
    }
    begun = launch(commands, folder, QUIET["timeout"])
    begun.pdf, begun.deps = pdf, deps
    return begun


def launch(commands, folder, limit):
    """Start named commands side by side and wait for none; each may run `limit` seconds."""
    begun = types.SimpleNamespace(folder=folder, limit=limit, running={}, timers={})
    # A run that ends before a check collects them leaves no process behind.
    atexit.register(stop, begun)
    try:
        for name, command in commands.items():
            # Each writes to files, not pipes: no one reads them while other tests run, and a full
            # pipe would block the writer.
            out, err = folder / f"{name}.out", folder / f"{name}.err"
            with out.open("wb") as printed, err.open("wb") as said:
                begun.running[name] = subprocess.Popen(
                    command, cwd=ROOT, stdin=subprocess.DEVNULL, stdout=printed, stderr=said
                )
            timer = threading.Timer(limit, expire, [begun.running[name]])
            timer.daemon = True
            timer.start()
            begun.timers[name] = timer
    except BaseException:
        stop(begun)
        raise
    return begun


def expire(process):
    """End a process at its limit, whether or not a check waits for it. Its number is still its own:
    `collect` and `stop` retire the timer before they reap. `Popen.kill` would reap one that has
    ended, and its CPU time would then count before `_build` reads it."""
    os.kill(process.pid, signal.SIGKILL)


def retire(timer):
    """Take a process's limit away; the timer has not fired and will not, or has finished."""
    timer.cancel()
    timer.join()


def stop(begun):
    """End every process still running."""
    for timer in begun.timers.values():
        retire(timer)
    for process in begun.running.values():
        process.kill()
        process.wait()


def collect(begun, name):
    """Wait for one command's end: its exit status and messages."""
    process = begun.running[name]
    os.waitid(os.P_PID, process.pid, os.WEXITED | os.WNOWAIT)
    retire(begun.timers[name])
    status = process.wait()
    if status == -signal.SIGKILL:
        raise AssertionError(f"the {name} was killed; its limit is {begun.limit} s")
    return status, (begun.folder / f"{name}.err").read_text(encoding="utf-8")


@memoized
def build():
    """The compiled PDF's reads and every fact, once per process."""
    begun = start()
    try:
        return _build(begun)
    except BaseException:
        stop(begun)
        raise


def _build(begun):
    """Collect the evaluation, then the compile. A fact that fails to evaluate fails every check,
    with Typst's message, which points at that fact."""
    started = cpu_seconds()
    status, messages = collect(begun, "facts")
    # The CPU time of one layout of the book: a child's time counts from the moment it is waited
    # for, and the compile is waited for only below.
    layout = cpu_seconds() - started
    if status:
        raise AssertionError(f"typst eval failed:\n{messages}")
    facts = json.loads((begun.folder / "facts.out").read_text(encoding="utf-8"))
    status, errors = collect(begun, "compile")
    pdf, deps = begun.pdf, begun.deps
    if status:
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
