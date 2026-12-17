"""The proof profile's gate list against the gates it declares.

A gate the profile declares but does not list never runs, and a gate it lists but does not declare
cannot run; the list, the declarations and the code-correctness map must name the same gates.
"""

import tomllib
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class ProofProfile(unittest.TestCase):
    def setUp(self):
        with (ROOT / ".ethos/profile.toml").open("rb") as profile:
            self.proof = tomllib.load(profile)["proof"]

    def test_every_listed_gate_is_declared_once_and_every_declared_gate_is_listed(self):
        declared = [gate["id"] for gate in self.proof["gates"]]
        self.assertEqual(len(declared), len(set(declared)), f"duplicate gate ids: {declared}")
        self.assertEqual(set(declared), set(self.proof["code_correctness_gates"]))

    def test_the_code_correctness_map_names_declared_gates(self):
        declared = {gate["id"] for gate in self.proof["gates"]}
        self.assertLessEqual(set(self.proof["code_correctness_map"].values()), declared)
