"""Write a review or a release reading into publication/acceptance/reviews.toml.

    record.py review FIELDS
        append the [[commands]] and [[reading]] tables that FIELDS holds, as written
    record.py release FIELDS
        put the one [[release]] table that FIELDS holds in place of the record's, and remove
        every review read before the earliest review of the head's book/ tree

What an entry holds and what covers a head are tests/test_acceptance.py's to say: the
justfile's record-review and record-release run that test after this writer and restore the
record when it fails (docs/publication-acceptance.md). The writer refuses what the test cannot
see: a fields file with a comment, which TOML readers drop; a fields file that holds another
kind of table; a release that is not one table of the version in VERSION; a release of a
head whose book/ tree has no review in the record, since that review bounds what the release
keeps; and a record whose review carries no time of reading, which that bound is computed
from. Every review that covers the release's trees carries its book/ tree, so the earliest
review of that tree is the bound; an earlier-read commands review of the same book/ tree with
other exercises is kept with it. A refusal writes nothing and exits 2. --root names the
repository, by default this module's.
"""

import argparse
import re
import subprocess
import sys
import tomllib
from datetime import datetime
from pathlib import Path
from typing import Any, NoReturn

RECORD = Path("publication/acceptance/reviews.toml")
REVIEWS = {"commands", "reading"}
ENTRY = re.compile(r"(?m)^[ \t]*(?=\[\[)")


def refuse(reason: str) -> NoReturn:
    print(f"record.py: refused: {reason}", file=sys.stderr)
    sys.exit(2)


def loaded(text: str, what: str) -> dict[str, Any]:
    """TOML read from text; a document that does not parse is refused, not a traceback."""
    try:
        return tomllib.loads(text)
    except tomllib.TOMLDecodeError as bad:
        refuse(f"{what} is not valid TOML: {bad}")


def tables(text, kinds):
    """The tables a fields file holds, refused unless each is a `[[kind]]` table of the given
    kinds."""
    if "#" in text:
        refuse("the fields file holds a comment; the record keeps fields only")
    header, found = entries(text, "the fields file")
    if header.strip():
        refuse("the fields file must start each entry on a [[ line")
    if not found or not {kind for _, kind, _ in found} <= kinds:
        refuse(f"the fields file must hold only [[{']] or [['.join(sorted(kinds))}]] tables")
    data: dict[str, list[dict[str, Any]]] = {}
    for _, kind, row in found:
        data.setdefault(kind, []).append(row)
    return data


def entries(text, what="the record"):
    """The record's header and its entries, each as its text from its `[[` line to the next."""
    header, *blocks = ENTRY.split(text)
    if loaded(header, what) if header.strip() else {}:
        refuse(f"{what} holds a table that does not start on a [[ line")
    found = []
    for block in blocks:
        data = loaded(block, what)
        if len(data) != 1:
            refuse("a record entry must hold one table")
        ((kind, rows),) = data.items()
        if not (isinstance(rows, list) and len(rows) == 1 and isinstance(rows[0], dict)):
            refuse("a record entry must hold one [[table]]")
        found.append((block.strip("\n"), kind, rows[0]))
    return header, found


def write(record, header, blocks):
    """Write the record by a file beside it renamed over it: a failed write leaves the old one."""
    head = header.rstrip("\n") + "\n\n" if header.strip() else ""
    temporary = record.with_name(record.name + ".tmp")
    temporary.write_text(head + "\n\n".join(blocks) + "\n", encoding="utf-8")
    temporary.replace(record)


def review(root, fields):
    tables(fields, REVIEWS)
    record = root / RECORD
    header, found = entries(record.read_text(encoding="utf-8"))
    write(record, header, [block for block, _, _ in found] + [fields.strip("\n")])
    print(f"appended the review fields to {RECORD}")


def release(root, fields):
    rows = tables(fields, {"release"})["release"]
    version = (root / "VERSION").read_text(encoding="utf-8").strip()
    if len(rows) != 1 or rows[0].get("version") != version:
        refuse(f"the fields must hold one [[release]] table of version {version}, as VERSION says")
    run = subprocess.run(
        ["git", "-C", str(root), "rev-parse", "HEAD:book"],
        capture_output=True,
        text=True,
        check=False,
    )
    book = run.stdout.strip()
    record = root / RECORD
    header, found = entries(record.read_text(encoding="utf-8"))
    reviews = [(block, entry) for block, kind, entry in found if kind in REVIEWS]
    if any(
        not isinstance(entry.get("read"), datetime) or entry["read"].utcoffset() is None
        for _, entry in reviews
    ):
        refuse(
            "a review in the record has no read with a UTC offset, and a release keeps reviews "
            "by when they were read"
        )
    first = min((entry["read"] for _, entry in reviews if entry.get("book") == book), default=None)
    if run.returncode or first is None:
        refuse(f"no review in the record reads the head's book/ tree {book}")
    kept = [block for block, entry in reviews if entry["read"] >= first]
    write(record, header, [fields.strip("\n"), *kept])
    removed = len(reviews) - len(kept)
    print(f"recorded the reading of {version}; removed {removed} reviews read before {first}")


def main(argv=None):
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[2])
    parser.add_argument("kind", choices=("review", "release"))
    parser.add_argument("fields", type=Path)
    options = parser.parse_args(argv)
    fields = options.fields.read_text(encoding="utf-8")
    (review if options.kind == "review" else release)(options.root, fields)


if __name__ == "__main__":
    main()
