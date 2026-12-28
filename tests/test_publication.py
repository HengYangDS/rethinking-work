"""Check the publication's declared inputs and identity through the native Typst reader."""

import itertools
import operator
import re
import unittest
import xml.etree.ElementTree as ET

import edition
from edition import BACK_MATTER_SECTIONS, ROOT

from publication.supply import manifests

# A path private to one host: a home directory on macOS, Linux or Windows, and macOS's temporary
# folder. A portable input names none; a reader's own paths differ.
PRIVATE_PATH = re.compile(rb"/Users/[^/]+/|/home/[^/]+/|/private/tmp/|C:\\Users\\[^\\]+\\")


def page_pieces(page, gap=None):
    """A page's words as the pieces a reader sees, top to bottom and left to right, each with the x
    it starts at: words whose ink middles are within 6 pt share a line (a Chinese character and a
    digit on one line sit up to about 4 pt apart, while the closest lines of the book are more than
    14 pt apart); a gap wider than `gap` points, when given, starts another piece, as between two
    columns or after a column's entry indent."""
    rows = []
    for word in sorted(
        page.findall(".//pdf:word", edition.NS),
        key=lambda word: float(word.get("yMin")) + float(word.get("yMax")),
    ):
        middle = (float(word.get("yMin")) + float(word.get("yMax"))) / 2
        if rows and abs(rows[-1][0] - middle) < 6:
            rows[-1][1].append(word)
        else:
            rows.append((middle, [word]))
    pieces = []
    for _, row in rows:
        row.sort(key=lambda word: float(word.get("xMin")))
        piece = row[0].text or ""
        start = float(row[0].get("xMin"))
        for before, word in itertools.pairwise(row):
            if gap is not None and float(word.get("xMin")) - float(before.get("xMax")) > gap:
                pieces.append((start, piece))
                piece, start = "", float(word.get("xMin"))
            piece += word.text or ""
        pieces.append((start, piece))
    return pieces


def visual_lines(page, gap=None):
    """A page's pieces as the lines a reader sees."""
    return [text for _, text in page_pieces(page, gap)]


def index_entries(page, columns, text_width, gutter):
    """The index page's entries, read column by column, each name joined to its pages.

    The index fills the text block, `text_width` pt wide, in `columns` columns `gutter` pt apart.
    A word joins the column it stands in. Within a column the foot of each word's ink places its
    line: a name and the digits of its pages sit on one line with their feet 1.1 pt apart, and the
    next line of the index stands 11 pt on. A line continues the entry above it when that line
    ends with the comma between two pages, or when it starts with a page and the line above ends
    with a name; any other line starts an entry. The page's folio, which follows a line that ends
    with a page, stands as a piece of its own."""
    width = (text_width - (columns - 1) * gutter) / columns
    words = page.findall(".//pdf:word", edition.NS)
    left = min(float(word.get("xMin")) for word in words)
    found = []
    for index in range(columns):
        edge = left + index * (width + gutter)
        band = sorted(
            (word for word in words if edge - 2 <= float(word.get("xMin")) < edge + width),
            key=lambda word: (float(word.get("yMax")), float(word.get("xMin"))),
        )
        lines = []
        for word in band:
            foot = float(word.get("yMax"))
            if not lines or foot - lines[-1][0] > 4:
                lines.append([foot, word.text or ""])
            else:
                lines[-1][1] += word.text or ""
        for _, text in lines:
            after = found[-1] if found else ""
            if found and (
                after.endswith("，") or (text[:1].isdigit() and not after[-1:].isdigit())
            ):
                found[-1] += text
            else:
                found.append(text)
    return found


def contents_text(page, columns, text_width, gutter):
    """A contents page's text, read column by column: each column's words joined line by line,
    top to bottom, so that an entry's text and its page stand next to each other."""
    width = (text_width - (columns - 1) * gutter) / columns
    words = page.findall(".//pdf:word", edition.NS)
    left = min(float(word.get("xMin")) for word in words)
    text = ""
    for index in range(columns):
        edge = left + index * (width + gutter)
        band = sorted(
            (word for word in words if edge - 2 <= float(word.get("xMin")) < edge + width),
            key=lambda word: (float(word.get("yMax")), float(word.get("xMin"))),
        )
        rows = []
        for word in band:
            foot = float(word.get("yMax"))
            if not rows or foot - rows[-1][0] > 4:
                rows.append([foot, [word]])
            else:
                rows[-1][1].append(word)
        for _, row in rows:
            text += "".join(
                word.text or "" for word in sorted(row, key=lambda word: float(word.get("xMin")))
            )
    return text.replace(" ", "")


