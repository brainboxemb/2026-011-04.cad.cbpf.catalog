"""Release package file-safety tests, independent of CAD execution."""
from pathlib import Path
import subprocess
import tempfile
import unittest

from cad_model_build.config import discover_models, load_project
from cad_model_build.release import (
    GitSnapshot, ReleaseError, dependency_closure, source_paths, stage_package,
    package_license_policy,
)
from test_config import write_project, write_source


class ReleasePackageTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        self.repo = self.root / "repo"
        self.repo.mkdir()
        self.git("init", "-b", "main")
        self.git("config", "user.name", "Release Test")
        self.git("config", "user.email", "release@example.invalid")
        write_project(self.repo)
        for name in ("selected", "unrelated"):
            model = self.repo / "models" / name
            write_source(model, "cbpf/model.py")
            (model / "ci.yml").write_text(
                f"schema: 1\nid: {name}\nbuilder: forge\nsource: cbpf/model.py\n")
        module = self.repo / "modules/build"
        module.mkdir(parents=True)
        (module / "pyproject.toml").write_text("# fixture\n")
        self.source = self.commit("source")

    def git(self, *args):
        return subprocess.check_output(["git", "-C", str(self.repo), *args],
                                       stderr=subprocess.STDOUT).decode().strip()

    def commit(self, msg):
        self.git("add", "-A")
        self.git("commit", "-m", msg)
        return self.git("rev-parse", "HEAD")

    def test_snapshot_uses_original_blob_not_dirty_checkout(self):
        path = "models/selected/cbpf/model.py"
        (self.repo / path).write_text("dirty")
        target = self.root / "copy.py"
        GitSnapshot(self.repo, self.source).copy(path, target)
        self.assertEqual(target.read_bytes(), b"object()\n")

    def test_snapshot_rejects_symlink_and_lfs_pointer(self):
        model = self.repo / "models/selected"
        (model / "link").symlink_to("ci.yml")
        (model / "pointer").write_text("version https://git-lfs.github.com/spec/v1\n")
        sha = self.commit("unsupported inputs")
        snapshot = GitSnapshot(self.repo, sha)
        for path, error in (("link", "not a regular Git file"),
                            ("pointer", "unresolved Git LFS pointer")):
            with self.subTest(path=path), self.assertRaisesRegex(ReleaseError, error):
                snapshot.copy(f"models/selected/{path}", self.root / path)

    def test_source_closure_rejects_undeclared_external_watch(self):
        path = self.repo / "models/selected/ci.yml"
        path.write_text(path.read_text() + "watch: [models/unrelated/cbpf/model.py]\n")
        sha = self.commit("external watch")
        project = load_project(self.repo)
        models = discover_models(self.repo, project)
        selected = dependency_closure("selected", models)
        with self.assertRaisesRegex(ReleaseError, "unpackaged watched"):
            source_paths(GitSnapshot(self.repo, sha), project, selected, self.repo)

    def test_license_policy_is_optional_for_historical_sources(self):
        package = self.root / "package"
        source = package / "source"
        source.mkdir(parents=True)
        self.assertIsNone(package_license_policy(package))
        catalog = Path(__file__).resolve().parents[3]
        (source / "LICENSE.policy.json").write_bytes(
            (catalog / "LICENSE.policy.json").read_bytes())
        with self.assertRaisesRegex(ReleaseError, "incomplete"):
            package_license_policy(package)
        (source / "LICENSE.md").write_bytes((catalog / "LICENSE.md").read_bytes())
        self.assertEqual(package_license_policy(package)["designs"]["spdx"],
                         "CC-BY-NC-SA-4.0")

    def test_failed_writer_leaves_no_version_or_lock(self):
        def writer(package):
            (package / "partial").write_text("incomplete")
            raise RuntimeError("failed writer")
        out = self.root / "out"
        with self.assertRaisesRegex(RuntimeError, "failed writer"):
            stage_package(repo=self.repo, output=out, owner_id="selected",
                          version="0.1.0-exp.1", writer=writer)
        self.assertEqual(list((out / "models/selected").iterdir()), [])

    def test_stage_rejects_nonexperimental_versions_and_unsafe_output(self):
        out = self.root / "out"
        for owner, version, output in (
            ("../selected", "0.1.0-exp.1", out),
            ("selected", "../version", out),
            ("selected", "1.0.0", out),
            ("selected", "0.1.0-exp.1", self.repo / "output"),
        ):
            with self.subTest(owner=owner, version=version, output=output), self.assertRaises(ReleaseError):
                stage_package(repo=self.repo, output=output, owner_id=owner,
                              version=version, writer=lambda package: None)


if __name__ == "__main__":
    unittest.main()
