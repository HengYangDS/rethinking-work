"""Read and write the review record in publication/acceptance/reviews.toml.

    record.py [--root ROOT] [--check COMMAND] [--json] review FIELDS
        append the [[commands]] and [[reading]] tables that FIELDS holds, as written
    record.py [--root ROOT] [--check COMMAND] [--json] release FIELDS
        put the one [[release]] table that FIELDS holds in place of the record's, and remove
        every review read before the earliest review of the head's book/ tree

This module owns the record: the fields and shapes of each entry, what covers a head and the
release's PDF digest. tests/test_acceptance.py holds the committed record to the same schema,
and the justfile's record-review and record-release pass that test as --check, so the writer
keeps a written record only when the test passes and writes the record back as it was when the
check or any other step fails (docs/publication-acceptance.md). The writer refuses what it can
see: a fields file with a comment, which TOML readers drop; a fields file or a record with a
table that does not start on a `[[` line; a fields file that holds another kind of table; an
entry that is not its kind's fields and shapes, a reading time without its UTC offset, or a
verdict that disagrees with its settled and declined counts; a release that is not one table of
the version in VERSION; a release of a head whose book/ tree has no review in the record, since
that review bounds what the release keeps; and a record whose review carries no time of reading
with its UTC offset, which that bound is computed from. Every review that covers the release's
trees carries its book/ tree, so the earliest review of that tree is the bound; an earlier-read
commands review of the same book/ tree with other exercises is kept with it. A refusal writes
nothing and exits 2; a failed check restores the record and exits 1.

The result is rendered through publication/presentation.py: a human frame, or the JSON document
with --json.
"""

import argparse
import json
import re
import shlex
import subprocess
import sys
import tomllib
from datetime import datetime
from pathlib import Path
from typing import Any, NoReturn

# The module runs under `python -I`, which leaves the repository root off `sys.path`; the root is
# added so the presentation module imports by the package path the tests use.
if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from publication import presentation

ROOT = Path(__file__).resolve().parents[2]
RECORD = Path("publication/acceptance/reviews.toml")
RECORD_FIX = "pass a --root whose publication/acceptance/reviews.toml is readable UTF-8"
REVIEWS = {"commands", "reading"}
ENTRY = re.compile(r"(?m)^[ \t]*(?=\[\[)")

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


def refuse(
    title: str,
    evidence: str,
    fix: str,
    *,
    impact: str = "nothing was written",
    status: int = 2,
) -> NoReturn:
    """Stop the command with one problem; main renders it as a refused result."""
    raise presentation.Refused(presentation.Problem(title, evidence, impact, fix), status=status)


def loaded(text: str, what: str) -> dict[str, Any]:
    """TOML read from text; a document that does not parse is refused, not a traceback."""
    try:
        return tomllib.loads(text)
    except tomllib.TOMLDecodeError as bad:
        refuse(
            "a TOML document does not parse",
            f"{what} is not valid TOML: {bad}",
            "correct the TOML syntax and run the command again",
        )


def text_of(path, what, fix):
    """A UTF-8 file read as text; an unreadable or non-UTF-8 file is refused by name."""
    try:
        return path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as failed:
        refuse(f"{what} cannot be read", f"{path}: {failed}", fix)


def read(root=ROOT) -> dict[str, Any]:
    """The record's tables, read with the reader the writer and the acceptance test share."""
    return loaded(text_of(root / RECORD, "the record", RECORD_FIX), "the record")


def tables(text, kinds):
    """The tables a fields file holds, refused unless each is a `[[kind]]` table of the given
    kinds."""
    if "#" in text:
        refuse(
            "the fields file holds a comment",
            "the fields file holds a comment; the record keeps fields only",
            "remove the comment lines from the fields file and run the command again",
        )
    _, found = entries(text, "the fields file")
    if not found or not {kind for _, kind, _ in found} <= kinds:
        refuse(
            "the fields file holds another kind of table",
            f"the fields file must hold only [[{']] or [['.join(sorted(kinds))}]] tables",
            "give the entry tables of the kind this command records",
        )
    data: dict[str, list[dict[str, Any]]] = {}
    for _, kind, row in found:
        data.setdefault(kind, []).append(row)
    return data


