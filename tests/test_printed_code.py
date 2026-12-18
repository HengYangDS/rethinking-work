"""Check the code the book prints: a reader can paste each command whole, and the printed hook
and skill are the companion files and work."""

import json
import os
import re
import subprocess
import tempfile
import unittest
from pathlib import Path

import edition
from edition import QUIET, ROOT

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
        index, previous, opener = 0, " ", None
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
            elif char == "<" and line[index + 1 : index + 2] == "<" and quote is None:
                opener = index
                index += 1
            previous = char
            index += 1
        until = None
        if opener is not None and quote is None:
            match = re.match(r"<<-?\s*(['\"]?)(\w+)\1", line[opener:])
            until = match.group(2) if match else None
    return found


class BareCommentLines(unittest.TestCase):
    def test_a_quoted_here_document_opens_nothing(self):
        self.assertEqual(bare_comment_lines("echo '<<EOF'\necho hello # note"), [2])
        self.assertEqual(bare_comment_lines("cat <<'EOF'\necho hello # text\nEOF\necho x # y"), [4])


class PrintedCode(edition.Edition):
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
            for number, line in enumerate(lines):
                following = lines[number + 1] if number + 1 < len(lines) else ""
                if line.rstrip().endswith(" &") and not following.startswith("sleep "):
                    unwaited.append(item["page"])
        self.assertEqual(commented, {}, "pages with a `#` word in a command, by line of the block")
        self.assertEqual(unwaited, [], "pages where a background start is not followed by a wait")
        # Each registration is matched by a later removal in the same chapter, in reading order.
        starts = sorted(mark["page"] for mark in self.fact("chapter marks"))
        commands = {index for index, _ in blocks}
        open_jobs, registered = {}, 0
        for index, item in enumerate(raws):
            chapter = sum(1 for page in starts if page <= item["page"])
            pending = open_jobs.setdefault(chapter, [])
            found = re.finditer(r"hermes cron (create|remove)", item["text"])
            for verb in (match.group(1) for match in found):
                if verb == "create" and index in commands:
                    pending.append(item["page"])
                    registered += 1
                elif verb == "remove" and pending:
                    pending.pop(0)
        self.assertTrue(registered)
        kept = [page for pending in open_jobs.values() for page in pending]
        self.assertEqual(kept, [], "pages that register a scheduled job which nothing removes")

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


if __name__ == "__main__":
    unittest.main()
