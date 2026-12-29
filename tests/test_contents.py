"""Check that the contents sets its entries apart by level, at the steps the layout declares."""

import itertools

import edition
from contents_layout import contents_entries


def step_above(above, below, step):
    """The ink gap between two entries. Two sections stand the section step apart; a chapter's
    first section stands the chapter step below it; a chapter stands the chapter step above the
    entry before it, whatever that is (a part's row stands closer than that step); a part's row
    stands the group step above the entry before it."""
    if below == "section":
        return step["chapter below"] if above == "chapter" else step["section"]
    if below == "chapter":
        return step["chapter above"]
    return step["group above"]


class ContentsSpacing(edition.Edition):
    def test_contents_sets_entries_apart_by_level(self):
        # The entries stand apart by level at the steps the layout declares: two sections by the
        # section step; a chapter by the chapter step under the entry above it and above its first
        # section; a part's row by the group step; and every entry keeps the declared gap before
        # its page number. The declared steps hold a hierarchy, so the page shows the levels: a
        # section step is the least, a chapter stands nearer its own first section than to the
        # entry above it, and a part's row stands farthest from what is above it.
        declared = edition.declared()
        step = {
            key: declared[f"contents step {key}"]
            for key in ("section", "chapter above", "chapter below", "group above", "group below")
        }
        self.assertLess(step["section"], step["chapter below"])
        self.assertLess(step["chapter below"], step["chapter above"])
        self.assertLess(step["chapter above"], step["group above"])
        self.assertLessEqual(step["group below"], step["chapter above"])
        contents_page = self.fact("contents page")
        first_chapter = next(m["page"] for m in self.fact("chapter marks") if m["chapter"] == "01")
        columns = []
        for page in self.pages()[contents_page - 1 : first_chapter - 1]:
            columns += contents_entries(page, declared, self.fact("contents groups"))
        entries = [entry for column in columns for entry in column]
        # The preface's opener stands first; then each chapter's entry, each section's, and each
        # part's row.
        entries[0]["kind"] = "opener"
        kinds = [entry["kind"] for entry in entries]
        self.assertEqual(kinds.count("section"), len(self.fact("sections")))
        self.assertEqual(kinds.count("chapter"), len(self.fact("chapters")))
        self.assertEqual(kinds.count("part"), len(self.fact("part openings")) + 1)
        for entry in entries:
            with self.subTest(entry=entry["text"]):
                self.assertGreaterEqual(
                    entry["page gap"],
                    declared["contents gap"] - 0.5,
                    "title reaches its page number",
                )
        for column in columns:
            for above, below in itertools.pairwise(column):
                if above["foot"] is None or below["top"] is None:
                    continue
                with self.subTest(above=above["text"], below=below["text"]):
                    self.assertAlmostEqual(
                        below["top"] - above["foot"],
                        step_above(above["kind"], below["kind"], step),
                        delta=0.5,
                    )