def entries(text, what="the record"):
    """The record's header and its entries, each as its text from its `[[` line to the next."""
    header, *blocks = ENTRY.split(text)
    if loaded(header, what) if header.strip() else {}:
        refuse(
            "a table does not start on a [[ line",
            f"{what} holds a table that does not start on a [[ line",
            "write each entry from its [[kind]] line",
        )
    found = []
    for block in blocks:
        data = loaded(block, what)
        if len(data) != 1:
            refuse(
                "a record entry must hold one table",
                f"{what} has an entry that holds {len(data)} tables",
                "write each entry as one [[kind]] table",
            )
        ((kind, rows),) = data.items()
        if not (isinstance(rows, list) and len(rows) == 1 and isinstance(rows[0], dict)):
            refuse(
                "a record entry must hold one [[table]]",
                f"{what} has a {kind} entry that is not one [[table]]",
                "write each entry as one [[kind]] table",
            )
        found.append((block.strip("\n"), kind, rows[0]))
    return header, found


def format_entry(kind, **fields):
    """One entry as the record holds it: its `[[kind]]` line, then one `name = value` line per
    field, in the order given."""
    lines = [f"[[{kind}]]"]
    for name, value in fields.items():
        if isinstance(value, datetime):
            lines.append(f"{name} = {value.isoformat()}")
        elif isinstance(value, str):
            lines.append(f"{name} = {json.dumps(value)}")
        else:
            lines.append(f"{name} = {value}")
    return "\n".join(lines)


def shape_problems(kind, entry):
    """The string fields of an entry that hold a value outside the shape its kind declares."""
    return [
        field
        for field, shape in SHAPES[kind].items()
        if field in entry
        and not (isinstance(entry[field], str) and re.fullmatch(shape, entry[field]))
    ]


def entry_problems(kind, entry):
    """Why an entry is not its kind's: its fields, string shapes, reading time and verdict."""
    problems = []
    if set(entry) != FIELDS[kind]:
        problems.append(
            f"fields are {', '.join(sorted(entry))}, not {', '.join(sorted(FIELDS[kind]))}"
        )
    if bad := shape_problems(kind, entry):
        problems.append(f"{', '.join(bad)} outside the shape of a [[{kind}]] entry")
    read_time = entry.get("read")
    if not isinstance(read_time, datetime) or read_time.utcoffset() is None:
        problems.append("read is not a time with its UTC offset")
    counts = (entry.get("settled"), entry.get("declined"))
    if not all(type(count) is int and count >= 0 for count in counts) or (
        entry.get("verdict") == "settled"
    ) != (sum(counts) > 0):
        problems.append("verdict does not agree with settled and declined")
    return problems


def comments_in_entries(text):
    """The line numbers of `#` inside the record's entries; the header above the first entry may
    hold comments."""
    lines = text.splitlines()
    first = next(
        (index for index, line in enumerate(lines) if line.lstrip().startswith("[[")), len(lines)
    )
    return [number for number, line in enumerate(lines[first:], first + 1) if "#" in line]


def atomic_write(path, text):
    """Write a file by a temporary beside it renamed over it: a failed write leaves the old file
    and no temporary."""
    temporary = path.with_name(path.name + ".tmp")
    try:
        temporary.write_text(text, encoding="utf-8")
        temporary.replace(path)
    except BaseException:
        temporary.unlink(missing_ok=True)
        raise


def write(record, header, blocks):
    """Write the record with its header and entries."""
    head = header.rstrip("\n") + "\n\n" if header.strip() else ""
    atomic_write(record, head + "\n\n".join(blocks) + "\n")


