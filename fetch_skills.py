"""Download and unpack the student ZIP(s); installation is handled by each package."""
import argparse
import getpass
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import shutil
import stat
import subprocess
import sys
import tempfile
import urllib.request
import zipfile


RELEASE = "https://github.com/anshuyi/asy-video-editing-skills/releases/download/v2026.12.06/"
MANIFEST = Path(__file__).resolve().with_name("manifest.json")


def packages():
    entries = json.loads(MANIFEST.read_text(encoding="utf-8-sig"))
    result = {}
    for entry in entries:
        name = entry["name"]
        if not re.fullmatch(r"0[1-7]-[a-z0-9-]+\.zip", name):
            raise ValueError("Invalid file name in manifest")
        if not re.fullmatch(r"[0-9a-f]{64}", entry["sha256"]) or not 0 < entry["size"] < 2**31:
            raise ValueError("Invalid package digest or size")
        result[name[:2]] = entry
    if len(entries) != 7 or len(result) != 7:
        raise ValueError("Expected seven distinct package IDs in manifest")
    return result


def verify(path, entry):
    if not path.is_file() or path.stat().st_size != entry["size"]:
        return False
    h = hashlib.sha256()
    with path.open("rb") as source:
        for block in iter(lambda: source.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest() == entry["sha256"]


def download(entry, cache, local):
    cache.mkdir(parents=True, exist_ok=True)
    path = cache / entry["name"]
    if verify(path, entry):
        return path
    with tempfile.TemporaryDirectory(dir=cache) as tmp:
        partial = Path(tmp) / "download"
        if local:
            stream = (local / path.name).open("rb")
        else:
            req = urllib.request.Request(RELEASE + path.name, headers={"User-Agent": "ASY-skill-installer"})
            stream = urllib.request.urlopen(req, timeout=60)
        with stream as source, partial.open("wb") as dest:
            while block := source.read(1024 * 1024):
                dest.write(block)
                if dest.tell() > entry["size"]:
                    raise ValueError("Downloaded file is larger than manifest size")
        if not verify(partial, entry):
            raise ValueError("ZIP verification failed: " + path.name)
        os.replace(partial, path)
    return path


def archive_tool():
    for name in ("bsdtar", "tar"):
        program = shutil.which(name)
        if program:
            version = subprocess.run([program, "--version"], capture_output=True)
            if b"bsdtar" in version.stdout.lower():
                return "tar", program
    for name in ("7zz", "7z", "7za"):
        if program := shutil.which(name):
            return "7z", program
    raise ValueError("AES ZIP support requires bsdtar (Windows/macOS) or 7-Zip.")


def unpack(path, output, password, tool):
    target = output / path.stem
    if target.exists():
        raise ValueError("Destination already exists: " + str(target))
    # Digest pins an official ZIP; reject absolute paths, traversal and symlinks, too.
    with zipfile.ZipFile(path) as z:
        for entry in z.infolist():
            relative = PurePosixPath(entry.filename)
            if (relative.is_absolute() or ".." in relative.parts or "\\" in entry.filename
                    or ":" in entry.filename or stat.S_ISLNK(entry.external_attr >> 16)):
                raise ValueError("Unsafe ZIP member")
            if not entry.is_dir() and not entry.flag_bits & 1:
                raise ValueError("Expected an encrypted student ZIP")
    kind, program = tool
    with tempfile.TemporaryDirectory(dir=output, prefix=".unpack-") as tmp:
        staged = Path(tmp) / "package"
        staged.mkdir()
        if kind == "tar":
            args = [program, "-xf", str(path), "--passphrase", password, "-C", str(staged)]
        else:
            args = [program, "x", "-y", "-p" + password, "-o" + str(staged), str(path)]
        proc = subprocess.run(args, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        if proc.returncode:
            raise ValueError("解压失败。请核对激活码和磁盘空间后重试。")
        if not (staged / "安装.cmd").is_file():
            raise ValueError("Package lacks the expected installation entry")
        staged.rename(target)
    print(target, flush=True)


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("ids", nargs="*", help="01 to 07; omit to unpack all seven")
    cli.add_argument("--out", type=Path, default=Path("ASY-Editing-Skills"), help="Separate package workspace")
    cli.add_argument("--password-stdin", action="store_true", help="Read one line from standard input")
    cli.add_argument("--local-source", type=Path, help="Use already downloaded official ZIPs")
    args = cli.parse_args()
    entries = packages()
    ids = list(dict.fromkeys(args.ids)) if args.ids else sorted(entries)
    if any(i not in entries for i in ids):
        cli.error("Choose package numbers 01 to 07")
    tool = archive_tool()
    if not args.password_stdin and not sys.stdin.isatty():
        cli.error("Use --password-stdin in a non-interactive terminal")
    password = sys.stdin.readline().rstrip("\r\n") if args.password_stdin else getpass.getpass("安装包激活码: ")
    if not password:
        cli.error("Missing package password")
    output = args.out.resolve()
    output.mkdir(parents=True, exist_ok=True)
    for i in ids:
        path = download(entries[i], output / "downloads", args.local_source)
        unpack(path, output, password, tool)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, zipfile.BadZipFile, EOFError) as error:
        sys.exit(str(error))
