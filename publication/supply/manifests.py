"""Read publication/supply's manifests, verify them and fill a cache.

    manifests.py [--json] fonts --fonts DIR --fetch CMD [--manifests DIR] [--root ROOT]
    manifests.py [--json] packages --cache DIR --fetch CMD [--manifests DIR] [--root ROOT]

A font archive is named by three manifests: its address `<name>.url`, the place its download is
kept and that download's SHA-256 `ci-<name>.sha256`, and the faces taken from it
`<name>-faces.sha256`, each face by its file name wherever the archive keeps it. The archive is
downloaded, checked against its checksum, unpacked into a staging directory, and only faces whose
checksum matches are copied into the font directory. Faces that already match are kept and their
archive is not fetched.

Typst packages are listed in `typst-packages.sha256` by their path in Typst's package cache.
When the cache already matches the manifest, nothing is downloaded. When any listed file is
missing or differs from its digest, every listed package is downloaded again as its official
registry archive, unpacked into a staging directory, checked against the manifest and only then
copied into the cache.
The fetch command is the caller's (the justfile's curl policy); this module passes it
`--max-time SECONDS --output TARGET URL`. A failure is a refused result that exits 1.

The result is rendered through publication/presentation.py: a human frame, or the JSON document
with --json.
"""

import argparse
import hashlib
import re
import shlex
import shutil
import subprocess
import sys
import tarfile
import zipfile
from pathlib import Path
from typing import NoReturn

# The module runs under `python -I`, which leaves the repository root off `sys.path`; the root is
# added so the presentation module imports by the package path the tests use.
if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from publication import presentation

ROOT = Path(__file__).resolve().parents[2]
MANIFESTS = Path("publication/supply")
WORK = Path("build/runtime/work/ci-supply")
LINE = re.compile(r"([0-9a-f]{64}) [ *](.+)")
FONT_TIMEOUT = 600
PACKAGE_TIMEOUT = 90
REGISTRY = "https://packages.typst.org"
FIX = "check the manifests in publication/supply and the fetch command, then run the command again"


def fail(
    reason: str,
    title: str,
    *,
    impact: str = "nothing from the failed item was installed; earlier work remains",
) -> NoReturn:
    """Stop the command with one problem; main renders it as a refused result with status 1."""
    raise presentation.Refused(presentation.Problem(title, reason, impact, FIX), status=1)


def log():
    """The program's logger: diagnostics that are not a result go to standard error."""
    return presentation.configure("manifests.py")


