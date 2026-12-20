"""Verify the TEST lifecycle signal has no credentials or candidate execution."""
from pathlib import Path
import unittest

import yaml


class LifecycleWorkflowTests(unittest.TestCase):
    def setUp(self):
        self.text = Path(".github/workflows/test-publication.yml").read_text()
        self.workflow = yaml.safe_load(self.text)
        self.ci = yaml.safe_load(Path(".github/workflows/ci.yml").read_text())
        self.publisher = yaml.safe_load(Path(".github/workflows/pages-publish.yml").read_text())

    def test_notify_on_all_review_lifecycle_changes(self):
        trigger = self.workflow[True]["pull_request"]
        self.assertEqual(trigger["branches"], ["dev"])
        self.assertEqual(set(trigger["types"]), {"closed", "reopened", "synchronize", "edited"})
        self.assertEqual(set(self.workflow["jobs"]), {"notify"})
        self.assertNotIn("pull_request_target", self.workflow[True])
        self.assertNotIn("workflow_run", self.workflow[True])
        self.assertNotIn("publish-test", self.ci["jobs"])

    def test_notifier_never_writes_or_checks_out_candidate_source(self):
        self.assertEqual(self.workflow["permissions"], {})
        job = self.workflow["jobs"]["notify"]
        self.assertIn("head.repo.full_name == github.repository", job["if"])
        self.assertNotIn("permissions", job)
        self.assertEqual(len(job["steps"]), 1)
        self.assertEqual(job["steps"][0]["run"], 'echo "Reconcile the current TEST review inventory."')
        for forbidden in ("contents: write", "actions: write", "actions/checkout",
                          "cad_model_build", "cad_model_pages", "GH_TOKEN", "download-artifact"):
            self.assertNotIn(forbidden, self.text)

    def test_trusted_writer_uses_signal_only_for_reconciliation(self):
        event = self.publisher[True]["workflow_run"]
        self.assertIn("TEST review lifecycle", event["workflows"])
        self.assertEqual(event["types"], ["completed"])
        publish, reconcile = (self.publisher["jobs"][name] for name in ("publish", "reconcile"))
        self.assertNotIn("test-publication.yml", publish["if"])
        self.assertIn("test-publication.yml", reconcile["if"])
        self.assertIn("github.event.workflow_run.event == 'pull_request'", reconcile["if"])
        self.assertIn("head_repository.full_name == github.repository", reconcile["if"])
        self.assertIn("github.ref == 'refs/heads/main'", reconcile["if"])
        self.assertIn("cad_model_pages.scope_publish", str(reconcile["steps"]))
        self.assertIn("--execute reconcile-test", str(reconcile["steps"]))


if __name__ == "__main__":
    unittest.main()
