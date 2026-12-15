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
from pathlib import Path

RECORD = Path("publication/acceptance/reviews.toml")
REVIEWS = {"commands", "reading"}
ENTRY = re.compile(r"(?m)^(?=\[\[)")


def refuse(reason):
    print(f"record.py: refused: {reason}", file=sys.stderr)
    sys.exit(2)


def tables(text, kinds):
    """The tables a fields file holds, refused unless they are arrays of the given kinds only."""
    if "#" in text:
        refuse("the fields file holds a comment; the record keeps fields only")
    data = tomllib.loads(text)
    if not data or not set(data) <= kinds or not all(isinstance(v, list) for v in data.values()):
        refuse(f"the fields file must hold only [[{']] or [['.join(sorted(kinds))}]] tables")
    return data


def entries(text):
    """The record's header and its entries, each as its text from its `[[` line to the next."""
    header, *blocks = ENTRY.split(text)
    found = []
    for block in blocks:
        ((kind, rows),) = tomllib.loads(block).items()
        found.append((block.strip("\n"), kind, rows[0]))
    return header, found


def write(record, header, blocks):
    head = header.rstrip("\n") + "\n\n" if header.strip() else ""
    record.write_text(head + "\n\n".join(blocks) + "\n", encoding="utf-8")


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
    if any("read" not in entry for _, entry in reviews):
        refuse(
            "a review in the record has no read, and a release keeps reviews by when they were read"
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
