"""Exercise the native PDF-tool prerequisite, pdfinfo and pdftotext, without changing supply."""

import os
import shutil
import subprocess
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

from edition import QUIET, ROOT, pdf_tools


class PdfToolPrerequisite(unittest.TestCase):
    @unittest.skipUnless(
        shutil.which("brew"), "Homebrew Bundle owns the PDF tools where brew is on PATH"
    )
    def test_pdf_stdout_remains_parseable_with_spaces_in_paths(self):
        # Where Homebrew owns the tools, the declared ones are found even when PATH puts a failing
        # pdfinfo and pdftotext first, and a PDF named with spaces is read whole.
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

    def test_path_tools_serve_a_host_without_homebrew(self):
        # Without Homebrew on PATH, as on the CI Linux guest, pdf-tool requires the tools on PATH
        # and runs the command directly; a missing tool is refused with its system package named.
        just = shutil.which("just")
        workspace = ROOT / "build/runtime/work"
        workspace.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(prefix="pdf tools tests ", dir=workspace) as directory:
            root = Path(directory)
            (root / "publication").mkdir()
            for name in ("justfile", "brewfile"):
                shutil.copy2(ROOT / "publication" / name, root / "publication" / name)
            path, shell_only = root / "path", root / "shell-only"
            path.mkdir()
            shell_only.mkdir()
            for directory_ in (path, shell_only):
                (directory_ / "sh").symlink_to(shutil.which("sh"))
            for name, executable in pdf_tools().items():
                (path / name).symlink_to(executable)
            source, pdf = root / "sample text.typ", root / "sample text.pdf"
            source.write_text("PDF inspection fixture\n")
            subprocess.run(
                ["typst", "compile", str(source), str(pdf)], cwd=root, check=True, **QUIET
            )
            tool = [just, "--justfile", "publication/justfile", "pdf-tool"]
            environment = {**os.environ, "PATH": str(path)}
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
            missing = subprocess.run(
                [*tool, "pdfinfo", str(pdf)],
                cwd=root,
                env={**os.environ, "PATH": str(shell_only)},
                check=False,
                **QUIET,
            )
        self.assertEqual(result.returncode, 0, result.stderr)
        document = ET.fromstring(result.stdout)
        words = document.findall(".//{http://www.w3.org/1999/xhtml}word")
        self.assertEqual(" ".join(word.text for word in words), "PDF inspection fixture")
        self.assertEqual(info.returncode, 0, info.stderr)
        self.assertRegex(info.stdout, r"(?m)^Pages:\s+1$")
        self.assertNotEqual(missing.returncode, 0)
        self.assertIn("poppler-utils", missing.stderr)


if __name__ == "__main__":
    unittest.main()
