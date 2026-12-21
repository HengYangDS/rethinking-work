"""The one screen surface of the model ruler: a human frame and a JSON document for one result,
and the logger for diagnostics. It sits beside model_ruler.py because the exercises template is
copied and shipped without the repository's publication package, and holds the same contract as
publication/presentation.py.

A command's result is one value with two renderings: a human frame for a person at a terminal and
a JSON document for a program reading standard output. Diagnostics that are not a result go to
standard error through `logging`, configured once here. The standard is the Screen Surface section
of ETHOS's product design contract (2026-12-20).
"""

import argparse
import json
import logging
import math
import os
import sys
import unicodedata
from dataclasses import dataclass
from typing import NoReturn

SCHEMA_VERSION = 1
# One blank column between the widest label's colon and the value column.
LABEL_GAP = 1
BLOCK_INDENT = 2
STATE_COLOURS = {"ok": "32", "failed": "31", "refused": "31"}
LEVEL_NAMES = {
    logging.DEBUG: "debug",
    logging.INFO: "info",
    logging.WARNING: "warn",
    logging.ERROR: "error",
    logging.CRITICAL: "error",
}
_RESERVED = frozenset(logging.LogRecord("", 0, "", 0, "", None, None).__dict__) | {
    "message",
    "asctime",
}
_OUTPUT_KEYS = frozenset({"level", "logger", "message"})


@dataclass(frozen=True)
class Problem:
    """One refusal: what went wrong, its evidence, what it cost and the next step."""

    title: str
    evidence: str
    impact: str
    fix: str


@dataclass(frozen=True)
class Section:
    """A labelled block of rows: the rows for a program, the lines for a person."""

    label: str
    rows: tuple[object, ...]
    lines: tuple[str, ...]


@dataclass(frozen=True)
class Result:
    """The one result of an invocation, rendered as a frame or a document."""

    command: str
    ok: bool
    fields: tuple[tuple[str, object], ...] = ()
    next: str | None = None
    problem: Problem | None = None
    status: int = 0
    state: str = ""

    @property
    def word(self) -> str:
        """The state the frame names after the command."""
        return self.state or ("ok" if self.ok else "failed")


class Refused(Exception):
    """A command refuses its input or cannot run: one problem and the exit status."""

    def __init__(self, problem: Problem, status: int = 2):
        super().__init__(problem.title)
        self.problem = problem
        self.status = status

    def result(self, command: str) -> Result:
        return Result(
            command=command,
            ok=False,
            problem=self.problem,
            status=self.status,
            state="refused",
        )


class _Help(argparse.Action):
    """argparse's help action, refusing instead of printing when the JSON document was asked
    for: standard output then holds the document and nothing else."""

    def __init__(
        self, option_strings, dest=argparse.SUPPRESS, default=argparse.SUPPRESS, help=None
    ):
        super().__init__(
            option_strings=option_strings, dest=dest, default=default, nargs=0, help=help
        )

    def __call__(self, parser, namespace, values, option_string=None):
        if parser.json_state.get("json"):
            raise Refused(_help_problem())
        parser.print_help()
        parser.exit()


class Parser(argparse.ArgumentParser):
    """An argument parser whose usage refusal is a Result's problem, not argparse's own text;
    a long option takes no abbreviation, so --json has one spelling. Its help action refuses
    when the JSON document was asked for, whichever spelling of help argparse accepts."""

    def __init__(self, *args, **kwargs):
        kwargs.setdefault("allow_abbrev", False)
        add_help = kwargs.pop("add_help", True)
        state = kwargs.pop("json_state", None)
        super().__init__(*args, add_help=False, **kwargs)
        self.json_state = {} if state is None else state
        if add_help:
            self.add_argument("-h", "--help", action=_Help, help="show this help message and exit")

    def add_subparsers(self, **kwargs):
        parent, parsers = self, kwargs.get("parser_class", type(self))

        def shared(*args, **rest):
            return parsers(*args, json_state=parent.json_state, **rest)

        kwargs["parser_class"] = shared
        return super().add_subparsers(**kwargs)

    def parse_args(self, args=None, namespace=None):
        self.json_state["json"] = False
        return super().parse_args(args, namespace)

    def parse_known_args(self, args=None, namespace=None):
        arguments = sys.argv[1:] if args is None else list(args)
        self.json_state["json"] = self.json_state.get("json", False) or wants_json(arguments)
        return super().parse_known_args(arguments, namespace)

    def error(self, message: str) -> NoReturn:
        raise Refused(
            Problem(
                title="the command line is not valid",
                evidence=message,
                impact="nothing ran",
                fix=f"run {self.prog} --help for the options the command takes",
            )
        )


