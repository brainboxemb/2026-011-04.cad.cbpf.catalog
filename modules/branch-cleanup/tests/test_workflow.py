"""Keep all branch writers in one queue and the audit read-only."""

from pathlib import Path
import unittest

import yaml


class WorkflowContractTests(unittest.TestCase):
    def test_shared_writer_queue(self):
        path = Path(__file__).resolve().parents[3] / ".github/workflows/branch-cleanup.yml"
        jobs = yaml.safe_load(path.read_text(encoding="utf-8"))["jobs"]
        for name in ("post_merge", "sweep"):
            self.assertEqual(jobs[name]["concurrency"],
                             {"group": "branch-cleanup-writer", "queue": "max"})
            self.assertEqual(jobs[name]["permissions"]["contents"], "write")
        self.assertNotIn("permissions", jobs["audit"])
        self.assertNotIn("concurrency", jobs["audit"])
        self.assertIn("github.ref_name == 'dev'", jobs["sweep"]["if"])
        self.assertIn("github.ref_name == 'exp'", jobs["sweep"]["if"])
        self.assertIn("sweep-integrated", path.read_text(encoding="utf-8"))
