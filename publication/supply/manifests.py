"""Read publication/supply's manifests, verify them and fill a cache.

    manifests.py fonts --fonts DIR --fetch CMD [--manifests DIR] [--root ROOT]
    manifests.py packages --cache DIR --fetch CMD [--manifests DIR] [--root ROOT]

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
`--max-time SECONDS --output TARGET URL`. A failure prints its reason and exits 1.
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

ROOT = Path(__file__).resolve().parents[2]
MANIFESTS = Path("publication/supply")
WORK = Path("build/runtime/work/ci-supply")
LINE = re.compile(r"([0-9a-f]{64}) [ *](.+)")
FONT_TIMEOUT = 600
PACKAGE_TIMEOUT = 90
REGISTRY = "https://packages.typst.org"


def fail(reason) -> NoReturn:
    print(f"manifests.py: {reason}", file=sys.stderr)
    sys.exit(1)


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
        fail(f"{manifest.name} is missing")
    found = {}
    for number, line in enumerate(manifest.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        match = LINE.fullmatch(line)
        if match is None:
            fail(f"{manifest.name}: line {number} is not a checksum and a path")
        digest, name = match.groups()
        if name in found:
            fail(f"{manifest.name}: {name} is listed twice")
        found[name] = digest
    return found


def inside(name, what):
    """A manifest path as a relative path, refused when it is absolute or leaves its root."""
    path = Path(name)
    if path.is_absolute() or ".." in path.parts or not path.parts:
        fail(f"{what}: {name} is not a path inside its root")
    return path


def matches(root, entries, bare=False):
    """Whether every listed file is in root with its checksum. A bare manifest names each file
    by its path in its source archive and installs it under that file name alone."""
    for name, digest in entries.items():
        file = root / (Path(name).name if bare else name)
        if not file.is_file() or sha256(file) != digest:
            return False
    return True


def fetch(fetch_command, url, target, timeout, digest=None):
    """Download url into target with the caller's fetch command; with a digest, check it and
    remove a download that does not match."""
    target.parent.mkdir(parents=True, exist_ok=True)
    command = [
        *shlex.split(fetch_command),
        "--max-time",
        str(timeout),
        "--output",
        str(target),
        url,
    ]
    result = subprocess.run(command, check=False)
    if result.returncode != 0:
        fail(f"fetching {url} failed with exit {result.returncode}")
    if digest is not None and sha256(target) != digest:
        got = sha256(target)
        target.unlink(missing_ok=True)
        fail(f"{target.name} has SHA-256 {got}, the manifest says {digest}")


def address(manifest):
    """The one address a `<name>.url` manifest holds."""
    lines = [
        line.strip() for line in manifest.read_text(encoding="utf-8").splitlines() if line.strip()
    ]
    if len(lines) != 1:
        fail(f"{manifest.name} must hold one address, not {len(lines)}")
    return lines[0]


def unpack_zip(archive, staged):
    staged.mkdir(parents=True)
    try:
        with zipfile.ZipFile(archive) as package:
            package.extractall(staged)
    except (zipfile.BadZipFile, OSError) as bad:
        fail(f"{archive.name} cannot be unpacked: {bad}")


def fonts(root, manifests, fonts_dir, fetch_command):
    sources = sorted(manifests.glob("*.url"))
    if not sources:
        fail(f"{manifests} holds no <name>.url manifest")
    for source in sources:
        name = source.stem
        faces = checksums(manifests / f"{name}-faces.sha256")
        if not faces:
            fail(f"{name}: no faces listed in {name}-faces.sha256")
        if matches(fonts_dir, faces, bare=True):
            print(f"{name} faces: present")
            continue
        download = checksums(manifests / f"ci-{name}.sha256")
        if len(download) != 1:
            fail(f"ci-{name}.sha256 must list one archive download, not {len(download)}")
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
                fail(f"{name}: {base} is in the archive {len(found)} times, not once")
            if sha256(found[0]) != digest:
                fail(f"{name}: {base} has SHA-256 {sha256(found[0])}, the manifest says {digest}")
            checked.append((base, found[0]))
        fonts_dir.mkdir(parents=True, exist_ok=True)
        for base, path in checked:
            target = fonts_dir / base
            partial = target.with_name(target.name + ".tmp")
            shutil.copyfile(path, partial)
            partial.replace(target)
        print(f"{name} faces: installed")


def packages(root, manifests, cache, fetch_command):
    entries = checksums(manifests / "typst-packages.sha256")
    if not entries:
        fail("typst-packages.sha256 lists no file")
    groups: dict[str, dict[str, str]] = {}
    for name, digest in entries.items():
        parts = inside(name, "typst-packages.sha256").parts
        if len(parts) < 4:
            fail(f"typst-packages.sha256: {name} is not under namespace/name/version")
        package = "/".join(parts[:3])
        groups.setdefault(package, {})[Path(*parts[3:]).as_posix()] = digest
    if matches(cache, entries):
        print("Typst packages: present")
        return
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
            fail(f"{package}: the archive cannot be unpacked: {bad}")
        for relative, digest in groups[package].items():
            file = staged / relative
            if not file.is_file():
                fail(f"{package}: {relative} is not in the archive")
            if sha256(file) != digest:
                fail(
                    f"{package}: {relative} has SHA-256 {sha256(file)}, the manifest says {digest}"
                )
        target = cache / package
        target.parent.mkdir(parents=True, exist_ok=True)
        partial = target.with_name(target.name + ".tmp")
        shutil.rmtree(partial, ignore_errors=True)
        shutil.copytree(staged, partial)
        shutil.rmtree(target, ignore_errors=True)
        partial.replace(target)
        print(f"{package}: installed")
    if not matches(cache, entries):
        fail("the package cache does not match typst-packages.sha256 after installing")


def main(argv=None):
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument("--root", type=Path, default=ROOT)
    commands = parser.add_subparsers(dest="kind", required=True)
    for kind, target in (("fonts", "--fonts"), ("packages", "--cache")):
        command = commands.add_parser(kind)
        command.add_argument("--manifests", type=Path, default=None)
        command.add_argument("--fetch", dest="fetch_command", metavar="CMD", required=True)
        command.add_argument(target, type=Path, required=True)
    options = parser.parse_args(argv)
    manifests = options.manifests or options.root / MANIFESTS
    if options.kind == "fonts":
        fonts(options.root, manifests, options.fonts, options.fetch_command)
    else:
        packages(options.root, manifests, options.cache, options.fetch_command)


if __name__ == "__main__":
    main()
