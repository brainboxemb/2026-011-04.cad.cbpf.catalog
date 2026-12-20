"""Test the write-once CI history path and exact attempt identity."""
import base64
import hashlib
import json
from pathlib import Path
import tempfile
import unittest
from urllib.error import HTTPError
from zipfile import ZipFile

from cad_model_pages.scope_auth import AuthorizationError
from cad_model_pages.scope_attempt import collect_attempt, write_once, read_evidence


class AttemptArchiveTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.sha = "a" * 40
        self.repo = {"id": 7, "full_name": "owner/catalog"}
        self.run = {"id": 11, "run_attempt": 2, "path": ".github/workflows/ci.yml",
                    "workflow_id": 9, "repository": self.repo, "head_repository": self.repo,
                    "head_branch": "issue/review", "head_sha": self.sha,
                    "status": "completed", "event": "pull_request",
                    "conclusion": "failure"}
        self.capture = {"schema": 1, "run_id": "11", "run_attempt": "2",
                        "source_sha": self.sha, "source_ref": "issue/review",
                        "selection": {"effective_targets": ["plate"]}}
        self.archive = self.root / "artifact.zip"
        with ZipFile(self.archive, "w") as archive:
            archive.writestr("build/ci-attempt.json", json.dumps(self.capture))
        self.artifact = {"id": 33, "name": f"cad-verification-{self.sha}-11-2",
                         "expired": False, "size_in_bytes": self.archive.stat().st_size,
                         "digest": "sha256:" + hashlib.sha256(self.archive.read_bytes()).hexdigest(),
                         "workflow_run": {"id": 11, "head_sha": self.sha,
                             "head_branch": "issue/review", "repository_id": 7,
                             "head_repository_id": 7}}

    def get(self, path):
        if path.endswith("/attempts/2"):
            return self.run
        if path.endswith("/workflows/ci.yml"):
            return {"id": 9}
        if "artifacts?" in path:
            return {"artifacts": [self.artifact]}
        raise AssertionError(path)

    def download(self, path, *, output):
        self.assertTrue(path.endswith("/artifacts/33/zip"))
        output.write_bytes(self.archive.read_bytes())

    def collect(self):
        return collect_attempt(repository="owner/catalog", run_id=11, attempt=2,
                               get=self.get, download=self.download)

    def test_exact_failed_attempt_preserves_capture(self):
        record = self.collect()
        self.assertEqual(record["capture"], self.capture)
        self.assertEqual(record["conclusion"], "failure")
        self.assertEqual(record["attempt"], 2)

    def test_expired_or_missing_artifact_is_not_execution_evidence(self):
        self.artifact["expired"] = True
        record = self.collect()
        self.assertIsNone(record["capture"])
        self.assertIsNone(record["plan"])

    def test_wrong_attempt_and_digest_are_rejected(self):
        self.run["run_attempt"] = 1
        with self.assertRaises(AuthorizationError):
            self.collect()
        self.run["run_attempt"] = 2
        self.artifact["digest"] = "sha256:" + "0" * 64
        with self.assertRaisesRegex(AuthorizationError, "digest mismatch"):
            self.collect()

    def test_write_once_is_idempotent_and_refuses_replacement(self):
        files = {}
        def api(repo, path, *, body=None):
            self.assertEqual(repo, "owner/catalog")
            if body is None:
                key = path.removesuffix("?ref=build")
                if key not in files:
                    raise HTTPError(path, 404, "missing", None, None)
                return {"content": files[key]}
            self.assertEqual(body["branch"], "build")
            self.assertNotIn(path, files)
            files[path] = body["content"]
        record = self.collect()
        path = write_once("owner/catalog", record, api=api)
        self.assertEqual(path, "ci-history/11/2.json")
        self.assertEqual(json.loads(base64.b64decode(files["contents/" + path])), record)
        self.assertEqual(write_once("owner/catalog", record, api=api), path)
        with self.assertRaisesRegex(AuthorizationError, "immutable"):
            write_once("owner/catalog", {**record, "conclusion": "success"}, api=api)


if __name__ == "__main__":
    unittest.main()
