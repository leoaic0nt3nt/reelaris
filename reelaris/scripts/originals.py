#!/usr/bin/env python3
"""Browse and unpack Reelaris source snapshots offline. No external commands."""
import argparse
import hashlib
import io
import json
from pathlib import Path, PurePosixPath
import shutil
import stat
import sys
import zipfile

ROOT = Path(__file__).resolve().parents[1] / "upstream"


def checked_archive(key, meta):
    data = (ROOT / "packs" / (key + ".zip")).read_bytes()
    if hashlib.sha256(data).hexdigest() != meta["sha256"]:
        raise ValueError(f"{key}: SHA-256 mismatch")
    archive = zipfile.ZipFile(io.BytesIO(data))
    names = archive.namelist()
    if len(names) != meta["files"] or len(set(names)) != len(names):
        raise ValueError(f"{key}: file count mismatch")
    for path in [*meta["skills"].values(), *meta["notices"]]:
        if path not in names:
            raise ValueError(f"{key}: missing {path}")
    for info in archive.infolist():
        path = PurePosixPath(info.filename)
        if (path.is_absolute() or ".." in path.parts or ":" in info.filename
                or "\\" in info.filename or not stat.S_ISREG(info.external_attr >> 16)):
            raise ValueError(f"{key}: invalid member {info.filename!r}")
    return archive


def unpack(archive, directory):
    # A fresh destination keeps existing projects and installed skills intact.
    directory.mkdir(parents=True, exist_ok=False)
    for info in archive.infolist():
        target = directory / info.filename
        target.parent.mkdir(parents=True, exist_ok=True)
        with archive.open(info) as source, target.open("xb") as out:
            shutil.copyfileobj(source, out)
        target.chmod((info.external_attr >> 16) & 0o755)
    print(directory.resolve())


def main():
    packs = json.loads((ROOT / "PACKS.json").read_text(encoding="utf-8"))
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    listing = commands.add_parser("list", help="Find package or skill names")
    listing.add_argument("query", nargs="?", default="")
    read = commands.add_parser("read", help="Print the original SKILL.md or another text file")
    read.add_argument("key", help="package/skill or package with --path")
    read.add_argument("--path", help="Path inside the package, from its root")
    extract = commands.add_parser("extract", help="Copy a package to a new directory")
    extract.add_argument("package", choices=packs)
    extract.add_argument("directory", type=Path)
    verify = commands.add_parser("verify", help="Check all archives or a named package")
    verify.add_argument("package", nargs="?", choices=list(packs))
    args = parser.parse_args()
    if args.command == "list":
        for key, meta in packs.items():
            for skill, path in meta["skills"].items():
                label = f"{key}/{skill}"
                if args.query.casefold() in f"{label} {meta['title']} {meta['repo']}".casefold():
                    print(f"{label}\t{path}")
    elif args.command == "read":
        key, _, skill = args.key.partition("/")
        if key not in packs:
            parser.error("Unknown package. See 'list'.")
        meta = packs[key]
        path = args.path or meta["skills"].get(skill)
        if not path or (args.path and skill):
            parser.error("Use 'read package/skill' or 'read package --path file'. See 'list'.")
        with checked_archive(key, meta) as archive:
            data = archive.read(path)
            data.decode("utf-8")
            sys.stdout.buffer.write(data)
    elif args.command == "extract":
        with checked_archive(args.package, packs[args.package]) as archive:
            unpack(archive, args.directory)
    else:
        for key in [args.package] if args.package else packs:
            meta = packs[key]
            with checked_archive(key, meta) as archive:
                error = archive.testzip()
                if error:
                    raise ValueError(f"{key}: bad CRC for {error}")
            print(f"OK {key} {meta['commit'][:10]}  {len(meta['skills'])} skills  {meta['files']} files")


if __name__ == "__main__":
    try:
        main()
    except (OSError, KeyError, ValueError, zipfile.BadZipFile) as exc:
        sys.exit(f"originals: {exc}")