def release_pdf(root=ROOT):
    """The PDF SHA-256 the record's one release reading names."""
    try:
        rows = read(root).get("release", [])
        if not (
            isinstance(rows, list)
            and len(rows) == 1
            and isinstance(rows[0], dict)
            and set(rows[0]) == FIELDS["release"]
            and not shape_problems("release", rows[0])
        ):
            refuse(
                "the record holds no release reading with a pdf digest",
                "the record must hold one release reading with a pdf digest",
                "record the release reading with the record-release task first",
                impact="the release PDF cannot be checked against the record",
            )
    except presentation.Refused as refused:
        # This function is called in process by the justfile's _read-pdf step: it renders the
        # refusal itself and exits with its status, as it did before the presentation module.
        sys.exit(presentation.emit(refused.result("record.py"), json_output=False))
    return rows[0]["pdf"]


def git(root, *args, check=True):
    """A git command run at a repository root."""
    return subprocess.run(
        ["git", "-C", str(root), *args], check=check, capture_output=True, text=True
    )


def blob_at(root, commit, path):
    """The blob of one tracked path at a commit, or None when the commit is not in this clone."""
    found = git(root, "rev-parse", f"{commit}:{path}", check=False)
    return found.stdout.strip() or None


def head_tree(root, directory):
    """The git tree of a directory at the checked-out head."""
    return git(root, "rev-parse", f"HEAD:{directory}").stdout.strip()


def check_file(root):
    """The exercise check file the reader note counts its tests from, as book/metadata.typ
    declares it."""
    declared = git(root, "show", "HEAD:book/metadata.typ").stdout
    match = re.search(r'(?m)^#let book-checks = "([^"]+)"', declared)
    if match is None:
        raise AssertionError("book/metadata.typ declares no book-checks file")
    return match.group(1)


def head_python_line(root):
    """The Python line the toolchain declares at the checked-out head. The book and the reader
    note print the exercise command on it (`book-check` in book/metadata.typ), so it belongs to
    what a commands review reads, beside the trees."""
    declared = git(root, "show", "HEAD:.config/mise/config.toml").stdout
    return tomllib.loads(declared)["tools"]["python"]


def head_read(root):
    """What a commands review records to cover the checked-out head: its trees, the reader notes
    and the Python line its commands name."""
    return {
        "book": head_tree(root, "book"),
        "exercises": head_tree(root, "exercises"),
        "notes": head_tree(root, "publication/notes"),
        "python": head_python_line(root),
    }


def covers(review, read, checks, root=ROOT):
    """Whether a commands review covers the head: its recorded trees, notes and Python line are
    the head's, and the declared exercise check file, whose test count the reader note prints, is
    the same at the reviewed commit as at the head."""
    return all(review.get(name) == value for name, value in read.items()) and (
        blob_at(root, review["subject"], check_file(root)) == checks
    )


def review(root, fields):
    rows = tables(fields, REVIEWS)
    for kind, entries_of_kind in rows.items():
        for entry in entries_of_kind:
            if problems := entry_problems(kind, entry):
                refuse(
                    f"the [[{kind}]] entry is refused",
                    "; ".join(problems),
                    "give the entry the fields and shapes its kind declares",
                )
    record = root / RECORD
    header, found = entries(text_of(record, "the record", RECORD_FIX))
    write(record, header, [block for block, _, _ in found] + [fields.strip("\n")])
    return presentation.Result(
        command="record.py review",
        ok=True,
        fields=(
            ("record", str(RECORD)),
            ("appended", sum(len(entries_of_kind) for entries_of_kind in rows.values())),
        ),
    )


