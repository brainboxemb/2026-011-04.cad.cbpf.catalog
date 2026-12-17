"""Distribution tests use a real bare Git remote and an isolated release service."""
import json
from pathlib import Path
import subprocess
import tempfile
import unittest
from zipfile import ZipFile

import yaml

from cad_model_build.release import ReleaseError, file_inventory
from cad_model_ci.release_distribution import archive_package, distribute, resolve_package


class FakeReleaseService:
    def __init__(self):
        self.release = None
        self.data = None
        self.calls = []
        self.fail_upload = False

    def find(self, tag):
        if self.release and self.release["tag_name"] == tag:
            return self.release
        return None

    def create_draft(self, tag, commit, owner, version):
        self.calls.append("create")
        self.release = {"tag_name": tag, "draft": True, "prerelease": False, "assets": []}

    def upload(self, tag, archive):
        self.calls.append("upload")
        if self.fail_upload:
            raise RuntimeError("interrupted upload")
        self.data = archive.read_bytes()
        self.release["assets"] = [{"name": archive.name, "size": len(self.data), "state": "uploaded"}]

    def download(self, tag, name, directory):
        (directory / name).write_bytes(self.data)

    def publish(self, tag):
        self.calls.append("publish")
        self.release["draft"] = False


class DistributionTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        self.repo = self.root / "source"
        self.repo.mkdir()
        self.git("init", "-b", "main")
        self.git("config", "user.name", "Release fixture")
        self.git("config", "user.email", "fixture@example.invalid")
        (self.repo / "source.py").write_text("# main")
        self.git("add", ".")
        self.git("commit", "-m", "source")
        self.git("switch", "--orphan", "release")
        self.remote = self.root / "remote.git"
        subprocess.run(["git", "init", "--bare", str(self.remote)], check=True, capture_output=True)
        self.git("remote", "add", "origin", str(self.remote))
        self.first = self.package("1.0.0")
        self.second = self.package("1.1.0")
        self.git("push", "origin", "main", "release")
        self.service = FakeReleaseService()

    def git(self, *args):
        return subprocess.run(["git", "-C", str(self.repo), *args], check=True,
                              capture_output=True, text=True).stdout.strip()

    def package(self, version):
        directory = self.repo / "models/box" / version
        directory.mkdir(parents=True)
        (directory / "source").mkdir()
        (directory / "source/model.py").write_bytes(b"# model\n")
        (directory / "source/model.py").chmod(0o755)
        (directory / "model.step").write_bytes(version.encode())
        manifest = {"schema": 1, "channel": "stable", "owner": "box", "version": version,
                    "source_commit": "a" * 40, "build_commit": "b" * 40,
                    "qualification_verification": "full", "files": file_inventory(directory)}
        (directory / "manifest.json").write_text(json.dumps(manifest))
        self.git("add", ".")
        self.git("commit", "-m", version)
        return self.git("rev-parse", "HEAD")

    def distribute(self, version="1.0.0"):
        return distribute(repo=self.repo, owner="box", version=version, service=self.service)

    def test_archive_uses_introducing_commit_and_exact_package(self):
        self.assertEqual(resolve_package(self.repo, "box", "1.0.0"), self.first)
        first, archive = archive_package(self.repo, "box", "1.0.0", self.root / "out")
        self.assertEqual(first, self.first)
        previous = archive.read_bytes()
        self.assertEqual(archive_package(self.repo, "box", "1.0.0", self.root / "out"),
                         (first, archive))
        self.assertEqual(previous, archive.read_bytes())
        with ZipFile(archive) as zip_file:
            self.assertEqual(set(zip_file.namelist()), {"manifest.json", "model.step", "source/model.py"})
            self.assertEqual(zip_file.read("model.step"), b"1.0.0")
            self.assertEqual(zip_file.getinfo("source/model.py").external_attr >> 16, 0o100755)

    def test_publish_and_identical_retry_preserve_all_branches(self):
        before = self.git("ls-remote", "--heads", "origin")
        result = self.distribute()
        self.assertEqual(result, {"commit": self.first, "tag": "cad-box-v1.0.0", "asset": "box-1.0.0.zip"})
        self.assertEqual(self.service.calls, ["create", "upload", "publish"])
        self.assertFalse(self.service.release["draft"])
        self.assertEqual(self.distribute(), result)
        self.assertEqual(self.service.calls, ["create", "upload", "publish"])
        self.assertEqual(self.git("ls-remote", "--heads", "origin"), before)
        self.assertEqual(self.git("ls-remote", "--refs", "origin", "refs/tags/cad-box-v1.0.0"),
                         f"{self.first}\trefs/tags/cad-box-v1.0.0")
        self.assertEqual(self.git("status", "--porcelain"), "")

    def test_automatic_distribution_requires_published_package_history(self):
        main = self.git("rev-parse", "main")
        with self.assertRaisesRegex(ReleaseError, "not in published package history"):
            distribute(repo=self.repo, owner="box", version="1.0.0",
                       service=self.service, expected_release=main)
        self.assertEqual(self.service.calls, [])
        self.assertEqual(self.git("ls-remote", "--tags", "origin"), "")
        result = distribute(repo=self.repo, owner="box", version="1.0.0",
                            service=self.service, expected_release=self.second)
        self.assertEqual(result["commit"], self.first)

    def test_interrupted_upload_can_resume_without_new_tag_or_release(self):
        self.service.fail_upload = True
        with self.assertRaisesRegex(RuntimeError, "interrupted"):
            self.distribute()
        self.assertTrue(self.service.release["draft"])
        self.service.fail_upload = False
        self.distribute()
        self.assertEqual(self.service.calls, ["create", "upload", "upload", "publish"])

    def test_existing_asset_with_same_size_but_wrong_bytes_is_rejected(self):
        self.distribute()
        self.service.data = b"x" * len(self.service.data)
        with self.assertRaisesRegex(ReleaseError, "differs from expected bytes"):
            self.distribute()
        self.assertEqual(self.service.calls, ["create", "upload", "publish"])

    def test_existing_wrong_tag_refused_without_service_write(self):
        self.git("push", "origin", f"{self.second}:refs/tags/cad-box-v1.0.0")
        with self.assertRaisesRegex(ReleaseError, "different commit"):
            self.distribute()
        self.assertEqual(self.service.calls, [])

    def test_changed_release_tree_refused(self):
        (self.repo / "models/box/1.0.0/model.step").write_bytes(b"tampered")
        self.git("add", ".")
        self.git("commit", "-m", "modified old package")
        self.git("push", "origin", "release")
        with self.assertRaisesRegex(ReleaseError, "history changed"):
            self.distribute()
        self.assertEqual(self.service.calls, [])

    def test_missing_release_refused(self):
        with self.assertRaisesRegex(ReleaseError, "missing"):
            self.distribute("9.0.0")
        self.assertEqual(self.service.calls, [])

    def test_corrupt_initial_manifest_is_refused(self):
        self.git("switch", "--orphan", "bad")
        directory = self.repo / "models/box/2.0.0"
        directory.mkdir(parents=True)
        (directory / "manifest.json").write_text("{}")
        self.git("add", ".")
        self.git("commit", "-m", "bad package")
        self.git("push", "--force", "origin", "bad:release")
        with self.assertRaisesRegex(ReleaseError, "differs from its manifest"):
            self.distribute("2.0.0")
        self.assertEqual(self.service.calls, [])


