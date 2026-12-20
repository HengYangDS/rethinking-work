"""The layout rules of the edition: one input package, one rule table, two readers.

A rule reads one `Layout` package: the document facts one evaluation of the book gives, the
declarations the layout gives, the PDF's pages and text, its feet, its lines and the text block's
left edge. Each rule names the facts, declarations and views it reads; `run_rules` validates them
before the rule runs. `page_diagnostics.py check` prints every rule on a PDF already built, and
`tests/test_layout.py` runs the same table on its own build, so the report and the test apply one
reading of each rule. The checks themselves are in `layout_checks.py`.
"""

from collections import Counter
from collections.abc import Callable
from dataclasses import dataclass, field
from typing import Any

from publication.diagnostics.layout_checks import (
    alone,
    closing_marks_opening,
    code_lines_not_whole,
    figure_sections,
    lead_ins,
    least_lines,
    off_centre_figures,
    opened,
    opening_blocks,
    paragraph_starts,
    short_pages,
    split_blocks,
    split_code,
    table_alignment,
)
from publication.diagnostics.pdf_pages import feet_of, page_lines


def _number(value):
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def _string(value):
    return isinstance(value, str)


def _whole(value):
    return isinstance(value, int) and not isinstance(value, bool)


def _place(item):
    return (
        isinstance(item, dict)
        and isinstance(item.get("page"), int)
        and _number(item.get("x"))
        and _number(item.get("y"))
    )


def _places(items):
    return isinstance(items, list) and all(_place(item) for item in items)


def _spot(item):
    return isinstance(item, dict) and isinstance(item.get("page"), int) and _number(item.get("y"))


def _raws(items):
    return isinstance(items, list) and all(
        isinstance(item, dict)
        and isinstance(item.get("text"), str)
        and (item.get("lang") is None or isinstance(item.get("lang"), str))
        and isinstance(item.get("block"), bool)
        and isinstance(item.get("page"), int)
        for item in items
    )


def _tables(items):
    return isinstance(items, list) and all(
        isinstance(item, dict)
        and _whole(item.get("columns"))
        and isinstance(item.get("cells"), list)
        and all(isinstance(cell, str) for cell in item["cells"])
        and isinstance(item.get("align"), list)
        and all(isinstance(align, str) for align in item["align"])
        and len(item["align"]) == item["columns"]
        for item in items
    )


def _figure_sections(items):
    return isinstance(items, list) and all(
        isinstance(item, dict)
        and isinstance(item.get("caption"), str)
        and _spot(item.get("heading"))
        and _spot(item.get("next"))
        for item in items
    )


def _chapter_marks(items):
    return isinstance(items, list) and all(
        isinstance(item, dict)
        and isinstance(item.get("chapter"), str)
        and isinstance(item.get("page"), int)
        for item in items
    )


# The shape each evaluated fact must have for the rules that read it: a list whose items hold the
# named fields, so a fact whose expression changed shape is refused before a rule misreads it.
FACT_SHAPES = {
    "raws": _raws,
    "breaks": _places,
    "blocks": _places,
    "block starts": _places,
    "block ends": _places,
    "paragraphs": _places,
    "openings": _places,
    "tables": _tables,
    "figure sections": _figure_sections,
    "chapter marks": _chapter_marks,
}

# The shape of each declaration a rule reads: lengths and the justification's opening as numbers,
# counts as whole numbers, the marks and the number pattern as strings.
DECLARED_SHAPES = {
    "body size": _number,
    "body line": _number,
    "line bound": _number,
    "whole allowance": _number,
    "whole lines": _whole,
    "split least": _number,
    "open most": _number,
    "closing marks": _string,
    "opening marks": _string,
    "number pattern": _string,
}


@dataclass
class Layout:
    """Everything the rules read, handed over once and in one shape."""

    facts: dict = field(default_factory=dict)
    declared: dict = field(default_factory=dict)
    pages: list = field(default_factory=list)
    text: list = field(default_factory=list)
    feet: dict = field(default_factory=dict)
    lines: list = field(default_factory=list)
    margin: float | None = None

    @classmethod
    def of(cls, facts, declared, pages, text, feet=None):
        """Build the package from one evaluation, one layout and the PDF's two reads."""
        paragraphs = facts.get("paragraphs")
        margin = (
            Counter(round(item["x"], 2) for item in paragraphs).most_common(1)[0][0]
            if paragraphs
            else None
        )
        return cls(
            facts=facts,
            declared=declared,
            pages=pages,
            text=text,
            feet=feet_of(pages) if feet is None else feet,
            lines=page_lines(pages),
            margin=margin,
        )


@dataclass(frozen=True)
class Rule:
    """One layout rule: what it reads, what it returns as clear, and how the report prints it."""

    name: str
    check: Callable[[Layout], Any]
    clear: Any
    show: Callable[[Layout, Any], str]
    failure: str
    facts: tuple[str, ...] = ()
    declared: tuple[str, ...] = ()
    views: tuple[str, ...] = ()
    # The subject the rule measures, so a test can refuse a build that gives it nothing to check.
    measured: Callable[[Layout], bool] | None = None


