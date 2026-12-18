"""Exercise the native PDF-tool prerequisite, pdfinfo and pdftotext, without changing supply."""

import os
import shutil
import subprocess
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

from edition import QUIET, ROOT


class PdfToolPrerequisite(unittest.TestCase):
    def test_pdf_stdout_remains_parseable_with_spaces_in_paths(self):
        # The declared tools are found even when PATH puts a failing pdfinfo and pdftotext first,
        # and a PDF named with spaces is read whole.
        workspace = ROOT / "build/runtime/work"
        workspace.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(prefix="pdf tools tests ", dir=workspace) as directory:
            root = Path(directory)
            (root / "publication").mkdir()
            for name in ("justfile", "brewfile"):
                shutil.copy2(ROOT / "publication" / name, root / "publication" / name)
            shadow = root / "shadow"
            shadow.mkdir()
            for name in ("pdfinfo", "pdftotext"):
                executable = shadow / name
                executable.write_text("#!/bin/sh\nexit 47\n")
                executable.chmod(0o755)
            environment = {**os.environ, "PATH": f"{shadow}{os.pathsep}{os.environ['PATH']}"}
            source, pdf = root / "sample text.typ", root / "sample text.pdf"
            source.write_text("PDF inspection fixture\n")
            compile_ = ["typst", "compile", str(source), str(pdf)]
            subprocess.run(compile_, cwd=root, env=environment, check=True, **QUIET)
            tool = ["just", "--justfile", "publication/justfile", "pdf-tool"]
            result = subprocess.run(
                [*tool, "pdftotext", "-bbox", str(pdf), "-"],
                cwd=root,
                env=environment,
                check=False,
                **QUIET,
            )
            info = subprocess.run(
                [*tool, "pdfinfo", str(pdf)], cwd=root, env=environment, check=False, **QUIET
            )
        self.assertEqual(result.returncode, 0, result.stderr)
        document = ET.fromstring(result.stdout)
        words = document.findall(".//{http://www.w3.org/1999/xhtml}word")
        self.assertEqual(" ".join(word.text for word in words), "PDF inspection fixture")
        self.assertEqual(info.returncode, 0, info.stderr)
        self.assertRegex(info.stdout, r"(?m)^Pages:\s+1$")


if __name__ == "__main__":
    unittest.main()
