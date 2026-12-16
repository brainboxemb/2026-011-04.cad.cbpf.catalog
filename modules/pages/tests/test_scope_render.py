"""Verify independent rendering with a checkout containing only one CAD scope."""
import hashlib
import json
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

from cad_model_pages.scope_render import render_scope
from cad_model_pages.scope_package import verify_package
from cad_model_pages.verify import PagesVerificationError


class ScopeRenderTests(unittest.TestCase):
    def git(self, repo, *args):
        return subprocess.check_output(["git", "-C", str(repo), *args],
                                       stderr=subprocess.DEVNULL, text=True).strip()

    def init(self, path):
        path.mkdir()
        self.git(path, "init")
        self.git(path, "config", "user.name", "Test")
        self.git(path, "config", "user.email", "test@example.invalid")

    def commit(self, path, message):
        self.git(path, "add", ".")
        self.git(path, "commit", "-m", message)
        return self.git(path, "rev-parse", "HEAD")

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)
        self.repo, self.generated, self.destination = root / "repo", root / "build", root / "out"
        self.init(self.repo)
        (self.repo / "source.txt").write_text("CAD")
        self.source = self.commit(self.repo, "CAD source")
        (self.repo / "renderer.txt").write_text("new renderer")
        self.renderer = self.commit(self.repo, "renderer")
        self.init(self.generated)
        scope = self.generated / "dev"
        scope.mkdir()
        self.plan = scope / "build-plan.json"
        self.plan.write_text(json.dumps({"schema": 1, "namespace": "dev",
                                         "source_ref": "dev", "source_sha": self.source,
                                         "models": [{"id": "box"}]}))
        self.build_sha = self.commit(self.generated, "DEV only")
        self.release = {"commit": "d" * 40, "owners": {"box": []}}

    def args(self):
        return dict(repo=self.repo, build_root=self.generated, destination=self.destination,
                    scope="dev", renderer=self.renderer, base_url="https://example.test/catalog/")

    def fake_render(self, **kw):
        self.assertEqual(self.git(kw["source_root"], "rev-parse", "HEAD"), self.source)
        self.assertEqual(kw["renderer_root"], self.repo)
        self.assertEqual(kw["base_url"], "https://example.test/catalog/dev/")
        self.assertEqual(kw["build_scope"], self.generated / "dev")
        self.assertEqual(kw["release_index"], self.release)
        site = kw["destination"]
        site.mkdir()
        (site / "index.html").write_text("DEV")
        (site / "pages-build.json").write_text(json.dumps({
            "namespace": "dev", "source_commit": self.source,
            "renderer_commit": self.renderer, "build_commit": self.build_sha,
            "plan_source_sha": self.source, "plan_sha256": hashlib.sha256(self.plan.read_bytes()).hexdigest(),
            "release_commit": self.release["commit"]}))

    def test_only_selected_scope_and_exact_renderer(self):
        with (patch("cad_model_pages.scope_render.read_release_index", return_value=self.release),
              patch("cad_model_pages.scope_render.build", side_effect=self.fake_render)):
            manifest = render_scope(**self.args())
        verify_package(self.destination / "site", manifest, manifest["identity"])
        self.assertEqual(manifest["identity"]["renderer"], self.renderer)
        self.assertEqual(manifest["identity"]["source"], self.source)
        self.assertFalse((self.generated / "main").exists())

    def test_wrong_renderer_or_dirty_plan_refused(self):
        with self.assertRaises(PagesVerificationError):
            render_scope(**{**self.args(), "renderer": self.source})
        self.plan.write_text("{}")
        with self.assertRaises(PagesVerificationError):
            render_scope(**self.args())

    def test_wrong_scope_refused(self):
        with self.assertRaises(PagesVerificationError):
            render_scope(**{**self.args(), "scope": "test"})


if __name__ == "__main__":
    unittest.main()
