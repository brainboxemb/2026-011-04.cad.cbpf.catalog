"""Exercise the exact artifact resolver, ZIP and static manifest as one reader."""
from copy import deepcopy
import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path
import shutil
import tempfile
import unittest
from unittest.mock import patch
from zipfile import ZipFile

from cad_model_pages.scope_auth import AuthorizationError
from cad_model_pages.scope_package import make_package
from cad_model_pages.scope_publish import (_require_trusted_checkout, publish_run,
                                           wait_for_completed_permanent)


class ScopePublishTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        site = self.root / "site"
        site.mkdir()
        (site / "index.html").write_text("test")
        self.sha = "a" * 40
        self.identity = {"scope": "test", "review": 502, "source": self.sha,
                         "renderer": self.sha, "build": None, "plan_sha256": "b" * 64}
        manifest = make_package(site, self.identity)
        self.archive = self.root / "artifact.zip"
        with ZipFile(self.archive, "w") as archive:
            archive.writestr("manifest.json", json.dumps(manifest))
            archive.write(site / "index.html", "site/index.html")
        repo = {"id": 7, "full_name": "owner/catalog"}
        owner = {"login": "owner"}
        self.pr = {"number": 502, "state": "open", "user": owner,
                   "head": {"ref": "issue/review", "sha": self.sha, "repo": repo},
                   "base": {"ref": "dev", "repo": repo}}
        self.responses = {
            "actions/runs/11": {"id": 11, "run_attempt": 2, "run_number": 18,
                "path": ".github/workflows/ci.yml", "workflow_id": 9,
                "repository": repo, "head_repository": repo, "head_branch": "issue/review",
                "head_sha": self.sha, "status": "completed", "event": "pull_request",
                "conclusion": "success", "actor": owner, "triggering_actor": owner,
                "pull_requests": [{"number": 502}]},
            "actions/workflows/ci.yml": {"id": 9, "path": ".github/workflows/ci.yml"},
            "actions/runs/11/artifacts?per_page=100": {"total_count": 1, "artifacts": [{
                "id": 33, "name": "cad-pages-v1-test-pr-502-11-2", "expired": False,
                "size_in_bytes": self.archive.stat().st_size,
                "digest": "sha256:" + hashlib.sha256(self.archive.read_bytes()).hexdigest(),
                "workflow_run": {"id": 11, "repository_id": 7, "head_repository_id": 7,
                                 "head_sha": self.sha, "head_branch": "issue/review"}}]},
            "actions/runs/11/attempts/2/jobs?per_page=100": {"total_count": 1, "jobs": [{
                "name": "pages-review", "run_id": 11, "run_attempt": 2,
                "head_sha": self.sha, "status": "completed", "conclusion": "success",
                "steps": [{"name": "Upload static Pages package", "status": "completed",
                           "conclusion": "success"}]}]},
            "pulls/502": self.pr}

    def get(self, path):
        return deepcopy(self.responses[path.removeprefix("/repos/owner/catalog/")])

    def download(self, path, *, output):
        self.assertEqual(path, "/repos/owner/catalog/actions/artifacts/33/zip")
        shutil.copyfile(self.archive, output)

    def run_package(self, download=None):
        return publish_run(repository="owner/catalog", run_id=11, attempt=2,
                           renderer=self.sha, execute=False, get=self.get,
                           download=download or self.download)

    def test_verified_dry_run_never_writes(self):
        with patch("cad_model_pages.scope_publish.publish_scope") as publish:
            self.assertEqual(self.run_package(), self.identity)
            publish.assert_not_called()

    def test_live_test_package_passes_index_metadata_to_single_writer(self):
        with (patch("cad_model_pages.scope_publish._require_trusted_checkout"),
              patch("cad_model_pages.scope_publish.publish_scope", return_value="commit") as publish,
              patch("cad_model_pages.scope_publish.sync_test_index") as reconcile):
            result = publish_run(repository="owner/catalog", run_id=11, attempt=2,
                                 renderer=self.sha, execute=True, get=self.get,
                                 download=self.download)
        self.assertEqual(result, "commit")
        publish.assert_called_once()
        reconcile.assert_not_called()
        self.assertEqual(publish.call_args.kwargs["repository"], "owner/catalog")
        self.assertEqual(publish.call_args.kwargs["get_review"](502), self.pr)

    def test_pr_closed_during_download_is_refused(self):
        def closed(path, *, output):
            self.download(path, output=output)
            self.pr["state"] = "closed"
        with patch("cad_model_pages.scope_publish.publish_scope") as publish:
            with self.assertRaises(AuthorizationError):
                self.run_package(download=closed)
            publish.assert_not_called()


