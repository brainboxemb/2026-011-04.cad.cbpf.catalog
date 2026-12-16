"""Static publication contract: no renderer, CAD runtime or GitHub needed."""

import json
from pathlib import Path
import tempfile
import unittest

from cad_model_pages.scope_package import (
    PackageError, make_package, replace_scope, verify_package,
)


class ScopePackageTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.site = self.root / "site"
        self.site.mkdir()
        (self.site / "index.html").write_text("new site")
        (self.site / "assets").mkdir()
        (self.site / "assets/model.png").write_bytes(b"image")
        self.target = self.root / "pages"
        self.target.mkdir()
        (self.target / "index.html").write_text("old main")
        (self.target / "old.txt").write_text("stale main")
        for scope in ("dev", "test", "exp"):
            folder = self.target / scope
            folder.mkdir()
            (folder / "index.html").write_text("old " + scope)
            (folder / "old.txt").write_text("stale " + scope)
        review = self.target / "test/pr-502"
        review.mkdir()
        (review / "index.html").write_text("old review")
        (review / "old.txt").write_text("stale review")
        other = self.target / "test/pr-501"
        other.mkdir()
        (other / "index.html").write_text("other review")
        (self.target / ".nojekyll").touch()
        (self.target / "CNAME").write_text("example.invalid")

    def identity(self, scope):
        expected = {"scope": scope, "review": 502 if scope == "test" else None,
                    "source": ("b" if scope == "test" else "a") * 40,
                    "renderer": "b" * 40,
                    "build": "c" * 40, "plan_sha256": "d" * 64}
        (self.site / "pages-build.json").write_text(json.dumps({
            "schema": 1, "namespace": scope, "source_commit": expected["source"],
            "renderer_commit": expected["renderer"], "build_commit": expected["build"],
            "plan_source_sha": expected["source"], "plan_sha256": expected["plan_sha256"],
        }))
        return expected

    def snapshot(self):
        return {p.relative_to(self.target).as_posix(): p.read_bytes()
                for p in self.target.rglob("*") if p.is_file()}

    def test_round_trip(self):
        expected = self.identity("exp")
        manifest = make_package(self.site, expected)
        self.assertEqual(set(manifest["files"]),
                         {"index.html", "pages-build.json", "assets/model.png"})
        verify_package(self.site, json.loads(json.dumps(manifest)), expected)

    def test_renderer_evidence_is_opaque(self):
        expected = self.identity("dev")
        (self.site / "pages-build.json").write_text("another renderer format")
        manifest = make_package(self.site, expected)
        verify_package(self.site, manifest, expected)
        (self.site / "pages-build.json").unlink()
        manifest = make_package(self.site, expected)
        verify_package(self.site, manifest, expected)

    def test_test_package_can_be_self_contained(self):
        expected = self.identity("test")
        expected.update(build=None, source=expected["renderer"])
        manifest = make_package(self.site, expected)
        replace_scope(self.site, manifest, expected, self.target)
        verify_package(self.target / "test/pr-502", manifest, expected)
        with self.assertRaises(PackageError):
            make_package(self.site, {**expected, "scope": "dev"})
        with self.assertRaises(PackageError):
            make_package(self.site, {**expected, "source": "f" * 40})

    def test_each_scope_replaces_only_its_own_files(self):
        for scope in ("exp", "dev", "test", "main"):
            with self.subTest(scope=scope):
                before = self.snapshot()
                expected = self.identity(scope)
                replace_scope(self.site, make_package(self.site, expected),
                              expected, self.target)
                after = self.snapshot()
                prefix = ("" if scope == "main" else "test/pr-502/" if scope == "test"
                          else scope + "/")
                self.assertEqual(after[prefix + "index.html"], b"new site")
                self.assertNotIn(prefix + "old.txt", after)
                def sibling(path):
                    if scope == "main":
                        return path.startswith(("dev/", "test/", "exp/")) or path in (
                            ".nojekyll", "CNAME")
                    return not path.startswith(prefix)
                self.assertEqual({k: v for k, v in before.items() if sibling(k)},
                                 {k: v for k, v in after.items() if sibling(k)})

    def test_independent_reviews_preserve_other_review(self):
        expected = self.identity("test")
        replace_scope(self.site, make_package(self.site, expected), expected, self.target)
        other_before = (self.target / "test/pr-502/index.html").read_bytes()
        expected = {**expected, "review": 501}
        (self.site / "index.html").write_text("other new review")
        replace_scope(self.site, make_package(self.site, expected), expected, self.target)
        self.assertEqual((self.target / "test/pr-502/index.html").read_bytes(), other_before)
        self.assertEqual((self.target / "test/pr-501/index.html").read_text(), "other new review")
        self.assertEqual((self.target / "test/index.html").read_text(), "old test")

    def test_wrong_identity_or_changed_payload_refused(self):
        expected = self.identity("dev")
        manifest = make_package(self.site, expected)
        before = self.snapshot()
        for key in ("source", "renderer", "build", "plan_sha256"):
            with self.subTest(key=key), self.assertRaises(PackageError):
                replace_scope(self.site, manifest,
                              {**expected, key: "e" * len(expected[key])}, self.target)
        (self.site / "assets/model.png").write_bytes(b"other")
        with self.assertRaises(PackageError):
            replace_scope(self.site, manifest, expected, self.target)
        self.assertEqual(self.snapshot(), before)

    def test_missing_and_extra_file_refused(self):
        expected = self.identity("test")
        manifest = make_package(self.site, expected)
        before = self.snapshot()
        path = self.site / "assets/model.png"
        path.unlink()
        with self.assertRaises(PackageError):
            replace_scope(self.site, manifest, expected, self.target)
        path.write_bytes(b"image")
        (self.site / "extra.html").write_text("unexpected")
        with self.assertRaises(PackageError):
            replace_scope(self.site, manifest, expected, self.target)
        self.assertEqual(self.snapshot(), before)

    def test_reserved_paths_and_links_refused(self):
        expected = self.identity("main")
        for name in ("dev", "TEST", "exp", ".git", ".github"):
            with self.subTest(name=name):
                path = self.site / name
                path.mkdir()
                with self.assertRaises(PackageError):
                    make_package(self.site, expected)
                path.rmdir()
        for name in ("CNAME", ".nojekyll", ".gitattributes", ".gitignore",
                     "publication-receipt.json", "bad\\path"):
            path = self.site / name
            path.write_text("invalid")
            with self.assertRaises(PackageError):
                make_package(self.site, expected)
            path.unlink()
        link = self.site / "link"
        link.symlink_to(self.target / "index.html")
        with self.assertRaises(PackageError):
            make_package(self.site, expected)

    def test_case_collisions_and_invalid_destination_refused(self):
        expected = self.identity("exp")
        path = self.site / "INDEX.HTML"
        path.write_text("ambiguous")
        with self.assertRaises(PackageError):
            make_package(self.site, expected)
        path.unlink()
        manifest = make_package(self.site, expected)
        (self.target / "EXP").mkdir()
        before = self.snapshot()
        with self.assertRaises(PackageError):
            replace_scope(self.site, manifest, expected, self.target)
        self.assertEqual(self.snapshot(), before)


if __name__ == "__main__":
    unittest.main()
