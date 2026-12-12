"""Review results never substitute a failed check for a passing one."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from cad_model_build.plan import plan_digest, require_completed_build
from cad_model_build.test_preview import collect_results, require_test_review, write_results


class TestPreviewTests(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.plan = {"namespace": "test", "source_sha": "a" * 40,
                     "verification": "full", "forge": {}, "solidcraft": {},
                     "models": [self.row(name) for name in ("ok", "bad-check", "bad-build")]}
        self.write_variant("ok", "passed")
        self.write_variant("bad-check", "failed", "verification")
        self.write_variant("bad-build", "failed", "execute_model", ready=False)
        self.write_report("failed")

    @staticmethod
    def row(name):
        base = f"models/{name}"
        return {"id": name, "commands": f"{base}/solidcraft.json",
                "native": {"sc": f"{base}/model.sc", "step": f"{base}/model.step",
                           "png": f"{base}/model.png"}, "snapshots": [], "drawings": []}

    def write_variant(self, name, status, stage=None, *, ready=True):
        row = self.row(name)
        root = self.root / "models" / name
        root.mkdir(parents=True, exist_ok=True)
        scope = {"status": status, "failure_stage": stage,
                 "error": {"message": "volume mismatch"} if stage else {}}
        (root / "verification-scope.json").write_text(json.dumps(scope))
        if ready:
            (root / "preview-ready.json").write_text(json.dumps({"schema": 1, "id": name}))
            for path in [row["commands"], *row["native"].values()]:
                (self.root / path).write_bytes(b"fixture")

    def write_report(self, status):
        report = {"schema": 1, "status": status,
                  "source_sha": self.plan["source_sha"], "verification": "full",
                  "forge": {}, "solidcraft": {}, "variant_count": len(self.plan["models"]),
                  "plan_sha256": plan_digest(self.plan)}
        (self.root / "host-performance.json").write_text(json.dumps(report))

    def test_build_pass_check_fail_and_generation_fail_are_distinct(self):
        write_results(self.root, self.plan)
        results = require_test_review(self.root, self.plan)
        self.assertEqual(results["ok"]["verification_status"], "passed")
        self.assertEqual(results["bad-check"]["build_status"], "passed")
        self.assertEqual(results["bad-check"]["verification_status"], "failed")
        self.assertEqual(results["bad-build"]["build_status"], "failed")
        self.assertEqual(results["bad-build"]["verification_status"], "not_run")
        with self.assertRaises(ValueError):
            require_completed_build(self.root, self.plan)

    def test_complete_preview_with_unfinished_verification(self):
        self.write_variant("bad-check", "pending")
        write_results(self.root, self.plan)
        results = require_test_review(self.root, self.plan)
        self.assertEqual(results["bad-check"]["build_status"], "passed")
        self.assertEqual(results["bad-check"]["verification_status"], "not_run")

    def test_missing_export_rejects_ready_marker(self):
        (self.root / "models/bad-check/model.step").unlink()
        with self.assertRaisesRegex(ValueError, "Missing TEST preview artifact"):
            collect_results(self.root, self.plan)

    def test_failed_export_cannot_be_marked_ready(self):
        self.write_variant("bad-build", "failed", "preview_export")
        with self.assertRaisesRegex(ValueError, "Failed export"):
            collect_results(self.root, self.plan)

    def test_manifest_and_host_status_must_match(self):
        write_results(self.root, self.plan)
        self.write_report("passed")
        with self.assertRaisesRegex(ValueError, "disagree"):
            require_test_review(self.root, self.plan)
        self.write_report("failed")
        (self.root / "test-preview-results.json").write_text("{}")
        with self.assertRaisesRegex(ValueError, "differ"):
            require_test_review(self.root, self.plan)

    def test_permanent_namespace_cannot_use_preview_contract(self):
        self.plan["namespace"] = "dev"
        with self.assertRaisesRegex(ValueError, "explicit TEST"):
            collect_results(self.root, self.plan)