class PrivatePaths(unittest.TestCase):
    def test_each_host_root_is_a_private_path(self):
        written = [rb"/Users/a/x", rb"/home/a/x", rb"/private/tmp/x", rb"C:\Users\a\x"]
        self.assertEqual([bool(PRIVATE_PATH.search(path)) for path in written], [True] * 4)


class PublicationInputs(edition.Edition):
    def test_identity_and_native_content(self):
        metadata = self.fact("identity")
        self.assertRegex(metadata["date"], r"^\d{4}-\d{2}-\d{2}$")
        for selector in ("heading", "raw", "table", "figure"):
            self.assertGreater(self.fact(f"count {selector}"), 0)

    def test_built_pdf_identity_matches_visible_attribution(self):
        identity = self.fact("identity")
        xmp = ET.fromstring(self.read("metadata"))
        namespaces = {
            "dc": "http://purl.org/dc/elements/1.1/",
            "rdf": "http://www.w3.org/1999/02/22-rdf-syntax-ns#",
        }
        title = xmp.find(".//dc:title/rdf:Alt/rdf:li", namespaces)
        author = xmp.find(".//dc:creator/rdf:Seq/rdf:li", namespaces)
        language = xmp.find(".//dc:language/rdf:Bag/rdf:li", namespaces)
        description = xmp.find(".//dc:description/rdf:Alt/rdf:li", namespaces)
        created = xmp.find(".//{http://ns.adobe.com/xap/1.0/}CreateDate")
        modified = xmp.find(".//{http://ns.adobe.com/xap/1.0/}ModifyDate")
        keywords = xmp.find(".//{http://ns.adobe.com/pdf/1.3/}Keywords")
        self.assertEqual(title.text, identity["title"]["text"])
        self.assertEqual(author.text, identity["author"][0])
        self.assertEqual(language.text, edition.declared()["language"])
        self.assertEqual(description.text, identity["description"]["text"])
        self.assertEqual(keywords.text, ", ".join(identity["keywords"]))
        for value in (created, modified):
            self.assertEqual(value.text, identity["date"] + "T00:00:00Z")
        info = self.read("info")
        fields = dict(line.split(":", 1) for line in info.splitlines() if ":" in line)
        shown = {"Title": title, "Author": author, "Subject": description, "Keywords": keywords}
        for key, element in {**shown, "CreationDate": created, "ModDate": modified}.items():
            self.assertEqual(fields[key].strip(), element.text)
        pages, ceiling = int(fields["Pages"]), edition.declared()["page ceiling"]
        self.assertLessEqual(pages, ceiling, "pages over the ceiling the layout declares")
        cover = self.read("cover")
        self.assertIn(identity["title"]["text"], cover)
        self.assertIn(identity["author"][0], cover)
        version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
        self.assertEqual(identity["version"], version)
        self.assertIn(version, cover)
        # The cover names the edition the build is: a release shows its tag's date, a draft its
        # commit and no date.
        self.assertIn(identity["edition"], re.sub(r"\s+", " ", cover))
        date_parts = [
            str(int(part)) + unit
            for part, unit in zip(identity["date"].split("-"), "年月日", strict=True)
        ]
        shown = [part in re.sub(r"\s+", "", cover) for part in date_parts]
        self.assertEqual(shown, [identity["release"]] * 3)

    def test_the_edition_is_a_draft_unless_built_at_its_tag(self):
        # Only the release inputs name the version's edition and date; a draft names its commit.
        expression = (
            'import "/book/metadata.typ": book-edition, book-date; '
            "(book-edition, book-date != none)"
        )
        version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
        release = ("--input", "edition=release", "--input", "date=2026-01-02")
        draft = (
            "--input",
            "edition=draft",
            "--input",
            "released=true",
            "--input",
            "commit=abc1234",
            "--input",
            "changed=true",
            "--input",
            "date=2026-01-02",
        )
        self.assertEqual(
            edition.evaluate(expression, release, None), [f"{version} 版 · 2026 年 1 月 2 日", True]
        )
        self.assertEqual(
            edition.evaluate(expression, draft, None),
            [f"{version} 之后的草稿 · 提交 abc1234，另有未提交的改动", True],
        )
        self.assertEqual(edition.evaluate(expression, (), None)[0], f"{version} 草稿")

    def test_compile_has_no_warnings(self):
        # A warning names what the PDF would hide: an unknown font or a dropped reference.
        self.assertEqual(self.edition.warnings.strip(), "")

    def test_every_package_read_is_in_the_supply(self):
        # A package that a declared package imports is read too; a runner that holds only the
        # supply would fetch it during the compile.
        listed = set(manifests.checksums(ROOT / "publication/supply/typst-packages.sha256"))
        # The compile lists a file under the root relative to it and any other file in full.
        read = set()
        for path in self.edition.inputs:
            full = (ROOT / path).resolve()
            read |= {
                full.relative_to(folder).as_posix()
                for folder in edition.package_folders()
                if full.is_relative_to(folder)
            }
        self.assertTrue(read, "the compile read no Typst package")
        self.assertEqual(sorted(read - listed), [])

    def test_embedded_fonts_are_the_declared_ones(self):
        # The layout declares the publication's faces once; the PDF embeds no other. A face's
        # PostScript name holds its family's name once case, spaces and punctuation are dropped.
        def letters(name):
            return re.sub(r"[^a-z]", "", name.lower())

        families = [letters(name) for name in edition.declared()["declared faces"]]
        rows = [line for line in self.read("fonts").splitlines()[2:] if line.strip()]
        self.assertTrue(rows, "no embedded font is listed")
        self.assertEqual([row for row in rows if row.split()[-5] != "yes"], [])
        embedded = {row.split()[0].split("+")[-1] for row in rows}
        stray = sorted(name for name in embedded if letters(name.split("-")[0]) not in families)
        self.assertEqual(stray, [])

    def test_declared_diagrams_resolve(self):
        # Every diagram in `diagrams/` is drawn once, by a figure with an alternative text.
        sources = {path.stem for path in (ROOT / "diagrams").glob("*.typ")}
        figures = self.fact("figures")
        drawn = [item["source"] for item in figures]
        self.assertEqual(len(drawn), len(set(drawn)))
        self.assertEqual(set(drawn), sources)
        for item in figures:
            self.assertTrue(item["alt"], item["source"])

    def test_sources_and_limits_are_stated_once_in_the_back_matter(self):
        back = self.fact("case records page")
        for label in BACK_MATTER_SECTIONS:
            with self.subTest(label=label):
                found = self.fact(f"section {label}")
                self.assertEqual(len(found), 1)
                self.assertEqual(found[0]["level"], 2)
                self.assertGreaterEqual(found[0]["page"], back)

    def test_portable_publication_inputs(self):
        # Bytes, not text: a figure or a font is an input like any other, and a decode error
        # would report an encoding where the rule asks about a host path. The inputs are the
        # tracked files under these folders; an ignored cache is no input.
        roots = ("book/", "publication/", "diagrams/", "exercises/")
        for name in sorted(edition.tracked()):
            if name.startswith(roots):
                self.assertNotRegex((ROOT / name).read_bytes(), PRIVATE_PATH, name)

    def test_chapters_follow_the_declared_parts(self):
        # The parts in `book/manuscript.typ` give the reading order, and the order the numbers
        # (`chapter` in publication/layout/style.typ). Numbered chapters run from 01 without a gap;
        # each part keeps its chapters together; a practice closes its part, the practices numbered
        # in order; the appendices run from A.
        marks = self.fact("chapter marks")
        chapters = [mark["chapter"] for mark in marks]
        numbered = [chapter for chapter in chapters if chapter.isdigit()]
        self.assertEqual(numbered, [f"{n:02d}" for n in range(1, len(numbered) + 1)])
        parts = [mark["part"] for mark in marks]
        runs = [part for index, part in enumerate(parts) if index == 0 or parts[index - 1] != part]
        self.assertEqual(len(runs), len(set(runs)), "a part's chapters stand apart")
        practices = [chapter for chapter in chapters if chapter.startswith("练")]
        self.assertEqual(
            practices, ["练" + digit for digit in "一二三四五六七八九"[: len(practices)]]
        )
        for practice in practices:
            index = chapters.index(practice)
            self.assertTrue(
                index + 1 == len(chapters) or parts[index + 1] != parts[index], practice
            )
        appendices = [chapter for chapter in chapters if chapter.isascii() and chapter.isalpha()]
        self.assertEqual(appendices, [chr(ord("A") + n) for n in range(len(appendices))])

    def test_each_numbered_part_opens_on_its_title_page(self):
        # A numbered part opens on a page of its own, the page before its first chapter, with no
        # chapter opening on it; the unnumbered group has no such page.
        marks = self.fact("chapter marks")
        listed = self.fact("part openings")
        names = [opening["name"] for opening in listed]
        self.assertEqual(len(names), len(set(names)), "a part opens on two title pages")
        openings = {opening["name"]: opening for opening in listed}
        chapter_pages = {mark["page"] for mark in marks}
        first = {}
        for mark in marks:
            first.setdefault(mark["part"], mark)
        numbered = [name for name, mark in first.items() if mark["numbered"]]
        self.assertEqual(sorted(openings), sorted(numbered), "the parts with a title page")
        for name in numbered:
            opening, mark = openings[name], first[name]
            with self.subTest(part=name):
                self.assertEqual(
                    opening["page"], mark["page"] - 1, "not the page before its first chapter"
                )
                self.assertEqual(
                    [page for page in chapter_pages if page == opening["page"]],
                    [],
                    "the chapters that open on the title page",
                )
                # The page below its running head, which names the part too.
                bound = edition.declared()["top margin"]
                printed = "".join(
                    word.text or ""
                    for line in self.pages()[opening["page"] - 1].findall(".//pdf:line", edition.NS)
                    if float(line.get("yMax")) >= bound
                    for word in line.findall("pdf:word", edition.NS)
                ).replace(" ", "")
                self.assertIn(f"第{opening['number']}部", printed)
                self.assertIn(opening["name"].replace(" ", ""), printed)

    def test_checklists_are_numbered_in_reading_order(self):
        # Every card is a 做法清单 with its number, the numbers run 1, 2, 3… in reading order,
        # and no two cards share a name.
        checklists = self.fact("checklists")
        self.assertTrue(checklists)
        numbered = [checklist["name"] for checklist in checklists]
        self.assertCountEqual(self.fact("card names"), numbered, "cards and their numbers differ")
        # The number a card prints, read from the page in reading order.
        printed = [
            int(number)
            for page in self.pages()
            for number in re.findall(
                r"做法清单(\d+)：", "".join(visual_lines(page)).replace(" ", "")
            )
        ]
        self.assertEqual(len(printed), len(checklists), "printed numbers against the cards")
        for place, (checklist, number) in enumerate(zip(checklists, printed, strict=False), 1):
            with self.subTest(card=checklist["name"], page=checklist["page"]):
                self.assertEqual(number, place)
        shared = sorted({name for name in numbered if numbered.count(name) > 1})
        self.assertEqual(shared, [], "cards that share a name")

    def test_practice_groups_declare_their_plan_before_the_first_question(self):
        # Each practice chapter declares its time and its completion mark once, before its first
        # question; its goal is the chapter's lead. A new practice chapter is held to the same.
        key = operator.itemgetter("page", "y")
        marks = sorted(self.fact("chapter marks"), key=key)
        plans = self.fact("practice plans")
        questions = self.fact("questions")
        for index, mark in enumerate(marks):
            if not mark["chapter"].startswith("练"):
                continue
            start = key(mark)
            end = key(marks[index + 1]) if index + 1 < len(marks) else (float("inf"), 0)
            inside = [plan for plan in plans if start <= key(plan["place"]) < end]
            asked = [key(question) for question in questions if start <= key(question) < end]
            with self.subTest(group=mark["chapter"]):
                self.assertEqual(len(inside), 1, "declares no plan, or more than one")
                plan = inside[0]
                self.assertTrue(plan["time"].strip(), "no time")
                self.assertTrue(plan["done"].strip(), "no completion mark")
                if asked:
                    self.assertLess(
                        key(plan["place"]), min(asked), "the plan stands after a question"
                    )

    def test_contents_lists_every_chapter_and_section_in_reading_order(self):
        # The contents may run over several pages; it ends where the first chapter opens. In reading
        # order it holds the preface's opener, then each chapter's entry followed by the entries of
        # its level-2 sections; each entry links to the page it names.
        contents_page = self.fact("contents page")
        marks = self.fact("chapter marks")
        sections = self.fact("sections")
        first_chapter = next(m["page"] for m in marks if m["chapter"] == "01")
        targets = [
            item["target"]
            for item in self.fact("internal links")
            if contents_page <= item["page"] < first_chapter
        ]
        expected = [self.fact("openers")[0]]
        for index, mark in enumerate(marks):
            end = marks[index + 1]["page"] if index + 1 < len(marks) else None
            expected.append(mark["page"])
            expected += [
                section["page"]
                for section in sections
                if section["page"] >= mark["page"] and (end is None or section["page"] < end)
            ]
        self.assertEqual(len(targets), len(self.fact("chapters")) + 1 + len(sections))
        self.assertEqual(targets, expected)
        # Each part's row prints the page of its title page, and each section's entry prints the
        # heading's text and its page.
        declared = edition.declared()
        pages = self.pages()[contents_page - 1 : first_chapter - 1]
        text = "".join(
            contents_text(
                page,
                declared["contents columns"],
                declared["text width"],
                declared["contents gutter"],
            )
            for page in pages
        )
        for opening in self.fact("part openings"):
            row = f"第{opening['number']}部{opening['name']}{opening['page']}"
            self.assertIn(row, text, opening)
        for section in sections:
            self.assertIn(f"{section['text']}{section['page']}".replace(" ", ""), text, section)

    def test_running_heads_name_each_page_s_chapter(self):
        # From the first part's title page on, a page's head holds the book's title and the label
        # and title of the last chapter, practice, appendix or closing section that opens on or
        # before it; after that opening's page it adds the section that runs on the page, the last
        # level-2 heading on or before the page that starts after the opening page; a part's title
        # page heads with the part instead, and the colophon's page carries no head.
        marks = self.fact("chapter marks")
        sections = self.fact("sections")
        self.assertTrue(marks)
        parts = {opening["page"]: opening for opening in self.fact("part openings")}
        colophon = self.fact("colophon page")
        title = self.fact("identity")["title"]["text"]
        bound = edition.declared()["top margin"]
        for number, page in enumerate(self.pages(), 1):
            opened = [mark for mark in marks if mark["page"] <= number]
            if number < min(parts):
                continue
            words = sorted(
                (
                    word
                    for line in page.findall(".//pdf:line", edition.NS)
                    if float(line.get("yMax")) < bound
                    for word in line.findall("pdf:word", edition.NS)
                ),
                key=lambda word: float(word.get("xMin")),
            )
            # pdftotext lists the words in drawing order: a chapter's number before the book's
            # title.
            head = "".join(word.text or "" for word in words)
            if number == colophon:
                # The colophon stands under no chapter, so its head carries the book's title alone.
                self.assertEqual(head, title, f"page {number}")
                continue
            if number in parts:
                pieces = (title, parts[number]["number"], parts[number]["name"])
            else:
                running = [
                    section["text"].replace(" ", "")
                    for section in sections
                    if opened[-1]["page"] < section["page"] <= number
                ]
                tail = "·" + running[-1] if running else ""
                pieces = (title, opened[-1]["chapter"], opened[-1]["title"].replace(" ", ""), tail)
            rest = head
            for piece in pieces:
                with self.subTest(page=number, part=piece):
                    self.assertTrue(rest.startswith(piece), f"page {number}: {rest!r}")
                rest = rest[len(piece) :] if rest.startswith(piece) else rest
            self.assertEqual(rest, "", f"page {number}")

    def test_tables_stand_under_their_numbers_and_titles(self):
        # Tables are numbered in reading order; each one's number and title stand over it on the
        # page where it starts, and a later page of a table that continues stands under 表 N（续）.
        tables = self.fact("table titles")
        self.assertEqual(len(tables), self.fact("count table"))
        heads_of_tables = [table["cells"][: table["columns"]] for table in self.fact("tables")]
        pages = [visual_lines(page) for page in self.pages()]
        for number, table in enumerate(tables, 1):
            with self.subTest(table=number):
                self.assertTrue(table["title"].strip())
                heading = f"表{number}{table['title'].replace(' ', '')}"
                self.assertIn(heading, pages[table["page"] - 1])
        # A continued page of table N stands after N starts and no later than N + 1 starts;
        # a page before N + 1 starts on which N's whole head row stands again is such a page.
        for page, lines in enumerate(pages, 1):
            joined = "".join(lines).replace(" ", "")
            for number in re.findall(r"表(\d+)（续）", joined):
                n = int(number)
                with self.subTest(page=page, table=n):
                    self.assertLess(tables[n - 1]["page"], page)
                    if n < len(tables):
                        self.assertLessEqual(page, tables[n]["page"])
            rows = [line.replace(" ", "") for line in lines]
            for n, heads in enumerate(heads_of_tables, 1):
                after = tables[n]["page"] if n < len(tables) else len(pages) + 1
                head_row = "".join(heads).replace(" ", "")
                if tables[n - 1]["page"] < page < after and head_row in rows:
                    with self.subTest(page=page, table=n):
                        self.assertIn(f"表{n}（续）", joined, "a repeated head row has no label")

    def test_index_lists_each_entry_with_the_pages_of_its_marks(self):
        # Each entry of the index, and each entry under another, stands in a column of the index
        # followed by the printed pages of its marks; an entry whose marks all stand under it prints
        # no page. The index fills the text block in its declared columns, so a piece joins the
        # column it stands in, and an entry wider than its column runs on to the next line of the
        # same column, with its pages after it there.
        index = self.fact("index")
        colophon = self.fact("colophon page")
        declared = edition.declared()
        listed = [
            entry
            for page in self.pages()[index["page"] - 1 : colophon - 1]
            for entry in index_entries(
                page, declared["index columns"], declared["text width"], declared["index gutter"]
            )
        ]
        keys = index["keys"]
        tops = sorted((n for n in keys if "/" not in n), key=keys.__getitem__)
        expected = []
        for top in tops:
            subs = sorted((n for n in keys if n.startswith(top + "/")), key=keys.__getitem__)
            expected += [top, *subs]
        wanted_entries = []
        for name in expected:
            entry, _, sub = name.partition("/")
            marks = [m for m in index["marks"] if m["entry"] == entry and (m["sub"] or "") == sub]
            pages = "，".join(str(page) for page in sorted({m["page"] for m in marks}))
            wanted_entries.append((sub or entry).replace(" ", "") + pages)
        # The index page also prints its running head, title, letter heads and folio; the
        # entries are the pieces that read as a declared entry with its pages.
        wanted = set(wanted_entries)
        printed = [entry.replace(" ", "") for entry in listed]
        self.assertEqual([entry for entry in printed if entry in wanted], wanted_entries)

    def test_practice_chapters_name_their_exercise_cases(self):
        marks = sorted(self.fact("chapter marks"), key=lambda m: (m["page"], m["y"]))
        raws = self.fact("raws")
        intervals = []
        for mark in marks:
            if not mark["chapter"].startswith("练"):
                continue
            following = marks[marks.index(mark) + 1 :]
            end = following[0]["page"] if following else float("inf")
            intervals.append(
                " ".join(item["text"] for item in raws if mark["page"] <= item["page"] < end)
            )
        self.assertTrue(intervals, "no practice chapter")
        # The cases the practice chapters name are exactly the case directories.
        named = {case for text in intervals for case in re.findall(r"cases/([a-z0-9-]+)/", text)}
        cases = {case.name for case in (ROOT / "exercises/cases").iterdir() if case.is_dir()}
        self.assertEqual(named, cases)

    def test_each_chapter_opener_can_return_to_contents(self):
        openers = self.fact("openers")
        self.assertTrue(openers)
        returns = self.fact("contents returns")
        for page in openers:
            with self.subTest(page=page):
                self.assertIn(page, returns)


if __name__ == "__main__":
    unittest.main()
