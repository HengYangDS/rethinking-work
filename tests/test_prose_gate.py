"""Hold the prose gate's declared allowances to the prose it reads.

A rule of the `book` Vale style names the forms the book does not use. Where the prose uses a word
that holds such a form, the rule lists that word under `exceptions`, and Vale passes a match only
when it equals a listed word, so each listed word must be spanned by one of the rule's patterns and
used in the prose. Vale reads Typst as Markdown, where a fence line with text after its backticks
opens a new fence and hides the prose up to the next one; each fence line of the Typst sources has a
shape that the block skip in vale.ini covers. Read from the sources; no build is needed.
"""

import configparser
import fnmatch
import json
import re
import unittest

from edition import ROOT, tracked

STYLE = ROOT / ".config/checks/vale/styles/book"
CONFIG = ROOT / ".config/checks/vale/vale.ini"
# A bare fence, and the opening and closing lines of a pack command, which the block skip covers.
FENCE_SHAPES = {"```", "#pack-code(```", "```)"}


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
    """The tracked files the prose gate reads: under its recipe's paths, in vale.ini's sections."""
    recipe = (ROOT / "publication/justfile").read_text(encoding="utf-8")
    block = recipe.split("\nprose-check:\n", 1)[1].split("\n\n", 1)[0]
    # The recipe's run over the prose is the line that names directories.
    run = next(line for line in block.splitlines() if line.endswith("/"))
    roots = run.split("vale.ini ", 1)[1].split()
    config = configparser.ConfigParser(interpolation=None)
    config.read(CONFIG, encoding="utf-8")
    globs = [name for name in config.sections() if "BasedOnStyles" in config[name]]
    return sorted(
        path
        for path in tracked()
        if any(path.startswith(root) for root in roots)
        and any(fnmatch.fnmatch(path, glob) for glob in globs)
    )


class Allowances(unittest.TestCase):
    def test_every_listed_word_is_spanned_by_its_rule_and_used_in_the_prose(self):
        prose = "\n".join((ROOT / path).read_text(encoding="utf-8") for path in gate_files())
        for path in sorted(STYLE.glob("*.yml")):
            rule = sections(path)
            listed = set(items(rule, "exceptions"))
            with self.subTest(rule=path.name):
                spanned = {
                    word
                    for word in listed
                    if any(re.fullmatch(pattern, word) for pattern in patterns(rule))
                }
                self.assertEqual({word for word in spanned if word in prose}, listed)

    def test_every_fence_line_has_a_shape_the_block_skip_covers(self):
        shapes = {}
        for path in gate_files():
            if path.endswith(".typ"):
                lines = (ROOT / path).read_text(encoding="utf-8").splitlines()
                for number, line in enumerate(lines, 1):
                    if "```" in line:
                        shape = re.sub(r"```[a-z]*", "```", line.strip())
                        shapes.setdefault(shape, f"{path}:{number}")
        self.assertLessEqual(set(shapes), FENCE_SHAPES, shapes)


if __name__ == "__main__":
    unittest.main()
