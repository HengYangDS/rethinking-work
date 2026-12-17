"""Check the publication's declared inputs and identity through the native Typst reader."""

import itertools
import json
import operator
import os
import re
import subprocess
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

import edition
from edition import BACK_MATTER_SECTIONS, QUIET, ROOT

# The book prints a command as a `sh` block and an output as an untagged one; a block in any of the
# other languages shows a file's content (a `sh` block that begins with `#!` is a script's text). A
# block in a language outside these fails a check until it is placed in one.
COMMAND_LANGUAGE = "sh"
FILE_LANGUAGES = {"json", "md", "python", "sql", "yaml"}


def bare_comment_lines(script):
    """Lines of a shell text with a word beginning with `#` outside quotes and here-documents."""
    found, quote, until = [], None, None
    for number, line in enumerate(script.split("\n"), 1):
        if until is not None:
            until = None if line.strip() == until else until
            continue
        index, previous = 0, " "
        while index < len(line):
            char = line[index]
            if char == "\\" and quote != "'":
                index += 1
            elif quote:
                quote = None if char == quote else quote
            elif char in "'\"":
                quote = char
            elif char == "#" and previous.isspace():
                found.append(number)
                break
            previous = char
            index += 1
        document = None if quote else re.search(r"<<-?\s*['\"]?(\w+)", line)
        until = document.group(1) if document else None
    return found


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
        # A warning names what the PDF hides: a missing glyph, an unknown font, a dropped reference.
        self.assertEqual(self.edition.warnings.strip(), "")

    def test_every_package_read_is_in_the_supply(self):
        # A package that a declared package imports is read too; a runner that holds only the
        # supply would fetch it during the compile.
        supply = (ROOT / "publication/supply/typst-packages.sha256").read_text(encoding="utf-8")
        listed = {line.split()[1] for line in supply.splitlines() if line.strip()}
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
        embedded = {
            line.split()[0].split("+")[-1] for line in self.read("fonts").splitlines()[2:] if line
        }
        stray = sorted(name for name in embedded if not any(f in letters(name) for f in families))
        self.assertEqual(stray, [])

    def test_printed_code_carries_no_unfilled_token(self):
        # A printed block that names the pack's place writes `@PACK_PATH@` inside `pack-code`
        # (book/metadata.typ), which fills it; a block left outside would print the token itself.
        unfilled = [
            (item["page"], token)
            for item in self.fact("raws")
            for token in re.findall(r"@[A-Z_]+@", item["text"])
        ]
        self.assertEqual(unfilled, [])

    def test_printed_commands_work_when_pasted_whole(self):
        # A reader pastes a printed block into an interactive shell with default options. There a
        # trailing `#` is no comment (zsh hands it to the command), a request sent right after a
        # background start arrives before the process listens, and a registered scheduled job
        # runs by itself until it is removed. A block that is a script's text begins with `#!`.
        raws = self.fact("raws")
        blocks = [
            (index, item)
            for index, item in enumerate(raws)
            if item["block"]
            and item["lang"] == COMMAND_LANGUAGE
            and not item["text"].startswith("#!")
        ]
        self.assertTrue(blocks)
        # A printed command is a tagged `sh` block and an output an untagged one; every other tagged
        # block shows a file's content, so no tagged command escapes this check.
        languages = {item["lang"] for item in raws if item["block"] and item["lang"]}
        self.assertEqual(languages - {COMMAND_LANGUAGE, *FILE_LANGUAGES}, set())
        commented, unwaited = {}, []
        for _, item in blocks:
            marks = bare_comment_lines(item["text"])
            if marks:
                commented[item["page"]] = marks
            lines = item["text"].split("\n")
            for line, following in zip(lines, lines[1:], strict=False):
                if line.rstrip().endswith(" &") and not following.startswith("sleep "):
                    unwaited.append(item["page"])
        self.assertEqual(commented, {}, "pages with a `#` word in a command, by line of the block")
        self.assertEqual(unwaited, [], "pages where a background start is not followed by a wait")
        registered = [index for index, item in blocks if "hermes cron create" in item["text"]]
        self.assertTrue(registered)
        kept = [
            raws[start]["page"]
            for start, end in zip(registered, registered[1:] + [len(raws)], strict=True)
            if not any("hermes cron remove" in item["text"] for item in raws[start:end])
        ]
        self.assertEqual(kept, [], "pages that register a scheduled job which nothing removes")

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
                self.assertNotRegex(
                    (ROOT / name).read_bytes(), rb"/Users/[^/]+/|/private/tmp/", name
                )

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
        openings = {opening["name"]: opening for opening in self.fact("part openings")}
        chapter_pages = {mark["page"] for mark in marks}
        first = {}
        for mark in marks:
            first.setdefault(mark["part"], mark)
        for name, mark in first.items():
            opening = openings.pop(name, None)
            with self.subTest(part=name):
                if not mark["numbered"]:
                    self.assertIsNone(opening, "the unnumbered group opens on no title page")
                    continue
                self.assertIsNotNone(opening, "no title page")
                self.assertEqual(
                    opening["page"], mark["page"] - 1, "not the page before its first chapter"
                )
                self.assertNotIn(
                    opening["page"], chapter_pages, "a chapter opens on the title page"
                )
        self.assertEqual(openings, {}, "title pages of no part")

    def test_checklists_are_numbered_in_reading_order(self):
        # Every card is a 做法清单 with its number, the numbers run 1, 2, 3… in reading order,
        # and no two cards share a name.
        checklists = self.fact("checklists")
        self.assertTrue(checklists)
        numbered = [checklist["name"] for checklist in checklists]
        unnumbered = [name for name in self.fact("card names") if name not in numbered]
        self.assertEqual(unnumbered, [], "cards without a number")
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

    def test_contents_lists_every_chapter_in_reading_order(self):
        # The contents may run over several pages; it ends where the first chapter opens.
        chapters = self.fact("chapters")
        contents_page = self.fact("contents page")
        first_chapter = next(m["page"] for m in self.fact("chapter marks") if m["chapter"] == "01")
        targets = [
            item["target"]
            for item in self.fact("internal links")
            if contents_page <= item["page"] < first_chapter
        ]
        self.assertEqual(len(targets), len(chapters) + 1)
        self.assertEqual(targets, sorted(targets))

    def test_running_heads_name_each_page_s_chapter(self):
        # From the first chapter on, a page's head holds the book's title and the label and title of
        # the last chapter, practice, appendix or closing section that opens on or before it; a
        # part's title page heads with the part instead, and the colophon's page carries no head.
        marks = self.fact("chapter marks")
        self.assertTrue(marks)
        parts = {opening["page"]: opening for opening in self.fact("part openings")}
        colophon = self.fact("colophon page")
        title = self.fact("identity")["title"]["text"]
        bound = edition.declared()["top margin"]
        for number, page in enumerate(self.pages(), 1):
            opened = [mark for mark in marks if mark["page"] <= number]
            if not opened:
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
                pieces = (title, opened[-1]["chapter"], opened[-1]["title"].replace(" ", ""))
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
        pages = [visual_lines(page) for page in self.pages()]
        for number, table in enumerate(tables, 1):
            with self.subTest(table=number):
                self.assertTrue(table["title"].strip())
                heading = f"表{number}{table['title'].replace(' ', '')}"
                self.assertIn(heading, pages[table["page"] - 1])
        # A continued page of table N stands after N starts and no later than N + 1 starts.
        for page, lines in enumerate(pages, 1):
            for number in re.findall(r"表(\d+)（续）", "".join(lines)):
                n = int(number)
                with self.subTest(page=page, table=n):
                    self.assertLess(tables[n - 1]["page"], page)
                    if n < len(tables):
                        self.assertLessEqual(page, tables[n]["page"])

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
        for name in index["keys"]:
            entry, _, sub = name.partition("/")
            marks = [m for m in index["marks"] if m["entry"] == entry and (m["sub"] or "") == sub]
            pages = "，".join(str(page) for page in sorted({m["page"] for m in marks}))
            wanted = (sub or entry).replace(" ", "") + pages
            with self.subTest(entry=name):
                self.assertIn(wanted, listed, f"no index entry reads {wanted!r}")

    def test_practice_chapters_name_their_exercise_cases(self):
        start = self.fact("practice page")
        end = self.fact("closing page")
        named = " ".join(item["text"] for item in self.fact("raws") if start <= item["page"] < end)
        for case in sorted((ROOT / "exercises/cases").iterdir()):
            if case.is_dir():
                with self.subTest(case=case.name):
                    self.assertIn(f"cases/{case.name}/", named)

    def test_printed_hook_and_skill_match_the_pack_and_the_hook_script_runs(self):
        agent = ROOT / "exercises/cases/export-regression/agent"
        chapter = (ROOT / "book/parts/tools.typ").read_text(encoding="utf-8")
        printed = next(
            block.split("\n```")[0]
            for block in chapter.split("```json\n")[1:]
            if '"PostToolUse"' in block.split("\n```")[0]
        )
        self.assertEqual(json.loads(printed), json.loads((agent / "settings.json").read_text()))
        self.assertIn((agent / "SKILL.md").read_text(encoding="utf-8").strip(), chapter)
        script = chapter.split("<<'EOF'\n")[1].split("\nEOF\n")[0] + "\n"
        case = agent.parent
        for module, expected in (("export_fixed.py", 0), ("export_bug.py", 2)):
            with self.subTest(module=module), tempfile.TemporaryDirectory() as project:
                work = Path(project)
                (work / ".claude").mkdir()
                (work / "check.sh").write_text(script, encoding="utf-8")
                (work / "export.py").write_bytes((case / module).read_bytes())
                (work / "test_export.py").write_bytes((case / "test_export.py").read_bytes())
                env = {**os.environ, "CLAUDE_PROJECT_DIR": str(work)}
                result = subprocess.run(
                    ["sh", str(work / "check.sh")], cwd=work, env=env, **QUIET, check=False
                )
                self.assertEqual(result.returncode, expected, result.stderr)
                self.assertEqual(bool(result.stderr), bool(expected))

    def test_each_chapter_opener_can_return_to_contents(self):
        openers = self.fact("openers")
        self.assertTrue(openers)
        returns = self.fact("contents returns")
        for page in openers:
            with self.subTest(page=page):
                self.assertIn(page, returns)


if __name__ == "__main__":
    unittest.main()