def release(root, fields):
    rows = tables(fields, {"release"})["release"]
    version = (root / "VERSION").read_text(encoding="utf-8").strip()
    if len(rows) != 1 or rows[0].get("version") != version:
        refuse(
            "the fields do not hold one release table of this version",
            f"the fields must hold one [[release]] table of version {version}, as VERSION says",
            "record the reading of the version in VERSION",
        )
    if problems := entry_problems("release", rows[0]):
        refuse(
            "the [[release]] entry is refused",
            "; ".join(problems),
            "give the entry the fields and shapes its kind declares",
        )
    run = subprocess.run(
        ["git", "-C", str(root), "rev-parse", "HEAD:book"],
        capture_output=True,
        text=True,
        check=False,
    )
    book = run.stdout.strip()
    record = root / RECORD
    header, found = entries(text_of(record, "the record", RECORD_FIX))
    reviews = [(block, entry) for block, kind, entry in found if kind in REVIEWS]
    if any(
        not isinstance(entry.get("read"), datetime) or entry["read"].utcoffset() is None
        for _, entry in reviews
    ):
        refuse(
            "a review in the record has no read time with a UTC offset",
            "a review in the record has no read with a UTC offset, and a release keeps reviews "
            "by when they were read",
            "record the review's read time with its UTC offset",
        )
    first = min((entry["read"] for _, entry in reviews if entry.get("book") == book), default=None)
    if run.returncode or first is None:
        refuse(
            "no review in the record reads the head's book/ tree",
            f"no review in the record reads the head's book/ tree {book}",
            "record a review of this head's book/ tree before recording the release",
        )
    kept = [block for block, entry in reviews if entry["read"] >= first]
    write(record, header, [fields.strip("\n"), *kept])
    removed = len(reviews) - len(kept)
    return presentation.Result(
        command="record.py release",
        ok=True,
        fields=(
            ("record", str(RECORD)),
            ("version", version),
            ("before", first.isoformat()),
            ("removed", removed),
        ),
    )


def _printed(run) -> str:
    """A child's two streams as one text, each nonempty stream on its own line: joining them
    without a line boundary would run the end of one message into the start of the next."""
    return "\n".join(part.strip() for part in (run.stdout, run.stderr) if part.strip())


def checked(options, record_file, original, result, command):
    """Run the --check command over the written record; a failing check restores it. The check's
    own output stays off standard output: it goes to the logger, or into the problem."""
    try:
        line = shlex.split(options.check)
        if not line:
            raise ValueError("the check command is empty")
        run = subprocess.run(
            line, cwd=options.root, check=False, capture_output=True, text=True, errors="replace"
        )
        status, printed = run.returncode, _printed(run)
        failure = ""
    except (ValueError, OSError) as problem:
        status, failure, printed = 1, str(problem), ""
    if status == 0:
        if printed:
            presentation.configure("record.py").info("the check printed", extra={"output": printed})
        return result
    # The check failed after the write: put the record back as it was, through the same atomic
    # write, so a failed restore leaves the written record rather than a partial one.
    atomic_write(record_file, original)
    return presentation.Result(
        command=command,
        ok=False,
        status=1,
        problem=presentation.Problem(
            title="the check cannot start" if failure else "the check failed",
            evidence=failure or f"the check exited {status}" + (f":\n{printed}" if printed else ""),
            impact="the record is restored as it was",
            fix="fix what the check reports, then run the command again",
        ),
    )


def parse(arguments):
    parser = presentation.Parser(
        prog="record.py",
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument(
        "--check",
        metavar="COMMAND",
        help="a command run after the write; on failure the record is written back as it was",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="print the JSON document on standard output, and nothing else",
    )
    parser.add_argument("kind", choices=("review", "release"))
    parser.add_argument("fields", type=Path)
    return parser.parse_args(arguments)


def main(argv=None):
    arguments = sys.argv[1:] if argv is None else argv
    command = "record.py"
    try:
        presentation.refuse_help(arguments)
        options = parse(arguments)
        command = f"record.py {options.kind}"
        fields = text_of(options.fields, "the fields file", "pass a readable fields file in UTF-8")
        record_file = options.root / RECORD
        original = text_of(record_file, "the record", RECORD_FIX)
        result = (review if options.kind == "review" else release)(options.root, fields)
        if options.check is not None:
            result = checked(options, record_file, original, result, command)
        return presentation.emit(result, json_output=options.json)
    except presentation.Refused as refused:
        return presentation.emit(
            refused.result(command), json_output=presentation.wants_json(arguments)
        )


if __name__ == "__main__":
    sys.exit(main())
