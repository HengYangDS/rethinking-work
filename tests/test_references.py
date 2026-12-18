"""Hold the book's relative chapter and part references to the manuscript's order.

A reference by number is derived (`#chapref`, `#chapnum`, `#partref`); a relative one, 上一章 or
下一章, is written, so it must point at the chapter just before or after the one it stands in, in
the order of book/manuscript.typ. A relative part reference, 上一部 or 下一部, names its part in
`#partrel`, which the layout checks. Read from the sources; no build is needed.
"""

import re
import unittest

from edition import ROOT

OPENING = re.compile(r"#chapter\((.*?)\)<([a-z-]+)>", re.S)
KIND = re.compile(r'kind:\s*"([a-z]+)"')
MARK = re.compile(r"\bmark:")
RELATIVE = re.compile(r"#link\(<([a-z-]+)>\)\[(上一章|下一章)\]")
# A relative part reference names its part, and the layout checks it (`partrel`).
RELATIVE_PART = re.compile(r'#partrel\("(?:上一部|下一部)", "[^"]+"\)')


def expected_neighbour(order, index, word):
    """The chapter a relative word names from the chapter at `index`, or None past either end."""
    if word == "上一章":
        return order[index - 1] if index > 0 else None
    return order[index + 1] if index + 1 < len(order) else None


def openings(text):
    """Each chapter opening in `text`: its place, its label and its kind, by default `chapter`.
    An opening with its own mark (the closing, the afterword, the index) is of kind `mark`."""
    for match in OPENING.finditer(text):
        kind = KIND.search(match.group(1))
        named = "mark" if MARK.search(match.group(1)) else kind.group(1) if kind else "chapter"
        yield match.start(), match.group(2), named


class RelativeReferences(unittest.TestCase):
    def test_a_relative_reference_past_either_end_has_no_neighbour(self):
        order = ["first", "second"]
        self.assertEqual(expected_neighbour(order, 0, "上一章"), None)
        self.assertEqual(expected_neighbour(order, 1, "下一章"), None)
        self.assertEqual(expected_neighbour(order, 0, "下一章"), "second")
        self.assertEqual(expected_neighbour(order, 1, "上一章"), "first")

    def test_previous_and_next_chapter_point_at_their_neighbours(self):
        manuscript = (ROOT / "book/manuscript.typ").read_text(encoding="utf-8")
        # The front matter's include, then each part's declared files, in reading order.
        names = re.findall(r'#include "([^"]+)"', manuscript) + [
            name + ".typ"
            for files in re.findall(r"files: \(([^)]*)\)", manuscript)
            for name in re.findall(r'"([^"]+)"', files)
        ]
        # Only `chapter` openings are numbered 第 N 章; the other kinds have their own names.
        order = [
            label
            for name in names
            for _, label, kind in openings((ROOT / "book" / name).read_text(encoding="utf-8"))
            if kind == "chapter"
        ]
        # Every Typst file under book/, as the part test below reads: the manuscript's order only
        # lists the files it includes.
        book = ROOT / "book"
        sources = {path: path.read_text(encoding="utf-8") for path in book.rglob("*.typ")}
        wrong, seen = [], 0
        for path, text in sources.items():
            for match in RELATIVE.finditer(text):
                target, word = match.groups()
                before = [label for start, label, _ in openings(text) if start < match.start()]
                own = before[-1] if before else None
                index = order.index(own) if own in order else None
                expected = expected_neighbour(order, index, word) if index is not None else None
                seen += 1
                if target != expected:
                    wrong.append((path.name, word, target, expected))
        self.assertGreater(seen, 0)
        # Every 上一章 and 下一章 names its chapter, so none escapes the check above.
        plain = [
            (path.name, word)
            for path, text in sources.items()
            for word in re.findall("上一章|下一章", RELATIVE.sub("", text))
        ]
        self.assertEqual(plain, [])
        self.assertEqual(wrong, [])

    def test_previous_and_next_part_name_their_part(self):
        sources = {
            path: path.read_text(encoding="utf-8") for path in (ROOT / "book").rglob("*.typ")
        }
        plain = [
            (path.name, word)
            for path, text in sorted(sources.items())
            for word in re.findall("上一部|下一部", RELATIVE_PART.sub("", text))
        ]
        self.assertEqual(plain, [])


if __name__ == "__main__":
    unittest.main()
