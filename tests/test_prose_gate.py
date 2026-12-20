"""Hold the prose gate's declared allowances to the prose it reads.

A rule of the `book` Vale style names the forms the book does not use. Where the prose uses a word
that holds such a form, the rule lists that word under `exceptions`, and Vale passes a match only
when it equals a listed word, so each listed word must be a whole match of one of the rule's
patterns in the prose. Vale reads Typst as Markdown, where a fence line with text after its
backticks opens a new fence and hides the prose up to the next one; each raw block of the Typst
sources is either a plain Markdown fence or a block that a BlockIgnores pattern in vale.ini covers.
The governed files and the block patterns are read from vale.ini alone. Read from the sources; no
build is needed.
"""

import configparser
import json
import re
import unittest

from edition import ROOT, tracked

STYLE = ROOT / ".config/checks/vale/styles/book"
CONFIG = ROOT / ".config/checks/vale/vale.ini"
# `vale test` lints its inline cases as this virtual file; no repository file has the name.
VIRTUAL = "stdin.typ"


def config():
    parsed = configparser.ConfigParser(interpolation=None)
    parsed.read(CONFIG, encoding="utf-8")
    return parsed


def matches(path, glob):
    """Vale's glob: `*` stays within one directory and `**` spans any number of them."""
    pattern = re.escape(glob).replace(r"\*\*/", "(?:.*/)?").replace(r"\*", "[^/]*")
    return re.fullmatch(pattern, path) is not None


def block_ignores():
    """The block patterns vale.ini sets for Typst sources, as Vale splits the value at commas."""
    parsed = config()
    values = [
        parsed[name]["BlockIgnores"]
        for name in parsed.sections()
        if "BlockIgnores" in parsed[name] and name.endswith(".typ")
    ]
    return [pattern.strip() for value in values for pattern in value.split(",") if pattern.strip()]


def sections(path):
    """The rule's top-level keys, each with the lines indented under it."""
    found, key = {}, None
    for line in path.read_text(encoding="utf-8").splitlines():
        if line and not line[0].isspace() and not line.startswith("#"):
            key = line.split(":", 1)[0]
            found[key] = []
        elif key and line.strip():
            found[key].append(line.strip())
    return found


def items(rule, key):
    """The scalars of a list key, unquoted as YAML writes them in these rules."""
    found = []
    for line in rule.get(key, []):
        value = line.removeprefix("- ")
        if value.startswith('"'):
            value = json.loads(value)
        elif value.startswith("'"):
            value = value[1:-1].replace("''", "'")
        found.append(value)
    return found


def patterns(rule):
    """The patterns a rule matches: its tokens, or the keys of its swap table."""
    return items(rule, "tokens") + [line.split(": ", 1)[0] for line in rule.get("swap", [])]


def gate_files():
    """The tracked files the prose gate reads: those that match a vale.ini section with a style."""
    parsed = config()
    globs = [
        name for name in parsed.sections() if "BasedOnStyles" in parsed[name] and name != VIRTUAL
    ]
    return sorted(path for path in tracked() if any(matches(path, glob) for glob in globs))


class Allowances(unittest.TestCase):
    def test_every_listed_word_is_a_match_of_its_rule_in_the_prose(self):
        # shortcut: a word found only inside a quotation or a code block, which Vale skips, counts
        # as used; strip those blocks first if a listed word comes to stand only there.
        prose = "\n".join((ROOT / path).read_text(encoding="utf-8") for path in gate_files())
        for path in sorted(STYLE.glob("*.yml")):
            rule = sections(path)
            listed = set(items(rule, "exceptions"))
            if not listed:
                continue
            # Python's re reads these rules' patterns; `\p{Han}` and the like are regexp2's only.
            found = {
                match.group() for pattern in patterns(rule) for match in re.finditer(pattern, prose)
            }
            with self.subTest(rule=path.name):
                self.assertEqual(listed & found, listed)

    def test_every_raw_block_is_a_fence_or_is_blanked_by_the_config(self):
        patterns = [re.compile(pattern) for pattern in block_ignores()]
        self.assertTrue(patterns, "vale.ini sets no block ignore for Typst sources")
        uncovered = {}
        for path in gate_files():
            if not path.endswith(".typ"):
                continue
            lines = (ROOT / path).read_text(encoding="utf-8").splitlines()
            fences = [
                (number, line.strip()) for number, line in enumerate(lines, 1) if "```" in line
            ]
            # The fences in turn open and close a block; an odd last one closes none.
            closings = list(fences[1::2])
            closings += [None] * (len(fences[0::2]) - len(closings))
            for (number, opening), closing in zip(fences[0::2], closings, strict=True):
                if closing is None:
                    uncovered[f"{path}:{number}"] = opening
                elif re.fullmatch(r"```[a-z]*", opening) and closing[1] == "```":
                    continue
                elif not any(
                    pattern.search("\n".join(lines[number - 1 : closing[0]]))
                    for pattern in patterns
                ):
                    uncovered[f"{path}:{number}"] = opening
        self.assertEqual(uncovered, {})


if __name__ == "__main__":
    unittest.main()
