"""Hold the repository Skills' activation record to the files it names.

activation.toml routes each Skill by path and names what it is read with; a glob that matches
no file, or a path that no file holds, leaves an edit unrouted or a pre-read missing.
"""

import tomllib
import unittest

from edition import ROOT


class Activation(unittest.TestCase):
    def setUp(self):
        with (ROOT / ".agents/skills/activation.toml").open("rb") as record:
            self.skills = tomllib.load(record)["skill"]

    def test_every_declared_path_exists(self):
        missing = []
        for skill in self.skills:
            for key in ("path", "package_manifest"):
                if not (ROOT / skill[key]).is_file():
                    missing.append(f"{skill['id']}: {key} {skill[key]}")
            for path in skill["pre_reads"]:
                if not (ROOT / path).is_file():
                    missing.append(f"{skill['id']}: pre-read {path}")
        self.assertFalse(
            missing, "paths the activation record names that do not exist:\n" + "\n".join(missing)
        )

    def test_every_path_glob_matches_a_file(self):
        dead = []
        for skill in self.skills:
            for pattern in skill["path_globs"]:
                if not any(path.is_file() for path in ROOT.glob(pattern)):
                    dead.append(f"{skill['id']}: {pattern}")
        self.assertFalse(dead, "path globs that match no file:\n" + "\n".join(dead))


if __name__ == "__main__":
    unittest.main()