class WriterEnvironmentTests(unittest.TestCase):
    def test_writer_cli_starts_without_third_party_packages(self):
        # The trusted write job installs Python, not the renderer dependencies.
        root = Path(__file__).resolve().parents[1] / "src"
        code = ("import sys; sys.path.insert(0, " + repr(str(root)) + "); "
                "from cad_model_pages.scope_publish import main; "
                "assert 'yaml' not in sys.modules; main(['--help'])")
        completed = subprocess.run([sys.executable, "-I", "-S", "-c", code],
                                   capture_output=True, text=True)
        self.assertEqual(completed.returncode, 0, completed.stderr)
        self.assertIn("completed-run", completed.stdout)
        self.assertIn("reconcile-test", completed.stdout)


class TrustedCheckoutTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.repo = Path(tmp.name)
        self.git("init", "-q")
        self.git("config", "user.name", "Test")
        self.git("config", "user.email", "test@example.invalid")
        self.inputs = ("ci.yml", "site/content.md", "modules/pages/src/writer.py",
                       ".github/workflows/pages-publish.yml")
        for name in self.inputs:
            path = self.repo / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text("accepted")
        self.git("add", ".")
        self.git("commit", "-qm", "accepted publisher")
        self.sha = self.git("rev-parse", "HEAD")
        self.context = {"GITHUB_REPOSITORY": "owner/catalog", "GITHUB_REF": "refs/heads/main",
                        "GITHUB_SHA": self.sha}

    def git(self, *args):
        return subprocess.check_output(
            ["git", "-C", str(self.repo), *args], text=True,
            stderr=subprocess.PIPE).strip()

    def authorize(self, *, context=None, remote=None):
        actual = subprocess.check_output

        def command(args, *a, **kw):
            if args[:2] == ["git", "ls-remote"]:
                return f"{remote or self.sha}\trefs/heads/main\n"
            return actual(args, *a, **kw)

        with (patch.dict(os.environ, self.context if context is None else context, clear=True),
              patch("cad_model_pages.scope_publish.subprocess.check_output", side_effect=command)):
            _require_trusted_checkout("owner/catalog", self.repo)

    def test_clean_main_is_accepted_and_other_ref_or_sha_refused(self):
        self.authorize()
        for changed in ({"GITHUB_REF": "refs/heads/dev"}, {"GITHUB_SHA": "b" * 40}):
            with self.subTest(changed=changed), self.assertRaises(AuthorizationError):
                self.authorize(context={**self.context, **changed})
        with self.assertRaisesRegex(AuthorizationError, "revision has moved"):
            self.authorize(remote="b" * 40)

    def test_dirty_trusted_inputs_refused(self):
        for name in self.inputs:
            with self.subTest(path=name):
                (self.repo / name).write_text("dirty")
                with self.assertRaisesRegex(AuthorizationError, "input is not clean"):
                    self.authorize()
                self.git("restore", "--", name)


class PermanentNotificationTests(unittest.TestCase):
    def setUp(self):
        repo = {"full_name": "owner/catalog"}
        self.sha = "a" * 40
        self.row = {"id": 11, "run_attempt": 2, "head_sha": self.sha,
                    "path": ".github/workflows/pages.yml", "event": "workflow_dispatch",
                    "head_branch": "dev", "repository": repo, "head_repository": repo,
                    "status": "in_progress"}

    def wait(self, get, **kwargs):
        return wait_for_completed_permanent(get=get, repository="owner/catalog",
                                            run_id=11, attempt=2, renderer=self.sha,
                                            **kwargs)

    def test_waits_for_exact_permanent_attempt(self):
        rows = [self.row, {**self.row, "status": "completed"}]
        def get(path):
            self.assertEqual(path, "/repos/owner/catalog/actions/runs/11")
            return rows.pop(0)
        pauses = []
        self.wait(get, pause=pauses.append)
        self.assertEqual(pauses, [2])
        self.assertEqual(rows, [])

    def test_refuses_changed_attempt_or_nonpermanent_notification(self):
        for changed in ({"run_attempt": 3}, {"head_sha": "b" * 40},
                        {"path": ".github/workflows/ci.yml"}, {"event": "pull_request"},
                        {"head_branch": "issue/review"}, {"head_repository": None}):
            with self.subTest(changed=changed), self.assertRaises(AuthorizationError):
                self.wait(lambda _: {**self.row, **changed}, timeout=0)

    def test_bounded_wait_refuses_unfinished_run(self):
        with self.assertRaisesRegex(AuthorizationError, "did not finish"):
            self.wait(lambda _: self.row, timeout=0)

    def test_completed_run_still_uses_normal_authorization(self):
        with (patch("cad_model_pages.scope_publish.wait_for_completed_permanent") as wait,
              patch("cad_model_pages.scope_publish.resolve_run", return_value=None) as resolve):
            self.assertIsNone(publish_run(repository="owner/catalog", run_id=11,
                              attempt=2, renderer=self.sha, execute=False,
                              wait_for_completion=True, get=lambda _: self.row))
            wait.assert_called_once()
            resolve.assert_called_once()


if __name__ == "__main__":
    unittest.main()
