"""Hold the prose gate's declared allowances to the prose it reads.

A rule of the `book` Vale style names the forms the book does not use. Where the prose uses a word
that holds such a form, the rule lists that word under `exceptions`, and Vale passes a match only
when it equals a listed word, so each listed word must be a whole match of one of the rule's
patterns in the prose. Vale reads Typst as Markdown, where a fence line with text after its
backticks opens a new fence and hides the prose up to the next one; each raw block of the Typst
sources opens and closes in a form that the block skip in vale.ini covers. Read from the sources;
no build is needed.
"""

import configparser
import fnmatch
import json
import re
import unittest

from edition import ROOT, tracked

STYLE = ROOT / ".config/checks/vale/styles/book"
CONFIG = ROOT / ".config/checks/vale/vale.ini"
# A raw block, and a pack command's raw block, which the block skip covers: each as its opening and
# its closing fence line, the language name left out.
BLOCKS = {("```", "```"), ("#pack-code(```", "```)")}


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

    def test_every_raw_block_has_a_form_the_block_skip_covers(self):
        forms = {}
        for path in gate_files():
            if path.endswith(".typ"):
                lines = (ROOT / path).read_text(encoding="utf-8").splitlines()
                fences = [
                    (number, re.sub(r"```[a-z]*", "```", line.strip()))
                    for number, line in enumerate(lines, 1)
                    if "```" in line
                ]
                # The fences in turn open and close a block; an odd last one closes none.
                closings = [shape for _, shape in fences[1::2]]
                closings += [None] * (len(fences[0::2]) - len(closings))
                for (number, opening), closing in zip(fences[0::2], closings, strict=True):
                    forms.setdefault((opening, closing), f"{path}:{number}")
        self.assertLessEqual(set(forms), BLOCKS, forms)


if __name__ == "__main__":
    unittest.main()