class DistributionWorkflowTests(unittest.TestCase):
    def test_manual_confirmed_owner_only_distribution(self):
        workflow = yaml.safe_load(Path(".github/workflows/release-distribution.yml").read_text())
        self.assertEqual(set(workflow[True]), {"workflow_dispatch"})
        self.assertEqual(workflow["permissions"], {"contents": "read"})
        self.assertEqual(workflow["concurrency"]["group"], "cad-stable-release")
        self.assertFalse(workflow["concurrency"]["cancel-in-progress"])
        self.assertEqual(set(workflow["jobs"]), {"distribute", "refresh-pages"})
        job = workflow["jobs"]["distribute"]
        self.assertEqual(job["permissions"], {"contents": "write"})
        for guard in ("github.event_name == 'workflow_dispatch'", "github.ref == 'refs/heads/main'",
                      "github.actor == github.repository_owner",
                      "github.triggering_actor == github.repository_owner", "inputs.confirm == true"):
            self.assertIn(guard, job["if"])
        self.assertIn("cad_model_ci.release_workflow distribute", str(job["steps"]))
        self.assertEqual(job["steps"][0]["with"]["fetch-depth"], 1)
        self.assertFalse(job["steps"][0]["with"]["fetch-tags"])
        self.assertNotIn("cad_model_ci.release_publish", str(job["steps"]))
        refresh = workflow["jobs"]["refresh-pages"]
        self.assertEqual(refresh["needs"], "distribute")
        self.assertIn("needs.distribute.result == 'success'", refresh["if"])
        self.assertEqual(refresh["permissions"], {"contents": "read", "actions": "write"})
        self.assertIn("gh workflow run pages.yml", str(refresh["steps"]))
