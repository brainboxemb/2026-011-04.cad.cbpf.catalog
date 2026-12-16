"""Verify archive bytes, path isolation and extraction limits."""
import hashlib
from pathlib import Path
import stat
import tempfile
import unittest
from unittest.mock import patch
from zipfile import ZipFile, ZipInfo

from cad_model_pages.scope_archive import ArchiveError, unpack


class ScopeArchiveTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.archive = self.root / "artifact.zip"
        self.destination = self.root / "out"

    def make(self, extras=()):
        with ZipFile(self.archive, "w") as archive:
            archive.writestr("manifest.json", "{}")
            archive.writestr("site/index.html", "review")
            for name, value in extras:
                archive.writestr(name, value)

    def args(self):
        return {"digest": "sha256:" + hashlib.sha256(self.archive.read_bytes()).hexdigest(),
                "size": self.archive.stat().st_size}

    def test_exact_package_roundtrip(self):
        self.make([("site/cad/models/box/model.stl", b"STL")])
        unpack(self.archive, self.destination, **self.args())
        self.assertEqual((self.destination / "site/index.html").read_text(), "review")
        self.assertEqual((self.destination / "site/cad/models/box/model.stl").read_bytes(), b"STL")

    def test_wrong_digest_or_size_refused(self):
        self.make()
        for changes in ({"digest": "sha256:" + "a" * 64}, {"size": 1}):
            with self.assertRaises(ArchiveError):
                unpack(self.archive, self.destination, **{**self.args(), **changes})
            self.assertFalse(self.destination.exists())

    def test_unsafe_paths_refused_before_extraction(self):
        for names in (["../other"], ["site/../other"], ["/site/other"], ["site/.git/config"],
                      ["other.txt"], ["site/a", "site/A/b"], ["site/a/b", "site/A/c"],
                      ["site/INDEX.HTML"], ["site/x", "site/x/b"]):
            self.make([(name, "bad") for name in names])
            with self.subTest(names=names), self.assertRaises(ArchiveError):
                unpack(self.archive, self.destination, **self.args())
            self.assertFalse(self.destination.exists())

    def test_symlink_and_size_limits_refused(self):
        link = ZipInfo("site/link")
        link.create_system = 3
        link.external_attr = (stat.S_IFLNK | 0o777) << 16
        self.make([(link, "../outside")])
        with self.assertRaises(ArchiveError):
            unpack(self.archive, self.destination, **self.args())
        self.make([("site/large.bin", b"a" * 32)])
        with patch("cad_model_pages.scope_archive.MAX_FILE_BYTES", 16):
            with self.assertRaises(ArchiveError):
                unpack(self.archive, self.destination, **self.args())
        self.assertFalse(self.destination.exists())


if __name__ == "__main__":
    unittest.main()
