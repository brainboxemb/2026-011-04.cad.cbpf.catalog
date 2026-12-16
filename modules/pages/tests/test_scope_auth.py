"""Independent GitHub API response fixtures for the trusted routing policy."""
from copy import deepcopy
import unittest

from cad_model_pages.scope_auth import AuthorizationError, bind_manifest, resolve_run


class ScopeAuthTests(unittest.TestCase):
    repository = "owner/catalog"
    sha = "a" * 40

    def fixture(self, test=False):
        root = "/repos/" + self.repository
        repo = {"id": 7, "full_name": self.repository}
        owner = {"login": "owner"}
        path = ".github/workflows/ci.yml" if test else ".github/workflows/pages.yml"
        branch = "issue/review" if test else "exp"
        self.run = {"id": 11, "run_attempt": 2, "run_number": 18, "path": path,
                    "workflow_id": 9, "repository": repo, "head_repository": repo,
                    "head_branch": branch, "head_sha": self.sha, "status": "completed",
                    "event": "pull_request" if test else "workflow_dispatch",
                    "conclusion": "failure" if test else "success",
                    "actor": owner, "triggering_actor": owner}
        self.artifacts = {"total_count": 1, "artifacts": [{
            "id": 33, "name": ("cad-pages-v1-test-pr-502-11-2" if test
                               else "cad-pages-v1-exp-11-2"),
            "size_in_bytes": 1000, "digest": "sha256:" + "f" * 64, "expired": False,
            "workflow_run": {"id": 11, "head_sha": self.sha, "head_branch": branch,
                             "repository_id": 7, "head_repository_id": 7},
        }]}
        self.jobs = {"total_count": 1, "jobs": [{
            "name": "pages-review" if test else "pages-render", "run_id": 11,
            "run_attempt": 2, "head_sha": self.sha, "status": "completed",
            "conclusion": "success",
            "steps": [{"name": "Upload static Pages package",
                       "status": "completed", "conclusion": "success"}],
        }]}
        self.pr = {"number": 502, "state": "open", "user": owner,
                   "head": {"ref": branch, "sha": self.sha, "repo": repo},
                   "base": {"ref": "dev", "repo": repo}}
        self.data = {
            root + "/actions/runs/11": self.run,
            root + "/actions/workflows/" + path.rsplit("/", 1)[1]: {"id": 9, "path": path},
            root + "/actions/runs/11/artifacts?per_page=100": self.artifacts,
            root + "/actions/runs/11/attempts/2/jobs?per_page=100": self.jobs,
            root + "/pulls/502": self.pr,
        }

    def resolve(self):
        return resolve_run(get=lambda path: deepcopy(self.data[path]),
                           repository=self.repository, run_id=11, attempt=2, renderer=self.sha)

    def test_permanent_route_and_binding(self):
        self.fixture()
        request = self.resolve()
        self.assertEqual((request["scope"], request["review"]), ("exp", None))
        self.assertEqual(request["artifact_digest"], "sha256:" + "f" * 64)
        self.assertEqual(request["artifact_size"], 1000)
        self.assertEqual(request["run"], {"workflow": 9, "id": 11, "number": 18,
                                         "attempt": 2, "artifact": 33})
        identity = {"scope": "exp", "review": None, "source": "b" * 40,
                    "renderer": self.sha, "build": "c" * 40, "plan_sha256": "d" * 64}
        manifest = {"schema": 1, "identity": identity, "files": {}}
        self.assertEqual(bind_manifest(request, manifest), identity)
        with self.assertRaises(AuthorizationError):
            bind_manifest(request, {**manifest, "identity": {**identity, "scope": "main"}})

    def test_failed_verification_review_can_publish(self):
        self.fixture(test=True)
        request = self.resolve()
        self.assertEqual((request["scope"], request["review"], request["source_ref"]),
                         ("test", 502, "issue/review"))
        identity = {"scope": "test", "review": 502, "source": self.sha,
                    "renderer": self.sha, "build": None, "plan_sha256": "d" * 64}
        manifest = {"schema": 1, "identity": identity, "files": {}}
        self.assertEqual(bind_manifest(request, manifest), identity)
        for changes in ({"review": 501}, {"build": "c" * 40}):
            with self.assertRaises(AuthorizationError):
                bind_manifest(request, {**manifest, "identity": {**identity, **changes}})

    def test_stale_foreign_or_wrong_workflow_refused(self):
        for changes in ({"run_attempt": 3}, {"head_sha": "b" * 40},
                        {"head_repository": {"id": 8, "full_name": "other/catalog"}},
                        {"workflow_id": 8}):
            self.fixture()
            self.run.update(changes)
            with self.subTest(changes=changes), self.assertRaises(AuthorizationError):
                self.resolve()

    def test_review_must_be_current_and_owner_authorized(self):
        for changes in ({"state": "closed"}, {"user": {"login": "other"}},
                        {"head": {"ref": "issue/review", "sha": "b" * 40}},
                        {"base": {"ref": "main"}}):
            self.fixture(test=True)
            self.pr.update(changes)
            with self.subTest(changes=changes), self.assertRaises(AuthorizationError):
                self.resolve()
        self.fixture(test=True)
        self.run["triggering_actor"] = {"login": "other"}
        with self.assertRaises(AuthorizationError):
            self.resolve()

    def test_artifact_origin_and_job_must_match(self):
        self.fixture()
        self.artifacts["artifacts"][0]["workflow_run"]["id"] = 99
        with self.assertRaises(AuthorizationError):
            self.resolve()
        self.fixture()
        self.artifacts["artifacts"][0].pop("digest")
        with self.assertRaises(AuthorizationError):
            self.resolve()
        self.fixture()
        self.jobs["jobs"][0]["steps"][0]["conclusion"] = "failure"
        with self.assertRaises(AuthorizationError):
            self.resolve()

    def test_absent_package_is_noop_ambiguous_is_rejected(self):
        self.fixture()
        self.artifacts.update(total_count=0, artifacts=[])
        self.assertIsNone(self.resolve())
        self.fixture()
        self.artifacts["artifacts"].append(deepcopy(self.artifacts["artifacts"][0]))
        self.artifacts["total_count"] = 2
        with self.assertRaises(AuthorizationError):
            self.resolve()


if __name__ == "__main__":
    unittest.main()
