"""Exercise the existing DEV dispatch adapter with exact publication evidence."""
from pathlib import Path
import unittest
from unittest.mock import patch

from cad_model_build.config import ForgePin, ProjectConfig, SolidCraftPin
from cad_model_build.input_changes import InputChange
from cad_model_ci.items import PythonModule
from cad_model_ci.workflow import report_only_pages_current


class ReportOnlyPagesTests(unittest.TestCase):
    def setUp(self):
        self.target, self.parent, self.renderer = "a"*40, "b"*40, "c"*40
        self.refs = {"refs/heads/dev": self.target, "refs/heads/build": "d"*40,
                     "refs/heads/gh-pages": "e"*40}
        self.receipt = {"schema": 1, "namespace": "dev",
                        "renderer_commit": self.renderer,
                        "source_commit": self.parent, "plan_source_sha": self.parent,
                        "build_commit": self.refs["refs/heads/build"],
                        "release_commit": None, "plan_sha256": "f"*64}
        self.deployment = {"id": 123, "path": "dynamic/pages/pages-build-deployment",
                           "head_sha": self.refs["refs/heads/gh-pages"],
                           "head_branch": "gh-pages", "status": "completed",
                           "conclusion": "success"}
        self.changes = (InputChange("docs/dhf/history/reviews/review.md", "M"),)
        self.project = ProjectConfig("main", "dev", "build",
                                     ForgePin("owner/forge", "pin"),
                                     SolidCraftPin("image:v1", "0.61.0"),
                                     Path("models"), Path("build"))
        self.modules = (PythonModule("ci", Path("modules/ci")),)

    def check(self, *, branch="dev", event="push", actor="", requested_sha="",
              changed=None, refs=None, api=None):
        with (patch("cad_model_ci.workflow.load_project", return_value=self.project),
              patch("cad_model_ci.workflow.source_sha", return_value=self.target),
              patch("cad_model_ci.workflow.subprocess.check_output", return_value=self.parent),
              patch("cad_model_ci.workflow.discover_modules", return_value=self.modules),
              patch("cad_model_ci.workflow.discover_models", return_value=()),
              patch("cad_model_ci.workflow.regular_ancestor_changes",
                    side_effect=changed or (lambda *a: self.changes)),
              patch("cad_model_ci.workflow._publication_refs",
                    side_effect=refs or (lambda *a: self.refs)),
              patch("cad_model_ci.workflow._pages_api",
                    side_effect=api or [self.receipt, {"workflow_runs": [self.deployment]}])):
            return report_only_pages_current(Path("."), branch, event=event,
                                             repository="owner/catalog", actor=actor,
                                             requested_sha=requested_sha)

    def test_current_deployed_scope_retained(self):
        self.assertTrue(self.check())

    def test_exact_merge_policy_dispatch_uses_same_proof(self):
        self.assertTrue(self.check(event="workflow_dispatch", actor="github-actions[bot]",
                                   requested_sha=self.target))
        self.assertFalse(self.check(event="workflow_dispatch", actor="github-actions[bot]"))
        self.assertFalse(self.check(event="workflow_dispatch", actor="owner",
                                    requested_sha=self.target))

    def test_manual_dispatch_and_other_branches_never_skip(self):
        self.assertFalse(self.check(event="workflow_dispatch"))
        self.assertFalse(self.check(branch="main"))
        self.assertFalse(self.check(branch="exp"))

    def test_mixed_push_or_older_renderer_with_changed_input(self):
        code = (InputChange("site/hugo.yaml", "M"),)
        self.assertFalse(self.check(changed=lambda *a: code))
        self.assertFalse(self.check(changed=[self.changes, code]))
        self.assertFalse(self.check(changed=[self.changes, None]))
        self.assertFalse(self.check(changed=lambda *a: None))

    def test_watch_overrides_report_classification(self):
        self.modules = (PythonModule("ci", Path("modules/ci"),
                                     watch=(self.changes[0].path,)),)
        self.assertFalse(self.check())

    def test_missing_stale_or_invalid_publication(self):
        for key, value in (("namespace", "main"), ("schema", 2),
                           ("build_commit", "1"*40), ("source_commit", "2"*40),
                           ("plan_sha256", ""), ("renderer_commit", None),
                           ("release_commit", "3"*40)):
            with self.subTest(key=key):
                self.assertFalse(self.check(api=[{**self.receipt, key: value},
                                                  {"workflow_runs": [self.deployment]}]))
        self.assertFalse(self.check(api=OSError("unavailable")))

    def test_release_or_moved_ref_retains_dispatch(self):
        for ref in ("dev", "build", "gh-pages"):
            moved = {**self.refs, f"refs/heads/{ref}": "1"*40}
            self.assertFalse(self.check(refs=[self.refs, moved]))
        self.assertFalse(self.check(refs=lambda *a: {
            **self.refs, "refs/heads/release": "1"*40}))

    def test_deployment_must_have_succeeded_for_exact_scope(self):
        for key, value in (("head_sha", "1"*40), ("status", "in_progress"),
                           ("conclusion", "failure"), ("path", "other")):
            with self.subTest(key=key):
                self.assertFalse(self.check(api=[
                    self.receipt, {"workflow_runs": [{**self.deployment, key: value}]}]))
        self.assertFalse(self.check(api=[self.receipt, {"workflow_runs": []}]))
        failed_retry = {**self.deployment, "id": 124, "conclusion": "failure"}
        self.assertFalse(self.check(api=[self.receipt, {
            "workflow_runs": [self.deployment, failed_retry]}]))


if __name__ == "__main__":
    unittest.main()
