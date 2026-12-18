"""Hold the tests' Python to the standard library, and the manifests to one Python line.

Under the proof the tests run in the locked test environment, where the test packages can be
imported. Readers run the exercise contracts with a plain Python. A module that only the locked
environment provides would pass the proof and fail for the reader, so the imports are read here.

The Python line is declared in .config/mise/config.toml; pyproject.toml's requires-python and
.config/checks/ruff/ruff.toml's target-version repeat it and are held to it here.
"""

import ast
import sys
import tomllib
import unittest

from edition import ROOT

# The repository's own Python that the tests and the files under it import by its package path,
# from the root that pytest puts on their import path; it is held here as they are.
OWN = ROOT / "publication"
# The tests, the exercise cases they run in subprocesses, and that Python. Templates are run by
# readers with tools they install for the purpose; the tests run only the model ruler among them.
TREES = (ROOT / "tests", ROOT / "exercises/cases", OWN)
RUN_BY_TESTS = (ROOT / "exercises/templates/eval/model_ruler.py",)


def imported_modules(path):
    """Return the top-level module of each absolute import in one source file."""
    tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                yield alias.name.partition(".")[0]
        elif isinstance(node, ast.ImportFrom) and node.level == 0 and node.module:
            yield node.module.partition(".")[0]


def modules_in(folder):
    """Return the modules importable from a folder that is an import root."""
    return {
        entry.stem if entry.suffix == ".py" else entry.name
        for entry in folder.iterdir()
        if entry.suffix == ".py" or entry.is_dir()
    }


class StandardLibraryOnly(unittest.TestCase):
    def test_tests_and_exercise_cases_import_only_the_standard_library(self):
        outside = []
        for tree in TREES:
            sources = sorted(tree.rglob("*.py"))
            self.assertTrue(sources, tree)
            for path in sources:
                # The tests and publication's own files import it by its package path; a reader
                # runs the cases without the root.
                beside = modules_in(path.parent) | (
                    {OWN.name} if tree in (ROOT / "tests", OWN) else set()
                )
                for module in imported_modules(path):
                    if module not in sys.stdlib_module_names and module not in beside:
                        outside.append(f"{path.relative_to(ROOT)}: {module}")
        for path in RUN_BY_TESTS:
            beside = modules_in(path.parent)
            for module in imported_modules(path):
                if module not in sys.stdlib_module_names and module not in beside:
                    outside.append(f"{path.relative_to(ROOT)}: {module}")
        self.assertFalse(outside, "imports outside the standard library:\n" + "\n".join(outside))


class OnePythonLine(unittest.TestCase):
    def test_the_python_manifests_name_one_line(self):
        line = tomllib.loads((ROOT / ".config/mise/config.toml").read_text(encoding="utf-8"))[
            "tools"
        ]["python"]
        major, minor = line.split(".")
        project = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
        self.assertEqual(
            project["project"]["requires-python"], f">={line},<{major}.{int(minor) + 1}"
        )
        ruff = tomllib.loads((ROOT / ".config/checks/ruff/ruff.toml").read_text(encoding="utf-8"))
        self.assertEqual(ruff["target-version"], f"py{major}{minor}")


if __name__ == "__main__":
    unittest.main()