def sha256(path):
    digest = hashlib.sha256()
    with Path(path).open("rb") as stream:
        for block in iter(lambda: stream.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def checksums(manifest):
    """A checksum manifest as a mapping of path to SHA-256, refused when a line is not a
    checksum and a path or a path occurs twice."""
    if not manifest.is_file():
        fail(f"{manifest.name} is missing", "a supply manifest is missing")
    found = {}
    for number, line in enumerate(manifest.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        match = LINE.fullmatch(line)
        if match is None:
            fail(
                f"{manifest.name}: line {number} is not a checksum and a path",
                "a checksum manifest does not parse",
            )
        digest, name = match.groups()
        if name in found:
            fail(
                f"{manifest.name}: {name} is listed twice", "a checksum manifest lists a path twice"
            )
        found[name] = digest
    return found


def inside(name, what):
    """A manifest path as a relative path, refused when it is absolute or leaves its root."""
    path = Path(name)
    if path.is_absolute() or ".." in path.parts or not path.parts:
        fail(f"{what}: {name} is not a path inside its root", "a manifest path leaves its root")
    return path


def matches(root, entries, bare=False):
    """Whether every listed file is in root with its checksum. A bare manifest names each file
    by its path in its source archive and installs it under that file name alone."""
    for name, digest in entries.items():
        file = root / (Path(name).name if bare else name)
        if not file.is_file() or sha256(file) != digest:
            return False
    return True


def _printed(captured) -> str:
    """A child's two streams as one text, each nonempty stream on its own line: joining them
    without a line boundary would run the end of one message into the start of the next."""
    return "\n".join(part.strip() for part in (captured.stdout, captured.stderr) if part.strip())


def fetch(fetch_command, url, target, timeout, digest=None):
    """Download url into target with the caller's fetch command; with a digest, check it and
    remove a download that does not match. The command writes a fresh file beside target, so a
    file left by an earlier run is never taken for this download, and target is replaced only
    once the download is whole. The command's own output never reaches a screen stream: it is
    logged, and a failure's output is evidence."""
    target.parent.mkdir(parents=True, exist_ok=True)
    try:
        words = shlex.split(fetch_command)
    except ValueError as bad:
        fail(
            f"the fetch command {fetch_command!r} does not split into words: {bad}",
            "the fetch command cannot start",
        )
    fresh = target.with_name(target.name + ".fetch")
    fresh.unlink(missing_ok=True)
    command = [*words, "--max-time", str(timeout), "--output", str(fresh), url]
    try:
        result = subprocess.run(
            command, check=False, capture_output=True, text=True, errors="replace"
        )
    except (OSError, ValueError) as bad:
        fresh.unlink(missing_ok=True)
        fail(
            f"cannot run the fetch command {words[0] if words else fetch_command}: {bad}",
            "the fetch command cannot start",
        )
    printed = _printed(result)
    if result.returncode != 0:
        fresh.unlink(missing_ok=True)
        fail(
            f"fetching {url} failed with exit {result.returncode}"
            + (f": {printed[-400:]}" if printed else ""),
            "a download failed",
        )
    if printed:
        log().info("the fetch command printed", extra={"url": url, "output": printed})
    if not fresh.is_file():
        fail(
            f"the fetch command exited 0 but wrote no file at {target.name}",
            "a download wrote no file",
        )
    if digest is not None:
        try:
            got = sha256(fresh)
        except OSError as bad:
            fresh.unlink(missing_ok=True)
            fail(f"{target.name} cannot be read: {bad}", "a download cannot be read")
        if got != digest:
            fresh.unlink(missing_ok=True)
            fail(
                f"{target.name} has SHA-256 {got}, the manifest says {digest}",
                "a download does not match its checksum",
                impact="the download was removed and nothing from the failed item was installed",
            )
    fresh.replace(target)


def address(manifest):
    """The one address a `<name>.url` manifest holds."""
    lines = [
        line.strip() for line in manifest.read_text(encoding="utf-8").splitlines() if line.strip()
    ]
    if len(lines) != 1:
        fail(
            f"{manifest.name} must hold one address, not {len(lines)}",
            "a font address manifest is not one address",
        )
    return lines[0]


def unpack_zip(archive, staged):
    staged.mkdir(parents=True)
    try:
        with zipfile.ZipFile(archive) as package:
            package.extractall(staged)
    except (zipfile.BadZipFile, OSError) as bad:
        fail(f"{archive.name} cannot be unpacked: {bad}", "a font archive cannot be unpacked")


def fonts(root, manifests, fonts_dir, fetch_command):
    sources = sorted(manifests.glob("*.url"))
    if not sources:
        fail(f"{manifests} holds no <name>.url manifest", "the manifest folder holds no font")
    rows = []
    for source in sources:
        name = source.stem
        faces = checksums(manifests / f"{name}-faces.sha256")
        if not faces:
            fail(
                f"{name}: no faces listed in {name}-faces.sha256", "a face manifest lists no faces"
            )
        if matches(fonts_dir, faces, bare=True):
            rows.append({"name": name, "state": "present"})
            continue
        download = checksums(manifests / f"ci-{name}.sha256")
        if len(download) != 1:
            fail(
                f"ci-{name}.sha256 must list one archive download, not {len(download)}",
                "a download manifest does not list one archive",
            )
        ((archive_name, archive_digest),) = download.items()
        archive = root / inside(archive_name, f"ci-{name}.sha256")
        fetch(fetch_command, address(source), archive, FONT_TIMEOUT, archive_digest)
        staged = root / WORK / f"{name}-staged"
        shutil.rmtree(staged, ignore_errors=True)
        unpack_zip(archive, staged)
        # A face is taken by its file name wherever the archive keeps it, and only when the name
        # occurs once; every face is checked before any is installed.
        checked = []
        for face, digest in faces.items():
            base = Path(face).name
            found = [path for path in staged.rglob("*") if path.is_file() and path.name == base]
            if len(found) != 1:
                fail(
                    f"{name}: {base} is in the archive {len(found)} times, not once",
                    "a face is not in the archive exactly once",
                )
            if sha256(found[0]) != digest:
                fail(
                    f"{name}: {base} has SHA-256 {sha256(found[0])}, the manifest says {digest}",
                    "a face does not match its checksum",
                )
            checked.append((base, found[0]))
        fonts_dir.mkdir(parents=True, exist_ok=True)
        for base, path in checked:
            target = fonts_dir / base
            partial = target.with_name(target.name + ".tmp")
            shutil.copyfile(path, partial)
            partial.replace(target)
        rows.append({"name": name, "state": "installed"})
    return presentation.Result(
        command="manifests.py fonts",
        ok=True,
        fields=(
            (
                "fonts",
                presentation.Section(
                    "fonts",
                    tuple(rows),
                    tuple(f"{row['name']} faces: {row['state']}" for row in rows),
                ),
            ),
        ),
    )


def packages(root, manifests, cache, fetch_command):
    entries = checksums(manifests / "typst-packages.sha256")
    if not entries:
        fail("typst-packages.sha256 lists no file", "the package manifest lists no file")
    groups: dict[str, dict[str, str]] = {}
    for name, digest in entries.items():
        parts = inside(name, "typst-packages.sha256").parts
        if len(parts) < 4:
            fail(
                f"typst-packages.sha256: {name} is not under namespace/name/version",
                "a package path is not under namespace/name/version",
            )
        package = "/".join(parts[:3])
        groups.setdefault(package, {})[Path(*parts[3:]).as_posix()] = digest
    rows = []
    if matches(cache, entries):
        rows = [{"package": package, "state": "present"} for package in sorted(groups)]
        return packages_result("present", rows)
    for package in sorted(groups):
        namespace, name, version = package.split("/")
        slug = f"{name}-{version}"
        archive = root / WORK / f"{slug}.tar.gz"
        fetch(fetch_command, f"{REGISTRY}/{namespace}/{slug}.tar.gz", archive, PACKAGE_TIMEOUT)
        staged = root / WORK / f"{slug}-staged"
        shutil.rmtree(staged, ignore_errors=True)
        staged.mkdir(parents=True)
        try:
            with tarfile.open(archive, "r:gz") as package_archive:
                package_archive.extractall(staged, filter="data")
        except (tarfile.TarError, OSError) as bad:
            fail(
                f"{package}: the archive cannot be unpacked: {bad}",
                "a package archive cannot be unpacked",
            )
        for relative, digest in groups[package].items():
            file = staged / relative
            if not file.is_file():
                fail(
                    f"{package}: {relative} is not in the archive",
                    "a package is missing a listed file",
                )
            if sha256(file) != digest:
                fail(
                    f"{package}: {relative} has SHA-256 {sha256(file)}, the manifest says {digest}",
                    "a package file does not match its checksum",
                )
        target = cache / package
        target.parent.mkdir(parents=True, exist_ok=True)
        partial = target.with_name(target.name + ".tmp")
        shutil.rmtree(partial, ignore_errors=True)
        shutil.copytree(staged, partial)
        shutil.rmtree(target, ignore_errors=True)
        partial.replace(target)
        rows.append({"package": package, "state": "installed"})
    if not matches(cache, entries):
        fail(
            "the package cache does not match typst-packages.sha256 after installing",
            "the package cache does not match its manifest after installing",
        )
    return packages_result("installed", rows)


def packages_result(state, rows):
    return presentation.Result(
        command="manifests.py packages",
        ok=True,
        fields=(
            ("state", state),
            (
                "packages",
                presentation.Section(
                    "packages",
                    tuple(rows),
                    tuple(f"{row['package']}: {row['state']}" for row in rows),
                ),
            ),
        ),
    )


def parse(arguments):
    parser = presentation.Parser(
        prog="manifests.py",
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument(
        "--json",
        action="store_true",
        help="print the JSON document on standard output, and nothing else",
    )
    commands = parser.add_subparsers(dest="kind", required=True, parser_class=presentation.Parser)
    for kind, target in (("fonts", "--fonts"), ("packages", "--cache")):
        command = commands.add_parser(kind)
        command.add_argument("--manifests", type=Path, default=None)
        command.add_argument("--fetch", dest="fetch_command", metavar="CMD", required=True)
        command.add_argument(target, type=Path, required=True)
    return parser.parse_args(arguments)


def main(argv=None):
    arguments = sys.argv[1:] if argv is None else argv
    command = "manifests.py"
    try:
        presentation.refuse_help(arguments)
        options = parse(arguments)
        command = f"manifests.py {options.kind}"
        manifests = options.manifests or options.root / MANIFESTS
        if options.kind == "fonts":
            result = fonts(options.root, manifests, options.fonts, options.fetch_command)
        else:
            result = packages(options.root, manifests, options.cache, options.fetch_command)
        return presentation.emit(result, json_output=options.json)
    except presentation.Refused as refused:
        return presentation.emit(
            refused.result(command), json_output=presentation.wants_json(arguments)
        )


if __name__ == "__main__":
    sys.exit(main())
