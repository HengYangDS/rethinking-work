"""Page diagnostics of a built edition: the pages each chapter takes, the room a page has left,
the paragraph tails that would give up a line, and the layout rules, read before a layout
ticket.

    page_diagnostics.py [--json] ledger PDF [--baseline TSV]
        one row per chapter; against a baseline, what changed
    page_diagnostics.py [--json] slack PDF LEDGER [--each] [CHAPTER...]
        free body lines on a chapter's last page
    page_diagnostics.py [--json] tails PDF FIRST LAST [MOST]
        each page's free lines and its short paragraph tails
    page_diagnostics.py [--json] check PDF
        the layout rules, one line each
    page_diagnostics.py [--json] all PDF
        the ledger and the layout rules in one invocation

Every command prints one result through publication/presentation.py: a human frame, or the JSON
document with --json. A refusal is a result with one problem and exits 2.

The reports are in `page_reports.py` beside this module: the book's evaluation, the ledger, the
free lines, the tails and the rules (`layout_rules.py` holds the rule table and `pdf_pages.py`
reads a page's lines).
"""

import argparse
import sys
from pathlib import Path

# The module runs under `python -I`, which leaves the script's directory and the repository root
# off `sys.path`; the root is added so the sibling modules import by the package path the tests
# use.
if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from publication import presentation
from publication.diagnostics.page_reports import (
    Book,
    refuse,
    report_all,
    report_check,
    report_ledger,
    report_slack,
    report_tails,
)


def typst_input(text):
    """One `--input NAME=VALUE`, as Typst takes it."""
    name, equals, value = text.partition("=")
    if not (name and equals):
        raise argparse.ArgumentTypeError(f"{text!r} is not NAME=VALUE")
    return (name, value)


def global_options(target, input_dest):
    """The options every command takes, so one may stand before or after its command."""
    target.add_argument(
        "--root",
        default=argparse.SUPPRESS,
        help="the repository root (default: this module's repository)",
    )
    target.add_argument(
        "--main",
        default=argparse.SUPPRESS,
        help="the manuscript the book is built from (book/main.typ)",
    )
    target.add_argument(
        "--style",
        default=argparse.SUPPRESS,
        help="the module declaring the layout (publication/layout/style.typ)",
    )
    target.add_argument(
        "--input",
        dest=input_dest,
        action="append",
        type=typst_input,
        default=argparse.SUPPRESS,
        metavar="NAME=VALUE",
        help="a Typst input, as the build received it",
    )
    target.add_argument(
        "--json",
        action="store_true",
        default=argparse.SUPPRESS,
        help="print the JSON document on standard output, and nothing else",
    )


def parse(arguments):
    # A global option may stand before or after the command: the same declarations serve both, with
    # no default, and the defaults are filled after parsing, so a value given before the command
    # survives the subcommand's own parse. The inputs of the two sides are kept under two names and
    # joined afterwards, so the command's parse does not replace the inputs given before it.
    before = presentation.Parser(add_help=False)
    global_options(before, "input")
    after = presentation.Parser(add_help=False)
    global_options(after, "input_after")
    parser = presentation.Parser(
        prog="page_diagnostics.py",
        description="The pages of a built edition: chapter pages, free lines, tails, layout rules.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        parents=[before],
    )
    commands = parser.add_subparsers(
        dest="command", required=True, parser_class=presentation.Parser
    )

    ledger = commands.add_parser(
        "ledger",
        parents=[after],
        help="one row per chapter, or only what a baseline's pages changed",
    )
    ledger.add_argument("pdf")
    ledger.add_argument("--baseline", default=None)

    slack = commands.add_parser(
        "slack", parents=[after], help="free body lines on a chapter's last page"
    )
    slack.add_argument("pdf")
    slack.add_argument("ledger")
    slack.add_argument("--each", action="store_true")
    slack.add_argument("chapters", nargs="*", type=int)

    tails = commands.add_parser(
        "tails",
        parents=[after],
        help="a page range's free lines and short paragraph tails",
    )
    tails.add_argument("pdf")
    tails.add_argument("first", type=int)
    tails.add_argument("last", type=int)
    tails.add_argument("most", nargs="?", type=int, default=14)

    check = commands.add_parser("check", parents=[after], help="the layout rules, one line each")
    check.add_argument("pdf")

    everything = commands.add_parser(
        "all", parents=[after], help="the ledger and the rules in one invocation"
    )
    everything.add_argument("pdf")

    return parser.parse_args(arguments)


def main(argv=None):
    arguments = sys.argv[1:] if argv is None else argv
    command = "page_diagnostics.py"
    try:
        presentation.refuse_help(arguments)
        options = parse(arguments)
        command = f"page_diagnostics.py {options.command}"
        for name, value in (
            ("root", None),
            ("main", "book/main.typ"),
            ("style", "publication/layout/style.typ"),
            ("input", []),
            ("json", False),
        ):
            if not hasattr(options, name):
                setattr(options, name, value)
        options.input = [*options.input, *getattr(options, "input_after", [])]
        named = [options.pdf, getattr(options, "baseline", None), getattr(options, "ledger", None)]
        for path in filter(None, named):
            if not Path(path).is_file():
                raise refuse(
                    title="a named file does not exist",
                    evidence=f"{path} is not a file",
                    impact="nothing ran",
                    fix="pass a file that exists",
                )
        root = options.root or Path(__file__).resolve().parents[2]
        book = Book(root, options.main, options.style, options.input, options.pdf)
        if options.command == "ledger":
            result = report_ledger(book, options.baseline)
        elif options.command == "slack":
            result = report_slack(book, options.ledger, options.each, set(options.chapters))
        elif options.command == "tails":
            result = report_tails(book, options.first, options.last, options.most)
        elif options.command == "check":
            result = report_check(book)
        else:
            result = report_all(book)
        return presentation.emit(result, json_output=options.json)
    except presentation.Refused as refused:
        return presentation.emit(
            refused.result(command), json_output=presentation.wants_json(arguments)
        )


if __name__ == "__main__":
    sys.exit(main())
