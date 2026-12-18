"""Verify immutable release navigation against real Git trees."""
import json
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest
from unittest.mock import patch

from cad_model_pages.releases import attach_zip_links, index_commit, read_release_index
from cad_model_pages.verify import PagesVerificationError


SITE = Path(__file__).resolve().parents[3] / "site"


class ReleaseIndexTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        self.repo = self.root / "source"
        self.repo.mkdir()
        self.git("init", "-b", "release")
        self.git("config", "user.name", "Release fixture")
        self.git("config", "user.email", "fixture@example.invalid")
        self.remote = self.root / "remote.git"
        subprocess.run(["git", "init", "--bare", str(self.remote)], check=True,
                       capture_output=True)
        self.git("remote", "add", "origin", str(self.remote))

    def git(self, *args):
        return subprocess.run(["git", "-C", str(self.repo), *args], check=True,
                              capture_output=True, text=True).stdout.strip()

    def commit(self):
        self.git("add", "-A")
        self.git("commit", "-m", "release fixture")
        return self.git("rev-parse", "HEAD")

    def package(self, owner, version, variants):
        root = self.repo / "models" / owner / version
        files = {"source/ci.yml": "fixture source"}
        for variant, extensions in variants.items():
            for ext in extensions:
                files[f"build/models/{variant}/model.{ext}"] = ext
        for path, data in files.items():
            file = root / path
            file.parent.mkdir(parents=True, exist_ok=True)
            file.write_text(data)
        manifest = {"schema": 1, "channel": "stable", "owner": owner,
                    "version": version, "source_commit": "a" * 40,
                    "build_commit": "b" * 40, "qualification_verification": "full",
                    "public_variants": list(variants), "files": {p: {} for p in files}}
        (root / "manifest.json").write_text(json.dumps(manifest))
        return root

    def target_package(self, target, version, owner):
        root = self.package(target, version, {target: ["sc", "step", "stl"]})
        path = root / "manifest.json"
        manifest = json.loads(path.read_text())
        manifest.update(release_scope="target", source_owner=owner,
                        source_owners=[owner], release_target=target)
        path.write_text(json.dumps(manifest))
        return root

    def test_independent_target_index_checks_scope_identity(self):
        left = self.target_package("box-left", "1.0.0", "box")
        self.target_package("box-right", "2.0.0", "box")
        index = index_commit(self.repo, self.commit())
        self.assertEqual(set(index["owners"]), {"box-left", "box-right"})
        self.assertEqual(index["owners"]["box-left"][0]["source_owner"], "box")
        self.assertEqual(set(index["owners"]["box-left"][0]["variants"]), {"box-left"})
        path = left / "manifest.json"
        manifest = json.loads(path.read_text())
        manifest["release_target"] = "box-right"
        path.write_text(json.dumps(manifest))
        with self.assertRaisesRegex(PagesVerificationError, "selection manifest"):
            index_commit(self.repo, self.commit())

    @unittest.skipUnless(shutil.which("hugo"), "Hugo not installed")
    def test_hugo_shows_independent_part_releases_only_on_matching_target(self):
        self.target_package("box-left", "1.0.0", "box")
        self.target_package("box-right", "2.0.0", "box")
        root = self.package("box", "3.0.0", {"box-left": ["sc", "step"],
                                            "box-right": ["sc", "step"]})
        manifest = json.loads((root / "manifest.json").read_text())
        manifest.update(release_scope="family", source_owner="box", source_owners=["box"])
        (root / "manifest.json").write_text(json.dumps(manifest))
        sha = self.commit()
        site = self.root / "hugo"
        (site / "layouts/partials/cad").mkdir(parents=True)
        (site / "data/cad").mkdir(parents=True)
        (site / "hugo.toml").write_text('[params]\ncadSourceRepository = "owner/catalog"\n')
        (site / "data/cad/release_index.json").write_text(json.dumps(index_commit(self.repo, sha)))
        shutil.copyfile(SITE / "layouts/partials/cad/model-releases.html",
                        site / "layouts/partials/cad/model-releases.html")
        (site / "layouts/home.html").write_text(
            '<div id="left">{{ partial "cad/model-releases.html" (dict "owner" "box" "variant" "box-left") }}</div>'
            '<div id="right">{{ partial "cad/model-releases.html" (dict "owner" "box" "variant" "box-right") }}</div>'
            '<div id="family">{{ partial "cad/model-releases.html" (dict "owner" "box" "variant" "") }}</div>')
        subprocess.run(["hugo", "--source", str(site)], check=True, capture_output=True)
        page = (site / "public/index.html").read_text()
        left, right, family = page.split('<div id="left">')[1].split('<div id="right">')[0], \
                              page.split('<div id="right">')[1].split('<div id="family">')[0], \
                              page.split('<div id="family">')[1]
        self.assertIn("Version 1.0.0", left)
        self.assertNotIn("Version 2.0.0", left)
        self.assertNotIn("Family package", left)
        self.assertIn("Version 2.0.0", right)
        self.assertNotIn("Version 1.0.0", right)
        self.assertNotIn("Family package", right)
        self.assertIn("Family package 3.0.0", family)
        self.assertNotIn("Version 1.0.0", family)
        self.assertNotIn("Version 2.0.0", family)

    def test_absent_release_ref_is_empty_but_remote_failure_is_not(self):
        self.assertEqual(read_release_index(self.repo), {"commit": None, "owners": {}})
        self.git("remote", "set-url", "origin", str(self.root / "missing"))
        with self.assertRaises(PagesVerificationError):
            read_release_index(self.repo)

    def test_numeric_order_owner_and_variant_artifacts(self):
        self.package("box", "1.2.0", {"box-small": ["sc", "step"]})
        self.package("box", "1.10.0", {"box-large": ["sc", "step", "stl"]})
        self.package("other", "2.0.0", {"other": ["sc", "step"]})
        sha = self.commit()
        self.git("push", "origin", "release")
        before = self.git("show-ref")
        index = read_release_index(self.repo)
        self.assertEqual(index["commit"], sha)
        self.assertEqual([r["version"] for r in index["owners"]["box"]], ["1.10.0", "1.2.0"])
        self.assertEqual(index["owners"]["box"][0]["variants"]["box-large"]["stl"],
                         "build/models/box-large/model.stl")
        self.assertNotIn("box-small", index["owners"]["box"][0]["variants"])
        self.assertNotIn("stl", index["owners"]["box"][1]["variants"]["box-small"])
        self.assertEqual(self.git("show-ref"), before)
        self.assertEqual(self.git("status", "--porcelain"), "")

    def test_manifest_mismatch_and_missing_files_are_rejected(self):
        package = self.package("box", "1.0.0", {"box": ["sc", "step"]})
        original = json.loads((package / "manifest.json").read_text())
        self.commit()
        for change in ({"channel": "experimental"}, {"owner": "other"},
                       {"version": "2.0.0"}, {"qualification_verification": "baseline"},
                       {"source_commit": "main"}, {"public_variants": ["../box"]}):
            (package / "manifest.json").write_text(json.dumps({**original, **change}))
            with self.subTest(change=change), self.assertRaises(PagesVerificationError):
                index_commit(self.repo, self.commit())
        (package / "manifest.json").write_text(json.dumps(original))
        (package / "build/models/box/model.step").unlink()
        with self.assertRaises(PagesVerificationError):
            index_commit(self.repo, self.commit())

    def test_zip_links_require_published_asset_and_original_tag(self):
        self.package("box", "1.0.0", {"box": ["sc", "step"]})
        first = self.commit()
        self.package("box", "1.1.0", {"box": ["sc", "step"]})
        tip = self.commit()
        self.git("push", "origin", "release",
                 f"{first}:refs/tags/cad-box-v1.0.0",
                 f"{first}:refs/tags/cad-box-v1.1.0")
        def record(version):
            tag = f"cad-box-v{version}"
            name = f"box-{version}.zip"
            return {"tag_name": tag, "draft": False, "prerelease": False,
                    "published_at": "2026-12-15T12:00:00Z",
                    "assets": [{"name": name, "state": "uploaded", "size": 42,
                                "browser_download_url":
                                    f"https://github.com/owner/catalog/releases/download/{tag}/{name}"}]}
        old, new = record("1.0.0"), record("1.1.0")
        with patch("cad_model_pages.releases._published_assets", return_value=[old, new]) as api:
            index = read_release_index(self.repo, "owner/catalog")
        api.assert_called_once_with("owner/catalog")
        self.assertEqual(index["commit"], tip)
        newest, older = index["owners"]["box"]
        self.assertNotIn("zip_url", newest)
        self.assertEqual(older["zip_url"], old["assets"][0]["browser_download_url"])
        for records in ([], [{**old, "draft": True}], [{**old, "prerelease": True}],
                        [{**old, "assets": []}], [old, old],
                        [{**old, "assets": [{**old["assets"][0], "browser_download_url": "https://example.test/x"}]}]):
            with self.subTest(records=records), patch(
                    "cad_model_pages.releases._published_assets", return_value=records):
                index = read_release_index(self.repo, "owner/catalog")
                self.assertNotIn("zip_url", index["owners"]["box"][1])
        with patch("cad_model_pages.releases._published_assets",
                   side_effect=PagesVerificationError("unavailable")):
            index = read_release_index(self.repo, "owner/catalog")
        self.assertNotIn("zip_url", index["owners"]["box"][1])
        self.assertIn("step", index["owners"]["box"][1]["variants"]["box"])

    @unittest.skipUnless(shutil.which("hugo"), "Hugo not installed")
    def test_hugo_renders_real_index_and_immutable_variant_links(self):
        self.package("box", "1.2.0", {"box-small": ["sc", "step"]})
        self.package("box", "1.10.0", {"box-large": ["sc", "step", "stl"]})
        sha = self.commit()
        site = self.root / "hugo"
        (site / "layouts/partials/cad").mkdir(parents=True)
        (site / "data/cad").mkdir(parents=True)
        (site / "hugo.toml").write_text('[params]\ncadSourceRepository = "owner/catalog"\n')
        index = index_commit(self.repo, sha)
        index["owners"]["box"][0]["zip_url"] = "https://github.com/owner/catalog/releases/download/cad-box-v1.10.0/box-1.10.0.zip"
        (site / "data/cad/release_index.json").write_text(json.dumps(index))
        shutil.copyfile(SITE / "layouts/partials/cad/model-releases.html",
                        site / "layouts/partials/cad/model-releases.html")
        (site / "layouts/home.html").write_text(
            '{{ partial "cad/model-releases.html" (dict "owner" "box" "variant" "box-large") }}'
            '{{ partial "cad/model-releases.html" (dict "owner" "box" "variant" "") }}'
            '{{ partial "cad/model-releases.html" (dict "owner" "other" "variant" "other") }}')
        subprocess.run(["hugo", "--source", str(site)], check=True, capture_output=True)
        page = (site / "public/index.html").read_text()
        self.assertEqual(page.count('data-cad-release-owner="box"'), 2)
        self.assertNotIn('data-cad-release-owner="other"', page)
        self.assertLess(page.index("Version 1.10.0"), page.index("Version 1.2.0"))
        self.assertIn(f"/tree/{sha}/models/box/1.10.0/source", page)
        self.assertIn(f"/{sha}/models/box/1.10.0/build/models/box-large/model.stl", page)
        self.assertNotIn("build/models/box-small/model.step", page)
        self.assertIn("This variant is not included", page)
        self.assertFalse(list((site / "public").rglob("*.stl")))
        self.assertEqual(page.count("Download ZIP"), 2)
        self.assertIn("cad-box-v1.10.0/box-1.10.0.zip", page)
        self.assertNotIn("box-1.2.0.zip", page)
        self.assertFalse(list((site / "public").rglob("*.zip")))


if __name__ == "__main__":
    unittest.main()