def _options(arguments) -> list[str]:
    """The arguments before any `--` terminator: the ones argparse reads as options."""
    cut = arguments.index("--") if "--" in arguments else len(arguments)
    return list(arguments[:cut])


def wants_json(arguments) -> bool:
    """Whether the arguments before any `--` terminator ask for the JSON document."""
    return "--json" in _options(arguments)


def _help_problem() -> Problem:
    return Problem(
        title="--help is not a JSON document",
        evidence="--help and --json were given together; the help text is plain text",
        impact="nothing ran and no help was printed",
        fix="run the command with --help alone to read its help",
    )


def refuse_help(arguments) -> None:
    """Refuse --help together with --json: argparse writes help as plain text, and with --json
    standard output holds the document and nothing else. The parser's help action refuses every
    spelling argparse accepts; this refuses the plain ones before the parser runs."""
    options = _options(arguments)
    if wants_json(arguments) and any(flag in options for flag in ("-h", "--help")):
        raise Refused(_help_problem())


def width(text: str) -> int:
    """Display width of text: an East Asian wide or full-width character counts as two cells."""
    return sum(_cell(character) for character in text)


def _cell(character: str) -> int:
    if unicodedata.combining(character):
        return 0
    return 2 if unicodedata.east_asian_width(character) in {"F", "W"} else 1


def _terminal(stream) -> bool:
    try:
        return bool(stream.isatty())
    except AttributeError, OSError, ValueError:
        return False


def _coloured(stream) -> bool:
    """Colour only on a terminal, with NO_COLOR unset and TERM not dumb."""
    return _terminal(stream) and "NO_COLOR" not in os.environ and os.environ.get("TERM") != "dumb"


def _paint(text: str, code: str | None, stream) -> str:
    return f"\033[{code}m{text}\033[0m" if code and _coloured(stream) else text


def _chunks(text: str, room: int) -> list[str]:
    """Text in pieces of at most `room` display cells, a piece broken after a space near its end."""
    room = max(room, 1)
    pieces, current, used = [], "", 0
    for character in text:
        step = _cell(character)
        if used + step > room and current:
            space = current.rfind(" ")
            if space > 0 and width(current[:space]) >= room // 2:
                pieces.append(current[:space])
                current = current[space + 1 :]
                used = width(current)
            else:
                pieces.append(current)
                current, used = "", 0
        current += character
        used += step
    pieces.append(current)
    return pieces


def _expand_tabs(text: str, start: int) -> str:
    """Tabs as spaces at eight-cell tab stops, measured from the line's start column: a terminal
    lays a tab out by column, so a wrapped line that counted it as one cell would overflow."""
    pieces, column = [], start
    for character in text:
        if character == "\t":
            advance = 8 - column % 8
            pieces.append(" " * advance)
            column += advance
        else:
            pieces.append(character)
            column += _cell(character)
    return "".join(pieces)


def _columns(stream) -> int:
    """The width of the stream's own terminal; a positive COLUMNS, then 80, where it has none."""
    try:
        columns = os.get_terminal_size(stream.fileno()).columns
    except AttributeError, OSError, ValueError:
        columns = 0
    if columns > 0:
        return columns
    try:
        declared = int(os.environ.get("COLUMNS", ""))
    except ValueError:
        declared = 0
    return declared if declared > 0 else 80


def frame(result: Result, stream) -> str:
    """The human frame: the command and its state first, then labelled fields, then next."""
    word = _paint(result.word, STATE_COLOURS.get(result.word), stream)
    lines = [f"{result.command}: {word}"]
    entries: list[tuple[str, object]] = []
    if result.problem is not None:
        problem = result.problem
        entries += [
            ("title", problem.title),
            ("evidence", problem.evidence),
            ("impact", problem.impact),
            ("fix", problem.fix),
        ]
    entries += result.fields
    if result.next is not None:
        entries.append(("next", result.next))
    labels = [label + ":" for label, value in entries if not isinstance(value, Section)]
    column = max((width(label) for label in labels), default=0) + LABEL_GAP
    terminal = _terminal(stream)
    limit = _columns(stream) if terminal else 0
    for label, value in entries:
        if isinstance(value, Section):
            lines.append(f"{label}:")
            for line in value.lines:
                pieces = (
                    _chunks(_expand_tabs(line, BLOCK_INDENT), limit - BLOCK_INDENT)
                    if limit
                    else [line]
                )
                lines.extend(" " * BLOCK_INDENT + piece for piece in pieces)
            continue
        head = f"{label}:{' ' * (column - width(label + ':'))}"
        for index, text in enumerate(str(value).split("\n")):
            pieces = _chunks(_expand_tabs(text, column), limit - column) if limit else [text]
            lines.append((head if index == 0 else " " * column) + pieces[0])
            lines.extend(" " * column + piece for piece in pieces[1:])
    return "\n".join(lines) + "\n"


