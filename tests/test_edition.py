"""How `edition.py` runs the book's build beside the first tests: its limit, its cleanup and its CPU
reading, on small commands in place of the compile and the evaluation."""

import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

import edition

BUSY = "import time\nwhile time.process_time() < 0.2: pass\nprint('done')"


class BesideTheTests(unittest.TestCase):
    def launch(self, commands, limit):
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        begun = edition.launch(commands, Path(scratch.name), limit)
        self.addCleanup(edition.stop, begun)
        return begun

    def test_a_command_that_ended_in_time_is_collected_after_the_limit_with_its_cpu_time(self):
        begun = self.launch({"facts": [sys.executable, "-I", "-S", "-c", BUSY]}, limit=5)
        # The limit passes between the command's end and its collection.
        while not (begun.folder / "facts.out").read_text():
            time.sleep(0.02)
        time.sleep(0.2)
        edition.expire(begun.running)
        before = edition.cpu_seconds()
        self.assertEqual(edition.collect(begun, "facts"), (0, ""))
        self.assertGreater(edition.cpu_seconds() - before, 0.15)

    def test_a_command_still_running_at_the_limit_is_ended_though_no_check_waits(self):
        begun = self.launch({"facts": ["/bin/sleep", "30"]}, limit=0.1)
        begun.timer.join()
        with self.assertRaisesRegex(AssertionError, "the facts was killed; its limit is 0.1 s"):
            edition.collect(begun, "facts")

    def test_a_launch_that_fails_ends_what_it_started(self):
        started = []
        real = edition.subprocess.Popen

        def popen(command, **options):
            started.append(real(command, **options))
            return started[-1]

        with (
            tempfile.TemporaryDirectory() as folder,
            mock.patch.object(edition.subprocess, "Popen", popen),
            self.assertRaises(FileNotFoundError),
        ):
            commands = {"compile": ["/bin/sleep", "30"], "facts": ["/no/such/program"]}
            edition.launch(commands, Path(folder), 30)
        self.assertEqual([process.returncode for process in started], [-9])


if __name__ == "__main__":
    unittest.main()
