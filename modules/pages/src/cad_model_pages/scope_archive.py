"""Verify the Actions artifact archive before extracting any static files."""
from __future__ import annotations

import hashlib
from pathlib import Path, PurePosixPath
import re
import shutil
import stat
from zipfile import ZipFile


class ArchiveError(RuntimeError):
    """The downloaded archive is unsafe or does not match GitHub's evidence."""


# Bound the extraction independently of the untrusted ZIP and manifest.
MAX_ARCHIVE_BYTES = 512 * 1024 * 1024
MAX_FILE_BYTES = 95 * 1024 * 1024
MAX_MANIFEST_BYTES = 16 * 1024 * 1024
MAX_ENTRIES = 20_000


def unpack(archive: Path, destination: Path, *, digest: str, size: int) -> None:
    """Extract one complete, digest-checked manifest/site package into a new directory."""
    if (type(size) is not int or not 0 < size <= MAX_ARCHIVE_BYTES
            or not isinstance(digest, str) or not re.fullmatch(r"sha256:[0-9a-f]{64}", digest)
            or not archive.is_file() or archive.is_symlink() or archive.stat().st_size != size
            or destination.exists() or destination.is_symlink()):
        raise ArchiveError("invalid archive identity or extraction destination")
    with archive.open("rb") as stream:
        if "sha256:" + hashlib.file_digest(stream, "sha256").hexdigest() != digest:
            raise ArchiveError("archive bytes differ from GitHub artifact digest")
    with ZipFile(archive) as source:
        entries = source.infolist()
        if not entries or len(entries) > MAX_ENTRIES:
            raise ArchiveError("invalid archive entry count")
        files = set()
        directories = set()
        seen = {}
        total = 0
        for entry in entries:
            name = entry.filename.rstrip("/") if entry.is_dir() else entry.filename
            path = PurePosixPath(name)
            if (not name or path.is_absolute() or path.as_posix() != name
                    or any(part in (".", "..") or part.casefold() in {
                        ".git", ".github", ".gitignore", ".gitattributes", ".gitmodules", ".gitconfig"}
                           or "\\" in part or ":" in part or part.endswith((" ", "."))
                           or any(ord(char) < 32 or ord(char) == 127 for char in part)
                           for part in path.parts)
                    or not (name == "manifest.json" or path.parts[0] == "site")):
                raise ArchiveError(f"unsafe archive entry: {name}")
            key = name.casefold()
            if key in seen:
                raise ArchiveError("duplicate or case-colliding archive entries")
            seen[key] = name
            mode = (entry.external_attr >> 16) & 0xFFFF
            kind = stat.S_IFMT(mode)
            if entry.flag_bits & 1:
                raise ArchiveError("encrypted archive entry")
            if entry.is_dir():
                if kind not in (0, stat.S_IFDIR) or name == "manifest.json":
                    raise ArchiveError("invalid archive directory")
                directories.add(name)
            else:
                if kind not in (0, stat.S_IFREG) or name == "site":
                    raise ArchiveError("non-regular archive file")
                limit = MAX_MANIFEST_BYTES if name == "manifest.json" else MAX_FILE_BYTES
                total += entry.file_size
                if not 0 <= entry.file_size <= limit or total > MAX_ARCHIVE_BYTES:
                    raise ArchiveError("static package exceeds extraction limits")
                files.add(name)
        if "manifest.json" not in files or "site/index.html" not in files:
            raise ArchiveError("archive is missing the manifest or site index")
        for name in files | directories:
            for parent in PurePosixPath(name).parents:
                if parent == PurePosixPath("."):
                    continue
                value = parent.as_posix()
                if value.casefold() in seen and seen[value.casefold()] != value:
                    raise ArchiveError("case-colliding archive parent")
                if value in files:
                    raise ArchiveError("archive file shadows a directory")
                # Track implicit directories too; no case-folded aliases.
                seen.setdefault(value.casefold(), value)
        destination.mkdir(parents=True)
        for entry in entries:
            path = destination / entry.filename
            if entry.is_dir():
                path.mkdir(parents=True, exist_ok=True)
                continue
            path.parent.mkdir(parents=True, exist_ok=True)
            with source.open(entry) as input_file, path.open("xb") as output_file:
                # The ZIP reader checks CRC and declared size. Enforce the
                # same byte count while copying, without extracting metadata.
                remaining = entry.file_size
                while chunk := input_file.read(min(1024 * 1024, remaining + 1)):
                    remaining -= len(chunk)
                    if remaining < 0:
                        raise ArchiveError("archive file exceeds its declared size")
                    output_file.write(chunk)
                if remaining:
                    raise ArchiveError("archive file is shorter than declared")