def document(result: Result) -> str:
    """The JSON document: schema_version, the outcome, the declared keys in order, the problem."""
    content: dict[str, object] = {
        "schema_version": SCHEMA_VERSION,
        "ok": result.ok,
        "command": result.command,
    }
    for key, value in result.fields:
        content[key] = list(value.rows) if isinstance(value, Section) else value
    if result.next is not None:
        content["next"] = result.next
    if result.problem is not None:
        problem = result.problem
        content["problem"] = {
            "title": problem.title,
            "evidence": problem.evidence,
            "impact": problem.impact,
            "fix": problem.fix,
        }
    return json.dumps(content, indent=2, ensure_ascii=False)


def emit(result: Result, *, json_output: bool, stream=None) -> int:
    """Write the one result and return the exit status: 0 for ok, else the result's status.

    With `json_output`, standard output holds the document and nothing else. Without it, a
    refusal goes to standard error and every other result to standard output; `stream` replaces
    either destination for a test.
    """
    if json_output:
        out = sys.stdout if stream is None else stream
        out.write(document(result) + "\n")
        out.flush()
    else:
        out = (
            stream
            if stream is not None
            else (sys.stderr if result.word == "refused" else sys.stdout)
        )
        out.write(frame(result, out))
        out.flush()
    return 0 if result.ok else result.status


def _log_form(stream) -> str:
    chosen = os.environ.get("LOG_FORMAT", "").strip().lower()
    if chosen in {"human", "json"}:
        return chosen
    return "human" if _terminal(stream) else "json"


class Handler(logging.Handler):
    """Writes each record as a human line on a terminal and as one JSON object otherwise."""

    def __init__(self, stream=None):
        super().__init__()
        self.stream = stream

    def emit(self, record):
        stream = sys.stderr if self.stream is None else self.stream
        level = LEVEL_NAMES.get(record.levelno, record.levelname.lower())
        attributes = _attributes(record)
        if _log_form(stream) == "json":
            line = json.dumps(
                {"level": level, "logger": record.name, "message": record.getMessage()}
                | attributes,
                ensure_ascii=False,
            )
        else:
            extras = "".join(f" {key}={_plain(value)}" for key, value in attributes.items())
            line = f"{level}: {record.getMessage()}{extras}"
        stream.write(line + "\n")
        stream.flush()


def _attributes(record) -> dict:
    """The record's own attributes: one name each, an output name kept clear under an unused
    extra_ prefix, and every value as text, a number, a boolean or null."""
    names = [key for key in record.__dict__ if key not in _RESERVED]
    taken = {*names, *_OUTPUT_KEYS}
    attributes = {}
    for key in names:
        name = key
        if name in _OUTPUT_KEYS:
            name = f"extra_{key}"
            while name in taken:
                name = f"extra_{name}"
            taken.add(name)
        attributes[name] = _attribute(record.__dict__[key])
    return attributes


def _attribute(value):
    """One attribute value as the logger writes it: a non-finite float and any non-scalar are
    written as their str."""
    if isinstance(value, float) and not math.isfinite(value):
        return str(value)
    if value is None or isinstance(value, (str, int, float)):
        return value
    return str(value)


def _plain(value) -> str:
    return value if isinstance(value, str) else json.dumps(value, ensure_ascii=False)


def configure(program: str, *, debug: bool = False, stream=None) -> logging.Logger:
    """Configure the program's one logger: INFO, or DEBUG when the caller enables it."""
    logger = logging.getLogger(program)
    logger.handlers = [Handler(stream)]
    logger.propagate = False
    logger.setLevel(logging.DEBUG if debug else logging.INFO)
    return logger
