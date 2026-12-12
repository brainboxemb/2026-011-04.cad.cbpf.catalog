"""Verify the TEST publication workflow without building CAD models."""
from pathlib import Path
import unittest

import yaml


class TestPublicationWorkflowTests(unittest.TestCase):
    def setUp(self):
        self.text = Path(".github/workflows/test-publication.yml").read_text()
        self.workflow = yaml.safe_load(self.text)
        self.ci = yaml.safe_load(Path(".github/workflows/ci.yml").read_text())

    def test_only_one_manual_owner_route(self):
        self.assertEqual(set(self.workflow[True]), {"workflow_dispatch"})
        inputs = self.workflow[True]["workflow_dispatch"]["inputs"]
        self.assertEqual(set(inputs), {"review_pr", "review_run", "review_attempt", "source_sha"})
        self.assertTrue(all(v["required"] is True and v["type"] == "string"
                            for v in inputs.values()))
        self.assertEqual(set(self.workflow["jobs"]), {"publish-test"})
        self.assertNotIn("publish-test", self.ci["jobs"])
        self.assertEqual(self.ci[True]["workflow_dispatch"]["inputs"]["mode"]["options"],
                         ["build", "qualification"])
        self.assertEqual(self.workflow["permissions"], {"contents": "read"})
        self.assertNotRegex(self.text, r"uses: [^\s]+@[0-9a-f]{40}")

    def test_publication_is_separate_from_pr_execution(self):
        jobs = self.ci["jobs"]
        job = self.workflow["jobs"]["publish-test"]
        # Exact conjunction: no alternate route for a collaborator or a rerun.
        self.assertEqual(" ".join(job["if"].split()),
                         "github.event_name == 'workflow_dispatch' && "
                         "github.ref == 'refs/heads/main' && "
                         "github.actor_id == github.repository_owner_id && "
                         "github.triggering_actor == github.repository_owner")
        self.assertEqual(job["concurrency"],
                         {"group": "cad-test-output", "cancel-in-progress": False})
        self.assertEqual(job["permissions"],
                         {"contents": "write", "actions": "write", "pull-requests": "read"})
        self.assertNotIn("needs", job)
        self.assertEqual(jobs["verify"]["permissions"], {"contents": "read", "actions": "read"})
        steps = job["steps"]
        checkouts = [s for s in steps if s.get("uses") == "actions/checkout@v7"]
        self.assertEqual(len(checkouts), 2)
        self.assertEqual(checkouts[0]["with"]["ref"], "${{ github.sha }}")
        self.assertEqual(checkouts[0]["with"]["path"], "source-main")
        self.assertEqual(checkouts[1]["with"]["ref"], "${{ steps.review.outputs.source_sha }}")
        self.assertEqual(checkouts[1]["with"]["path"], "source-pr")
        self.assertFalse(checkouts[1]["with"]["persist-credentials"])
        for name in ("Resolve approved TEST request", "Validate and stage the candidate",
                     "Publish rolling test scope", "Dispatch Pages"):
            self.assertEqual(next(s for s in steps if s.get("name") == name)["working-directory"],
                             "source-main")
        self.assertFalse(any(s.get("working-directory") == "source-pr" for s in steps))
        publish = next(s for s in steps if s.get("name") == "Publish rolling test scope")
        dispatch = next(s for s in steps if s.get("name") == "Dispatch Pages")
        self.assertLess(steps.index(publish), steps.index(dispatch))
        self.assertEqual(dispatch["if"], "success()")
        self.assertEqual(dispatch["run"], "gh workflow run pages.yml --ref main")
        self.assertIn("--namespace test", publish["run"])
        self.assertIn("--full", publish["run"])
        self.assertIn("--publisher-repo .", publish["run"])
        self.assertIn("--repo ../source-pr", publish["run"])
        self.assertNotIn("Run selected project items", self.text)
        self.assertNotIn("python -m cad_model_ci\n", self.text)
        upload = next(s for s in jobs["verify"]["steps"]
                      if s.get("name") == "Upload rolling test candidate")
        self.assertEqual(upload["with"]["name"],
                         "cad-test-output-pr-${{ github.event.pull_request.number }}-${{ github.run_id }}-${{ github.run_attempt }}")
        download = next(s for s in steps if s.get("uses") == "actions/download-artifact@v7")
        self.assertEqual(download["with"]["artifact-ids"], "${{ steps.review.outputs.artifact_id }}")
        self.assertEqual(download["with"]["path"], "review-artifact")
        self.assertEqual(download["with"]["run-id"], "${{ steps.review.outputs.run_id }}")
        review = next(s for s in steps if s.get("name") == "Resolve approved TEST request")
        self.assertEqual(review["env"]["SOURCE_SHA"], "${{ inputs.source_sha }}")
        self.assertIn("cad_model_test_publication review-request", review["run"])
        self.assertEqual(review["env"]["PYTHONPATH"],
                         "modules/test-publication/src:modules/ci/src:modules/build/src")
        stage = next(s for s in steps if s.get("name") == "Validate and stage the candidate")
        self.assertIn("cad_model_test_publication stage-review-candidate", stage["run"])
        self.assertEqual(stage["env"]["PYTHONPATH"], review["env"]["PYTHONPATH"])


if __name__ == "__main__":
    unittest.main()
