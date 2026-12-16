"""Verify the TEST lifecycle notifier cannot write or execute candidate code."""
from pathlib import Path
import unittest

import yaml


class LifecycleWorkflowTests(unittest.TestCase):
    def setUp(self):
        self.text = Path(".github/workflows/test-publication.yml").read_text()
        self.workflow = yaml.safe_load(self.text)
        self.ci = yaml.safe_load(Path(".github/workflows/ci.yml").read_text())

    def test_notify_on_all_review_lifecycle_changes(self):
        trigger = self.workflow[True]["pull_request_target"]
        self.assertEqual(trigger["branches"], ["dev"])
        self.assertEqual(set(trigger["types"]), {"closed", "reopened", "synchronize", "edited"})
        self.assertEqual(set(self.workflow["jobs"]), {"notify"})
        self.assertNotIn("workflow_run", self.workflow[True])
        self.assertNotIn("publish-test", self.ci["jobs"])

    def test_notifier_never_writes_or_checks_out_candidate_source(self):
        self.assertEqual(self.workflow["permissions"], {"contents": "read", "actions": "write"})
        job = self.workflow["jobs"]["notify"]
        self.assertIn("head.repo.full_name == github.repository", job["if"])
        checkout = next(s for s in job["steps"] if s.get("uses") == "actions/checkout@v7")
        self.assertEqual(checkout["with"]["ref"], "main")
        self.assertFalse(checkout["with"]["persist-credentials"])
        self.assertIn("HEAD:.github/workflows/pages-publish.yml", self.text)
        self.assertIn("gh workflow run pages-publish.yml --ref main -f mode=reconcile-test", self.text)
        for forbidden in ("contents: write", "source-pr", "cad_model_build", "cad_model_pages",
                          "download-artifact", "github.event.pull_request.head.ref"):
            self.assertNotIn(forbidden, self.text)


if __name__ == "__main__":
    unittest.main()
