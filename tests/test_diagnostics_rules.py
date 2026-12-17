"""The page report's layout rules on hand-built pages.

Each rule is called directly, without a PDF: the figures it measures, the ways a code block is
found and counted across pages, and the pages it refuses by name.
"""

import unittest
from xml.etree import ElementTree

from publication.diagnostics import page_diagnostics


def code_page(number, *lines):
    """One printed page of a code fixture: a running head, the lines with a blank line between,
    and the folio."""
    return "\n".join(["Head", *(part for line in lines for part in (line, "")), "", str(number)])


class SharedRules(unittest.TestCase):
    """The rules on hand-built pages: the figures they measure and the pages they refuse by name."""

    FACTS = {
        "breaks": [{"page": 1, "y": 20.0}],
        "blocks": [{"page": 2, "y": 20.0}],
        "block starts": [{"page": 1, "y": 120.0}],
        "block ends": [{"page": 2, "y": 60.0}],
    }
    DECLARED = {"split least": 45.0, "whole allowance": 32.0}

    def test_a_split_block_from_a_page_without_a_body_line_is_refused(self):
        with self.assertRaisesRegex(SystemExit, "page 1 has no body line"):
            page_diagnostics.split_blocks(self.FACTS, {2: 180.0}, self.DECLARED)

    def test_a_character_alone_under_a_hanging_opening_mark_is_found(self):
        # A cell wrapped to （共 / 读）: the line above starts with an opening mark, which hangs its
        # blank half past the cell's edge, as page 180 of the 1.0.1 edition set it.
        declared = {
            "line bound": 20.0,
            "body size": 9.5,
            "closing marks": "，。）",
            "opening marks": "（“",
        }
        lines = [(1, "（共", 147.38, 100.0), (1, "读）", 152.13, 114.0)]
        self.assertEqual(page_diagnostics.alone(lines, declared), [(1, "读）")])
        # A line above that starts with a character at that place is another column, not the cell.
        lines = [(1, "共同", 147.38, 100.0), (1, "读）", 152.13, 114.0)]
        self.assertEqual(page_diagnostics.alone(lines, declared), [])

    def test_a_word_of_ideographs_alone_is_measured(self):
        # A word set between two inline commands holds ideographs alone, as 一行写明 on page 114 of
        # the 8f501c3 build did; set 1.06 em a character, it opens past a bound of 0.05 em.
        declared = {"body size": 10.0, "open most": 0.05}

        def page(word, width):
            return ElementTree.fromstring(
                '<page xmlns="http://www.w3.org/1999/xhtml"><line><word xMin="0" '
                f'xMax="{width}" yMin="0" yMax="10">{word}</word></line></page>'
            )

        self.assertEqual(
            page_diagnostics.opened([page("一行写明", 41.8)], declared), [(1, "一行写明")]
        )
        self.assertEqual(page_diagnostics.opened([page("一行写明", 40.0)], declared), [])
        # A word holding marks is measured by its ideographs, one run of them included.
        self.assertEqual(
            page_diagnostics.opened([page("，第三次有了产出", 84.2)], declared),
            [(1, "，第三次有了产出")],
        )
        # Two ideographs are measured too: their count alone gives the denominator.
        self.assertEqual(page_diagnostics.opened([page("共同", 21.2)], declared), [(1, "共同")])
        self.assertEqual(page_diagnostics.opened([page("共同", 20.4)], declared), [])
        # One ideograph with marks is not measured; ideographs in two runs are.
        self.assertEqual(page_diagnostics.opened([page("，一。", 60.0)], declared), [])
        self.assertEqual(page_diagnostics.opened([page("甲、乙", 32.0)], declared), [(1, "甲、乙")])

    def test_a_heredoc_split_with_its_last_line_alone_is_found(self):
        # A heredoc names its closing word on its first line too; split seven lines and one, the
        # one is still found on the next page, and a whole one is not reported. The printed page
        # sets a blank line between the code's lines.
        def page(number, *lines):
            return "\n".join(["Head", *(part for line in lines for part in (line, "")), "", number])

        lines = ["cat > a.sh <<'EOF'", *(f"line {number}" for number in range(2, 8)), "EOF"]
        raws = [{"block": True, "page": 1, "text": "\n".join(lines)}]
        declared = {"split least": 45.0, "line bound": 20.0}
        split = [page("1", *lines[:7]), page("2", "EOF")]
        whole = [page("1", *lines), page("2", "after")]
        self.assertEqual(page_diagnostics.split_code(raws, split, declared), ([(1, 7, 1)], []))
        self.assertEqual(page_diagnostics.split_code(raws, whole, declared), ([], []))

    def test_a_split_block_whose_last_line_shares_its_start_with_another_is_found(self):
        # The seventh line and the last agree in their first 24 characters; the last is still
        # looked for only after the lines before it, in a split block and in a whole one.
        def page(number, *lines):
            return "\n".join(["Head", *(part for line in lines for part in (line, "")), "", number])

        shared = 'result = frame.groupby("weekday")'
        steps = [f"step {number}" for number in range(2, 7)]
        lines = ["#!/bin/sh", *steps, shared, shared + ".mean()"]
        raws = [{"block": True, "page": 1, "text": "\n".join(lines)}]
        declared = {"split least": 45.0, "line bound": 20.0}
        split = [page("1", *lines[:7]), page("2", lines[7])]
        whole = [page("1", *lines), page("2", "after")]
        # Two lines on the next page share their first 24 characters; the later one is the last.
        deep = [page("1", *lines[:6]), page("2", *lines[6:])]
        self.assertEqual(page_diagnostics.split_code(raws, split, declared), ([(1, 7, 1)], []))
        self.assertEqual(page_diagnostics.split_code(raws, whole, declared), ([], []))
        self.assertEqual(page_diagnostics.split_code(raws, deep, declared), ([(1, 6, 2)], []))

    def test_a_split_heredoc_is_counted_through_its_continuation_page(self):
        # The next page begins with a line holding the closing word; the block's own last line is
        # found in order among the lines after it, so the 4/4 split is not called thin.
        def page(number, *lines):
            return "\n".join(["Head", *(part for line in lines for part in (line, "")), "", number])

        lines = [
            "cat > a.sh <<'EOF'",
            "line 2",
            "line 3",
            "line 4",
            "echo EOF",
            "step 6",
            "step 7",
            "EOF",
        ]
        raws = [{"block": True, "page": 1, "text": "\n".join(lines)}]
        declared = {"split least": 45.0, "line bound": 20.0}
        split = [page("1", *lines[:4]), page("2", *lines[4:])]
        self.assertEqual(page_diagnostics.split_code(raws, split, declared), ([], []))

    def test_the_page_number_is_not_a_block_line(self):
        # The block's last output line is 1 alone on the next page; the first page's footer 1 is
        # not that line, and the split, three lines and one, is reported.
        def page(number, *lines):
            return "\n".join(["Head", *(part for line in lines for part in (line, "")), "", number])

        lines = ["print(total)", "step 2", "step 3", "1"]
        raws = [{"block": True, "page": 1, "text": "\n".join(lines)}]
        declared = {"split least": 45.0, "line bound": 20.0}
        split = [page("1", *lines[:3]), page("2", lines[3])]
        self.assertEqual(page_diagnostics.split_code(raws, split, declared), ([(1, 3, 1)], []))

    def test_a_block_line_is_not_found_in_a_sentence_above_it(self):
        # A sentence above the block names its first command; the block's lines are matched where
        # the printed line starts them, so the thin 2/4 split is still found.
        def page(number, *lines):
            return "\n".join(["Head", *(part for line in lines for part in (line, "")), "", number])

        block = ["ollama list", *(f"line {number}" for number in range(2, 7))]
        raws = [{"block": True, "page": 1, "text": "\n".join(block)}]
        declared = {"split least": 45.0, "line bound": 20.0}
        split = [page("1", "运行 ollama list 查看模型。", *block[:2]), page("2", *block[2:])]
        self.assertEqual(page_diagnostics.split_code(raws, split, declared), ([(1, 2, 4)], []))

    def test_a_block_line_is_not_found_in_an_earlier_block_sharing_its_start(self):
        # Two blocks open with the same command, alike in their first 24 characters; the second
        # block's first line is its own, so its thin 2/4 split is still found.
        def page(number, *lines):
            return "\n".join(["Head", *(part for line in lines for part in (line, "")), "", number])

        first = ["python3 model_ruler.py --local --out a.json", "line 2"]
        second = [
            "python3 model_ruler.py --local --out b.json",
            *(f"line {n}" for n in range(2, 7)),
        ]
        raws = [
            {"block": True, "page": 1, "text": "\n".join(first)},
            {"block": True, "page": 1, "text": "\n".join(second)},
        ]
        declared = {"split least": 45.0, "line bound": 20.0}
        split = [page("1", *first, *second[:2]), page("2", *second[2:])]
        self.assertEqual(page_diagnostics.split_code(raws, split, declared), ([(1, 2, 4)], []))

    def test_a_block_is_not_anchored_to_an_earlier_block_opening_with_its_prefix(self):
        # The block above holds one line that is the start of the next block's first line; the
        # next block starts after that line, so its thin 2/4 split is still found.
        def page(number, *lines):
            return "\n".join(["Head", *(part for line in lines for part in (line, "")), "", number])

        first = ["ollama list"]
        second = ["ollama list --verbose", *(f"line {n}" for n in range(2, 7))]
        raws = [
            {"block": True, "page": 1, "text": "\n".join(first)},
            {"block": True, "page": 1, "text": "\n".join(second)},
        ]
        declared = {"split least": 45.0, "line bound": 20.0}
        split = [page("1", *first, *second[:2]), page("2", *second[2:])]
        self.assertEqual(page_diagnostics.split_code(raws, split, declared), ([(1, 2, 4)], []))

    def test_a_block_sharing_its_first_line_with_an_earlier_block_is_found(self):
        # Two blocks open with the same line; the second block starts after the first one ends,
        # so its thin 2/4 split is still found.
        def page(number, *lines):
            return "\n".join(["Head", *(part for line in lines for part in (line, "")), "", number])

        first = ["def export_rows(rows):", "    return rows"]
        second = ["def export_rows(rows):", *(f"    line {n}" for n in range(2, 7))]
        raws = [
            {"block": True, "page": 1, "text": "\n".join(first)},
            {"block": True, "page": 1, "text": "\n".join(second)},
        ]
        declared = {"split least": 45.0, "line bound": 20.0}
        split = [page("1", *first, *second[:2]), page("2", *second[2:])]
        self.assertEqual(page_diagnostics.split_code(raws, split, declared), ([(1, 2, 4)], []))

    def test_a_command_wrapped_inside_its_first_page_is_found_parted(self):
        # The printed page wraps the command before 24 characters; the wrapped line still ends in
        # a continuation and the rest of the command is on the next page.
        def page(number, *lines):
            return "\n".join(["Head", *(part for line in lines for part in (line, "")), "", number])

        lines = ["echo one two three four five six \\", "echo next"]
        raws = [{"block": True, "page": 1, "text": "\n".join(lines)}]
        declared = {"split least": 45.0, "line bound": 20.0}
        split = [page("1", "echo one two", "three four five six \\"), page("2", "echo next")]
        whole = [
            page("1", "echo one two", "three four five six \\", "echo next"),
            page("2", "after"),
        ]
        self.assertEqual(
            page_diagnostics.split_code(raws, split, declared),
            ([(1, 2, 1)], [(1, "echo one two three four five six \\")]),
        )
        self.assertEqual(page_diagnostics.split_code(raws, whole, declared), ([], []))

    def test_a_parted_command_is_not_hidden_by_the_page_number(self):
        # The first page's footer reads 1 as the block's next line does; the command scan stops at
        # the first page's body and reports the line that ends in a continuation.
        def page(number, *lines):
            return "\n".join(["Head", *(part for line in lines for part in (line, "")), "", number])

        lines = ["echo a", "echo b", "echo one \\", "1", "echo c", "echo d", "echo e"]
        raws = [{"block": True, "page": 1, "text": "\n".join(lines)}]
        declared = {"split least": 45.0, "line bound": 20.0}
        split = [page("1", *lines[:3]), page("2", *lines[3:])]
        self.assertEqual(
            page_diagnostics.split_code(raws, split, declared), ([], [(1, "echo one \\")])
        )

    def test_a_page_without_a_page_number_keeps_its_last_body_line(self):
        # The first page has no printed page number; its last line is a body line, so a block
        # whole on it is not reported split.
        lines = ["line1", "line2", "line3", "line4"]
        raws = [{"block": True, "page": 1, "text": "\n".join(lines)}]
        declared = {"split least": 45.0, "line bound": 20.0}
        pages = ["\n".join(["Head", *lines]), "\n".join(["Head", "line4", "other", "2"])]
        self.assertEqual(page_diagnostics.split_code(raws, pages, declared), ([], []))

    def test_a_whole_block_is_not_reported_split_by_a_line_repeated_later(self):
        # The block's second line also stands on the next page; the whole block is skipped on its
        # first page and is not reported split.
        raws = [{"block": True, "page": 1, "text": "cd demo\nls"}]
        declared = {"split least": 45.0, "line bound": 20.0}
        pages = [code_page("1", "cd demo", "ls"), code_page("2", "ls", "other")]
        self.assertEqual(page_diagnostics.split_code(raws, pages, declared), ([], []))

    def test_a_whole_block_leaves_the_next_page_s_cursor_before_a_block_there(self):
        # A whole block on page 1 whose lines recur on page 2 does not move that page's cursor: a
        # block starting on page 2 with the repeated line and splitting 2/4 onto page 3 is found.
        first = ["cd demo", "ls"]
        second = ["ls", *(f"line {n}" for n in range(2, 7))]
        raws = [
            {"block": True, "page": 1, "text": "\n".join(first)},
            {"block": True, "page": 2, "text": "\n".join(second)},
        ]
        declared = {"split least": 45.0, "line bound": 20.0}
        pages = [
            code_page("1", *first),
            code_page("2", *second[:2]),
            code_page("3", *second[2:]),
        ]
        self.assertEqual(page_diagnostics.split_code(raws, pages, declared), ([(2, 2, 4)], []))

    def test_a_prose_word_that_begins_the_first_line_is_not_its_anchor(self):
        # A printed body line `echo` above the block opening `echo hello` does not complete that
        # line, so the block's own first line is its anchor and its thin 2/4 split is found.
        block = ["echo hello", *(f"echo {n}" for n in range(2, 7))]
        raws = [{"block": True, "page": 1, "text": "\n".join(block)}]
        declared = {"split least": 45.0, "line bound": 20.0}
        pages = [code_page("1", "echo", *block[:2]), code_page("2", *block[2:])]
        self.assertEqual(page_diagnostics.split_code(raws, pages, declared), ([(1, 2, 4)], []))

    def test_a_block_below_a_wrapped_line_does_not_anchor_on_its_continuation(self):
        # The block above prints its one line over two printed lines; the next block opens with a
        # line equal to the second printed one, which is not its own line, so its thin 2/4 split is
        # still found.
        first = ["echo one two three four"]
        second = ["three four", *(f"line {n}" for n in range(2, 7))]
        raws = [
            {"block": True, "page": 1, "text": "\n".join(first)},
            {"block": True, "page": 1, "text": "\n".join(second)},
        ]
        declared = {"split least": 45.0, "line bound": 20.0}
        pages = [
            code_page("1", "echo one two", "three four", *second[:2]),
            code_page("2", *second[2:]),
        ]
        self.assertEqual(page_diagnostics.split_code(raws, pages, declared), ([(1, 2, 4)], []))

    def test_a_block_with_no_printed_line_is_skipped(self):
        # A whitespace-only block has no line to find; it is skipped and the block after it is
        # still checked.
        lines = ["ollama list", *(f"line {n}" for n in range(2, 7))]
        raws = [
            {"block": True, "page": 1, "text": "   \n\t"},
            {"block": True, "page": 1, "text": "\n".join(lines)},
        ]
        declared = {"split least": 45.0, "line bound": 20.0}
        pages = [code_page("1", *lines[:2]), code_page("2", *lines[2:])]
        self.assertEqual(page_diagnostics.split_code(raws, pages, declared), ([(1, 2, 4)], []))

    def test_a_block_spanning_three_pages_is_reported_at_each_thin_end(self):
        # One printed line on page 1, ten on page 2, one on page 3: each boundary is thin.
        lines = [f"line {n}" for n in range(1, 13)]
        raws = [{"block": True, "page": 1, "text": "\n".join(lines)}]
        declared = {"split least": 45.0, "line bound": 20.0}
        pages = [
            code_page("1", lines[0]),
            code_page("2", *lines[1:11]),
            code_page("3", lines[11]),
        ]
        self.assertEqual(
            page_diagnostics.split_code(raws, pages, declared),
            ([(1, 1, 10), (2, 10, 1)], []),
        )

    def test_a_block_after_a_split_block_is_not_anchored_to_its_continuation(self):
        # Block A splits 3/3 and its part on page 2 opens with `make build`; block B starts on page
        # 2 with the same line and splits 2/4 onto page 3. B's own first line is after A's part.
        a = ["cat a", "a2", "a3", "make build", "a5", "a6"]
        b = ["make build", *(f"line {n}" for n in range(2, 7))]
        raws = [
            {"block": True, "page": 1, "text": "\n".join(a)},
            {"block": True, "page": 2, "text": "\n".join(b)},
        ]
        declared = {"split least": 45.0, "line bound": 20.0}
        pages = [
            code_page("1", *a[:3]),
            code_page("2", *a[3:], *b[:2]),
            code_page("3", *b[2:]),
        ]
        self.assertEqual(page_diagnostics.split_code(raws, pages, declared), ([(2, 2, 4)], []))

    def test_a_document_without_a_body_line_is_refused(self):
        with self.assertRaisesRegex(SystemExit, "no page has a body line"):
            page_diagnostics.short_pages(self.FACTS, {}, self.DECLARED)