def validate(rule, layout):
    """Refuse a package that does not give the rule what it reads, by name."""
    for name in rule.facts:
        if name not in layout.facts:
            raise SystemExit(
                f"layout_rules: {rule.name} reads the fact {name!r}, which the evaluation does"
                " not give"
            )
        shape = FACT_SHAPES.get(name)
        if shape is None or not shape(layout.facts[name]):
            raise SystemExit(
                f"layout_rules: the fact {name!r} read by {rule.name} is not the shape its rules"
                " expect"
            )
    for name in rule.declared:
        if name not in layout.declared:
            raise SystemExit(
                f"layout_rules: {rule.name} reads the declaration {name!r}, which the layout"
                " does not give"
            )
        shape = DECLARED_SHAPES.get(name)
        if shape is None or not shape(layout.declared[name]):
            raise SystemExit(
                f"layout_rules: the declaration {name!r} read by {rule.name} is not the shape"
                " its rules expect"
            )
    for name in rule.views:
        if getattr(layout, name) is None:
            if name == "margin":
                raise SystemExit(
                    "layout_rules: the edition marks no body paragraph, so the text block has no"
                    " left edge"
                )
            raise SystemExit(
                f"layout_rules: {rule.name} reads {name}, which this build does not give"
            )


def run_rules(layout):
    """Validate each rule's inputs and check it, in the table's order."""
    for rule in RULES:
        validate(rule, layout)
        yield rule, rule.check(layout)


def _repr(_, findings):
    return repr(findings)


def _show_split_code(layout, findings):
    thin, parted = findings
    return f"thin: {thin} parted: {parted} least {least_lines(layout.declared)}"


def _show_split_blocks(layout, findings):
    return f"{findings} least {round(layout.declared['split least'])} pt"


def _show_short_pages(layout, findings):
    declared = layout.declared
    lines = {page: round(left / declared["body line"], 1) for page, left in findings.items()}
    return f"{lines} allowed {round(declared['whole allowance'])} pt"


# Every layout rule, once. The report and the test both walk this table.
RULES = (
    Rule(
        "alone",
        alone,
        [],
        _repr,
        "lines that hold one Han character alone",
        declared=("line bound", "body size", "closing marks", "opening marks"),
        views=("lines",),
        measured=lambda layout: bool(layout.lines),
    ),
    Rule(
        "opened",
        opened,
        [],
        _repr,
        "justified lines opened past the declared bound",
        declared=("body size", "open most"),
        views=("pages",),
        measured=lambda layout: bool(layout.pages),
    ),
    Rule(
        "split code",
        split_code,
        ([], []),
        _show_split_code,
        "code blocks split past the least part or inside a command",
        facts=("raws",),
        declared=("split least", "line bound", "whole lines"),
        views=("text",),
        measured=lambda layout: any(
            raw["block"] and raw["text"].strip() for raw in layout.facts["raws"]
        ),
    ),
    Rule(
        "split blocks",
        split_blocks,
        [],
        _show_split_blocks,
        "split blocks with a part below the declared least",
        facts=("breaks", "block starts", "block ends"),
        declared=("split least",),
        views=("feet",),
        measured=lambda layout: bool(layout.facts["block starts"]),
    ),
    Rule(
        "short pages (free lines)",
        short_pages,
        {},
        _show_short_pages,
        "pages left short before a block that opens the next page, in pt",
        facts=("breaks", "blocks"),
        declared=("whole allowance", "body line"),
        views=("feet",),
        measured=lambda layout: bool(opening_blocks(layout.facts)),
    ),
    Rule(
        "code lines whole",
        code_lines_not_whole,
        [],
        _repr,
        "code blocks with a declared language whose lines do not print whole on one line",
        facts=("raws",),
        views=("text",),
        measured=lambda layout: any(raw["block"] and raw["lang"] for raw in layout.facts["raws"]),
    ),
    Rule(
        "lead-in",
        lead_ins,
        [],
        _repr,
        "a page ends with a lead-in whose block is not on the page",
        views=("pages",),
        measured=lambda layout: bool(layout.pages),
    ),
    Rule(
        "figure section",
        figure_sections,
        [],
        _repr,
        "figures set outside their own section",
        facts=("figure sections",),
        views=("lines",),
        measured=lambda layout: bool(layout.facts["figure sections"]),
    ),
    Rule(
        "figure centre",
        off_centre_figures,
        [],
        _repr,
        "figures set off the centre of the column",
        facts=("figure sections",),
        views=("pages", "margin"),
        measured=lambda layout: bool(layout.facts["figure sections"]),
    ),
    Rule(
        "closing mark",
        closing_marks_opening,
        [],
        _repr,
        "body lines that open with a closing mark",
        declared=("closing marks",),
        views=("lines", "margin"),
        measured=lambda layout: bool(layout.lines),
    ),
    Rule(
        "paragraph starts",
        paragraph_starts,
        [],
        _repr,
        "body paragraphs without aligned starts or the declared spacing",
        facts=("paragraphs", "breaks", "openings", "chapter marks"),
        declared=("body size", "body line", "opening marks"),
        views=("pages", "margin"),
        measured=lambda layout: bool(layout.facts["paragraphs"]) and bool(layout.facts["openings"]),
    ),
    Rule(
        "table align",
        table_alignment,
        [],
        _repr,
        "table columns not aligned as their contents read",
        facts=("tables",),
        declared=("number pattern",),
        measured=lambda layout: (
            bool(layout.facts["tables"])
            and any("right" in table["align"] for table in layout.facts["tables"])
        ),
    ),
)
