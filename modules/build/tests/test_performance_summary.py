import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from cad_model_build.performance_summary import render


class PerformanceSummaryTests(unittest.TestCase):
    def test_retained_promotion_proof_is_not_current_build_performance(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            proof = root / "retained-promotion/reused-promotion-evidence"
            proof.mkdir(parents=True)
            (proof / "host-performance.json").write_text(json.dumps(
                {"schema": 1, "status": "passed", "elapsed_seconds": 99}))
            self.assertEqual(render(root), "")

    def test_missing_reports_are_not_treated_as_successful_native_evidence(self):
        with TemporaryDirectory() as tmp:
            self.assertEqual(render(Path(tmp)), "")

    def test_summary_separates_wall_time_and_rpc_totals(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            scope = root / "exp"
            scope.mkdir()
            native = {"status": "passed", "source_sha": "abc", "elapsed_seconds": 4,
                      "workers": [{}, {}], "models": [
                {"id": "box", "elapsed_seconds": 5, "direct_rpc": {
                    "view.pick": {"count": 2, "items": 8, "elapsed_seconds": 0.5}}}]}
            host = {"status": "passed", "elapsed_seconds": 10,
                    "phases": {"docker_pull": {"elapsed_seconds": 2}}}
            for name, report in (("performance.json", native),
                                 ("host-performance.json", host),
                                 ("native-batch-sessions.json", {"process_starts": [{}, {}]})):
                (scope / name).write_text(json.dumps(report), encoding="utf-8")
            text = render(root)
            self.assertIn("CAD build and verification time: **4.00 s**", text)
            self.assertIn("Total build pipeline time: **10.00 s**", text)
            self.assertIn("SolidCraft process starts: **2**", text)
            self.assertNotIn("Native status", text)
            self.assertIn("workers: **2**", text)
            self.assertIn("| box | 5.00 | 0 | 2 | 8 | 0 |", text)
            self.assertIn("| docker_pull | 2.00 |", text)
            self.assertIn("| view.pick | 2 | 0.50 |", text)
            self.assertIn("| Direct SolidCraft RPC | Calls | Total seconds |", text)
            self.assertIn("Individual commands inside model generation (execute_model) are not measured here.", text)
            self.assertNotIn("| Model phase |", text)

    def test_model_phases_separate_reference_import_comparison_and_edit_cost(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            scope = root / "dev"
            scope.mkdir()
            (scope / "performance.json").write_text(json.dumps({
                "status": "failed", "source_sha": "abc", "elapsed_seconds": 8,
                "models": [
                    {"id": "plate", "elapsed_seconds": 7, "direct_rpc": {},
                     "phases": {
                         "reference_import": {"count": 1, "elapsed_seconds": 0.2, "failures": 0},
                         "reference_compare": {"count": 2, "elapsed_seconds": 5, "failures": 0},
                         "parameter_edit": {"count": 3, "elapsed_seconds": 1, "failures": 0}}},
                    {"id": "rail", "elapsed_seconds": 6, "direct_rpc": {},
                     "phases": {
                         "reference_import": {"count": 1, "elapsed_seconds": 0.3, "failures": 0},
                         "reference_compare": {"count": 1, "elapsed_seconds": 4, "failures": 1}}},
                    {"id": "legacy", "elapsed_seconds": 1, "direct_rpc": {}},
                ],
            }))
            text = render(root)
            self.assertIn("CAD build and verification time: **8.00 s**", text)
            self.assertIn("inclusive worker seconds; not additive wall time", text)
            self.assertIn("| reference_import | 2 | 0 | 0.50 |", text)
            self.assertIn("| reference_compare | 3 | 1 | 9.00 |", text)
            self.assertIn("| parameter_edit | 3 | 0 | 1.00 |", text)
            self.assertLess(text.index("| reference_compare |"), text.index("| reference_import |"))
            self.assertNotIn("| reference_profile |", text)

    def test_worker_estimates_actuals_missing_weights_and_failure_are_visible(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            scope = root / "dev"
            scope.mkdir()
            (scope / "performance.json").write_text(json.dumps({
                "status": "failed", "source_sha": "abc", "elapsed_seconds": 4,
                "scheduling_weights": {"covered_variants": 1, "missing_variants": ["new"]},
                "workers": [
                    {"worker": 1, "variants": ["box"], "estimated_seconds": 3.5,
                     "elapsed_seconds": 4.25, "returncode": 0},
                    {"worker": 2, "variants": ["new"], "estimated_seconds": 1,
                     "error": "failed"},
                ],
                "models": [{"id": "box", "elapsed_seconds": 1, "direct_rpc": {}}],
            }))
            text = render(root)
            self.assertIn("Scheduling weights: **1/2**", text)
            self.assertIn("Missing scheduling hints: `new`", text)
            self.assertIn("| 1 | 1 | 3.50 | 4.25 | passed |", text)
            self.assertIn("| 2 | 1 | 1.00 | — | failed |", text)

    def test_runtime_identity_and_overlapping_preparation_are_visible(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            scope = root / "exp"
            scope.mkdir()
            image_id = "sha256:" + "a" * 64
            digest = "example/runtime@sha256:" + "b" * 64
            (scope / "host-performance.json").write_text(json.dumps({
                "status": "passed", "elapsed_seconds": 10,
                "runtime_image": {"id": image_id, "repo_digests": [digest]},
                "phases": {"prepare_runtime": {"elapsed_seconds": 4},
                           "forge_wheel": {"elapsed_seconds": 3},
                           "docker_pull": {"elapsed_seconds": 4}}}))
            summary = render(root)
            self.assertIn(image_id, summary)
            self.assertIn(digest, summary)
            self.assertIn("may overlap", summary)
            self.assertIn("| prepare_runtime | 4.00 |", summary)

    def test_host_failure_without_native_report_is_visible(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            scope = root / "exp"
            scope.mkdir()
            (scope / "host-performance.json").write_text(json.dumps({
                "status": "failed", "elapsed_seconds": 1, "phases": {},
                "failure": {"stage": "finalize_plan", "type": "RuntimeError"}}))
            self.assertIn("Total build pipeline time: **1.00 s**; status: **failed**", render(root))
            self.assertIn("Failed build pipeline stage: `finalize_plan` (`RuntimeError`)", render(root))
            self.assertNotIn("CAD build and verification time:", render(root))
