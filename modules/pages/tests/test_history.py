from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
from pathlib import Path
import tempfile
import subprocess
from unittest.mock import patch
import unittest

from cad_model_pages.history import (
    ModelHistoryError,
    build_manifest,
    physical_model_roots,
    git_lastmod, git_head, restore_source_history,
)


class ModelHistoryTests(unittest.TestCase):
    def test_discovers_nested_physical_model_roots(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            for root in ("simple-box", "basic/plate", "components/rail"):
                path = repo / "models" / root
                path.mkdir(parents=True)
                (path / "model.yml").write_text("title: x\n", encoding="utf-8")
                (path / "ci.yml").write_text("schema: 1\n", encoding="utf-8")

            self.assertEqual(
                physical_model_roots(repo),
                ("basic/plate", "components/rail", "simple-box"),
            )

    def test_requires_model_local_ci_config(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            path = repo / "models/basic/plate"
            path.mkdir(parents=True)
            (path / "model.yml").write_text("title: x\n", encoding="utf-8")

            with self.assertRaises(ModelHistoryError):
                physical_model_roots(repo)

    def test_manifest_maps_each_root_to_resolved_lastmod(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            for root in ("basic/plate", "components/rail"):
                path = repo / "models" / root
                path.mkdir(parents=True)
                (path / "model.yml").write_text("title: x\n", encoding="utf-8")
                (path / "ci.yml").write_text("schema: 1\n", encoding="utf-8")

            manifest = build_manifest(
                repo,
                source_commit="a" * 40,
                lastmod_resolver=lambda _repo, root: {
                    "basic/plate": "2026-11-20T10:00:00+00:00",
                    "components/rail": "2026-11-21T10:00:00+00:00",
                }[root],
            )

            self.assertEqual(manifest["schema"], 1)
            self.assertEqual(manifest["source_commit"], "a" * 40)
            self.assertEqual(
                manifest["roots"]["components/rail"],
                "2026-11-21T10:00:00+00:00",
            )

    def test_exact_ancestry_preserves_dates_and_excludes_unrelated_objects(self):
        def git(repo, *args):
            return subprocess.check_output(["git", "-C", str(repo), *args],
                                           stderr=subprocess.DEVNULL, text=True).strip()

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            origin, shallow = root / "origin", root / "shallow"
            origin.mkdir()
            shallow.mkdir()
            git(origin, "init")
            git(origin, "config", "user.name", "Test")
            git(origin, "config", "user.email", "test@example.invalid")
            model = origin / "models/box"
            model.mkdir(parents=True)
            (model / "model.yml").write_text("title: Box")
            (model / "ci.yml").write_text("schema: 1")
            git(origin, "add", ".")
            git(origin, "commit", "--date=2026-11-01T10:00:00+00:00", "-m", "model")
            old = git_head(origin)
            (origin / "renderer.txt").write_text("renderer")
            git(origin, "add", ".")
            git(origin, "commit", "--date=2026-11-02T10:00:00+00:00", "-m", "renderer")
            renderer = git_head(origin)
            expected = git_lastmod(origin, "box")
            git(origin, "checkout", "-b", "unrelated")
            (origin / "unrelated.txt").write_text("unrelated generated artifact")
            git(origin, "add", ".")
            git(origin, "commit", "-m", "unrelated")
            unrelated = git_head(origin)
            git(shallow, "init")
            git(shallow, "remote", "add", "origin", origin.as_uri())
            git(shallow, "fetch", "--depth=1", "--no-tags", "origin", renderer)
            git(shallow, "checkout", "--detach", renderer)
            self.assertEqual(git(shallow, "rev-parse", "--is-shallow-repository"), "true")
            stdout, stderr = StringIO(), StringIO()
            with redirect_stdout(stdout), redirect_stderr(stderr):
                restore_source_history(shallow, renderer)
            self.assertEqual(stdout.getvalue(), "")
            self.assertIn(f"Exact renderer ancestry: {renderer}", stderr.getvalue())
            self.assertEqual(git_lastmod(shallow, "box"), expected)
            self.assertEqual(git_head(shallow), renderer)
            self.assertEqual(git(shallow, "rev-parse", "--is-shallow-repository"), "false")
            git(shallow, "merge-base", "--is-ancestor", old, renderer)
            self.assertNotEqual(subprocess.run(
                ["git", "-C", str(shallow), "cat-file", "-e", unrelated+"^{commit}"],
                capture_output=True).returncode, 0)
            self.assertEqual(git(shallow, "for-each-ref", "--format=%(refname)"), "")

    def test_incomplete_or_wrong_history_is_refused(self):
        renderer = "a"*40
        with patch("cad_model_pages.history.git_head", return_value=renderer), \
                patch("cad_model_pages.history._git", side_effect=["true", "", "true"]):
            with self.assertRaisesRegex(ModelHistoryError, "remains shallow"):
                restore_source_history(Path("."), renderer)
        with patch("cad_model_pages.history.git_head", return_value="b"*40):
            with self.assertRaisesRegex(ModelHistoryError, "exact checkout"):
                restore_source_history(Path("."), renderer)


if __name__ == "__main__":
    unittest.main()
