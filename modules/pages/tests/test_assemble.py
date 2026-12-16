from pathlib import Path
import json
import shutil
import subprocess
import tempfile
import unittest
from unittest.mock import patch

from cad_model_pages.assemble import assemble
from cad_model_pages.history import git_head
from cad_model_pages.verify import PagesVerificationError


class AssemblyTests(unittest.TestCase):
    def git(self, repo, *args):
        return subprocess.run(["git", "-C", str(repo), *args], check=True,
                              capture_output=True, text=True).stdout.strip()

    def init(self, path):
        path.mkdir()
        self.git(path, "init")
        self.git(path, "config", "user.name", "Local Test")
        self.git(path, "config", "user.email", "test@example.invalid")

    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        root = Path(temporary.name)
        self.repo, self.generated, self.destination = root / "source", root / "generated", root / "site"
        self.init(self.repo)
        (self.repo / "model.txt").write_text("old")
        self.git(self.repo, "add", ".")
        self.git(self.repo, "commit", "-m", "old model")
        self.old = git_head(self.repo)
        (self.repo / "model.txt").write_text("new")
        self.git(self.repo, "add", ".")
        self.git(self.repo, "commit", "-m", "new model")
        self.current = git_head(self.repo)
        self.init(self.generated)
        for scope, sha in (("main", self.old), ("dev", self.current), ("test", self.old)):
            directory = self.generated / scope
            directory.mkdir()
            (directory / "build-plan.json").write_text(json.dumps({
                "schema": 1, "namespace": scope, "source_sha": sha,
                "source_ref": "issue/review" if scope == "test" else scope,
                "models": [{"id": "box"}],
            }))
        self.git(self.generated, "add", ".")
        self.git(self.generated, "commit", "-m", "durable")
        self.build_sha = git_head(self.generated)

    def test_exact_model_sources_and_one_renderer_without_extra_checkouts(self):
        observed = []

        def render(**kwargs):
            source = kwargs["source_root"]
            self.assertNotEqual(source, self.repo)
            self.assertEqual(git_head(source), kwargs["source_ref"])
            self.assertEqual(kwargs["renderer_root"], self.repo)
            observed.append((kwargs["build_scope"].name, (source / "model.txt").read_text(),
                             kwargs["destination"], kwargs["base_url"]))

        with patch("cad_model_pages.assemble.build", side_effect=render):
            assemble(repo=self.repo, build_root=self.generated, destination=self.destination,
                     base_url="https://example.test/catalog")
        self.assertEqual(observed, [
            ("main", "old", self.destination, "https://example.test/catalog/"),
            ("dev", "new", self.destination / "dev", "https://example.test/catalog/dev/"),
            ("test", "old", self.destination / "test", "https://example.test/catalog/test/"),
        ])
        self.assertEqual(git_head(self.repo), self.current)
        self.assertEqual(git_head(self.generated), self.build_sha)
        self.assertEqual(self.git(self.repo, "worktree", "list", "--porcelain").count("worktree "), 1)

    def test_one_release_index_is_shared_across_scopes(self):
        index = {"commit": "a" * 40, "owners": {"box": []}}
        with (patch("cad_model_pages.assemble.read_release_index", return_value=index) as load,
              patch("cad_model_pages.assemble.build") as render):
            assemble(repo=self.repo, build_root=self.generated, destination=self.destination,
                     base_url="https://example.test/", include_releases=True)
        load.assert_called_once_with(self.repo, None)
        self.assertEqual(len(render.call_args_list), 3)
        for call in render.call_args_list:
            self.assertIs(call.kwargs["release_index"], index)

    def test_optional_scopes_are_only_rendered_when_present(self):
        self.git(self.generated, "rm", "-r", "test")
        self.git(self.generated, "commit", "-m", "remove review")
        with patch("cad_model_pages.assemble.build") as render:
            assemble(repo=self.repo, build_root=self.generated, destination=self.destination,
                     base_url="https://example.test/")
        self.assertEqual([call.kwargs["build_scope"].name for call in render.call_args_list],
                         ["main", "dev"])

        scope = self.generated / "exp"
        scope.mkdir()
        (scope / "build-plan.json").write_text(json.dumps({
            "schema": 1, "namespace": "exp", "source_sha": self.current,
            "source_ref": "exp",
            "models": [{"id": "box"}],
        }))
        self.git(self.generated, "add", "exp")
        self.git(self.generated, "commit", "-m", "experimental output")
        with patch("cad_model_pages.assemble.build") as render:
            assemble(repo=self.repo, build_root=self.generated, destination=self.destination,
                     base_url="https://example.test/")
        self.assertEqual([call.kwargs["build_scope"].name for call in render.call_args_list],
                         ["main", "dev", "exp"])
        self.assertEqual(render.call_args.kwargs["destination"], self.destination / "exp")
        self.assertEqual(render.call_args.kwargs["base_url"], "https://example.test/exp/")

    def test_single_scope_preview_uses_exact_historical_source(self):
        with patch("cad_model_pages.assemble.build") as render:
            assemble(repo=self.repo, build_root=self.generated, destination=self.destination,
                     base_url="https://example.test/catalog/", scope="dev")
        render.assert_called_once()
        self.assertEqual(render.call_args.kwargs["destination"], self.destination)
        self.assertEqual(render.call_args.kwargs["source_ref"], self.current)
        self.assertEqual(render.call_args.kwargs["base_url"], "https://example.test/catalog/dev/")

    def test_single_scope_works_with_sparse_checkout(self):
        self.git(self.generated, "sparse-checkout", "set", "dev")
        self.assertFalse((self.generated / "main").exists())
        self.assertFalse((self.generated / "test").exists())
        with patch("cad_model_pages.assemble.build") as render:
            assemble(repo=self.repo, build_root=self.generated, destination=self.destination,
                     base_url="https://example.test/", scope="dev")
            render.assert_called_once()
            self.assertEqual(render.call_args.kwargs["build_scope"], self.generated / "dev")
            with self.assertRaisesRegex(PagesVerificationError, "not materialized: main"):
                assemble(repo=self.repo, build_root=self.generated, destination=self.destination,
                         base_url="https://example.test/", scope="main")

    def test_rolling_preview_rejects_missing_or_stale_source(self):
        with patch("cad_model_pages.assemble.build") as render:
            for expected in (None, self.current):
                with self.subTest(expected=expected), self.assertRaises(PagesVerificationError):
                    assemble(repo=self.repo, build_root=self.generated, destination=self.destination,
                             base_url="https://example.test/", scope="test",
                             expected_source_sha=expected)
            render.assert_not_called()
            assemble(repo=self.repo, build_root=self.generated, destination=self.destination,
                     base_url="https://example.test/", scope="test",
                     expected_source_sha=self.old)
        render.assert_called_once()
        self.assertEqual(render.call_args.kwargs["source_ref"], self.old)
        self.assertEqual(render.call_args.kwargs["destination"], self.destination)

    def test_deleted_or_sparse_optional_scope_cannot_disappear(self):
        with patch("cad_model_pages.assemble.build") as render:
            shutil.rmtree(self.generated / "test")
            with self.assertRaisesRegex(PagesVerificationError, "not materialized: test"):
                assemble(repo=self.repo, build_root=self.generated, destination=self.destination,
                         base_url="https://example.test/")
            self.git(self.generated, "restore", "test")
            self.git(self.generated, "sparse-checkout", "set", "main", "dev")
            self.assertEqual(self.git(self.generated, "status", "--porcelain"), "")
            self.assertFalse((self.generated / "test").exists())
            with self.assertRaisesRegex(PagesVerificationError, "not materialized: test"):
                assemble(repo=self.repo, build_root=self.generated, destination=self.destination,
                         base_url="https://example.test/")
            render.assert_not_called()

    def test_bad_scope_is_rejected_before_render(self):
        path = self.generated / "dev/build-plan.json"
        plan = json.loads(path.read_text())
        plan["namespace"] = "main"
        path.write_text(json.dumps(plan))
        with patch("cad_model_pages.assemble.build") as render:
            with self.assertRaisesRegex(PagesVerificationError, "generated source identity"):
                assemble(repo=self.repo, build_root=self.generated, destination=self.destination,
                         base_url="https://example.test/")
            render.assert_not_called()

    def test_wrong_permanent_or_rolling_source_ref_is_rejected(self):
        for scope, invalid in (("dev", "main"), ("test", "dev"), ("test", None),
                               ("test", "issue/review\nother")):
            path = self.generated / scope / "build-plan.json"
            original = path.read_text()
            plan = json.loads(original)
            plan["source_ref"] = invalid
            path.write_text(json.dumps(plan))
            with self.subTest(scope=scope, invalid=invalid), patch(
                    "cad_model_pages.assemble.build") as render:
                with self.assertRaisesRegex(PagesVerificationError, "source ref"):
                    assemble(repo=self.repo, build_root=self.generated, destination=self.destination,
                             base_url="https://example.test/")
                render.assert_not_called()
            path.write_text(original)

    def test_failed_render_releases_worktree(self):
        with patch("cad_model_pages.assemble.build", side_effect=RuntimeError("render failed")):
            with self.assertRaisesRegex(RuntimeError, "render failed"):
                assemble(repo=self.repo, build_root=self.generated, destination=self.destination,
                         base_url="https://example.test/")
        self.assertEqual(self.git(self.repo, "worktree", "list", "--porcelain").count("worktree "), 1)


if __name__ == "__main__":
    unittest.main()
