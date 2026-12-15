import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from cad_model_build.verification_report import render_report, write_report


class VerificationReportTests(unittest.TestCase):
    def setUp(self):
        self.temp = TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.repo = Path(self.temp.name)
        self.scope = self.repo / "build/dev"
        self.owner = self.repo / "models/plate"
        (self.owner / "cbpf").mkdir(parents=True)
        (self.owner / "verify").mkdir()
        (self.owner / "verify/verification.md").write_text("# Verification specification\n")
        (self.owner / "ci.yml").touch()
        (self.owner / "cbpf/model.py").touch()
        self.body = {"closed": True, "minimum": [0, 0, 0],
                     "maximum": [10, 5, 2], "volume_mm3": 100}
        contract = {
            "tolerance_mm": 0.0001, "tolerance_mm3": 0.05,
            "bodies": [self.body], "parameters": {},
            "model_checks": True,
            "reference_step": {"tolerance_mm": 0.05, "volume_tolerance_mm3": 0.05},
        }
        (self.owner / "verify/model.expected.yml").write_text(json.dumps(contract))
        self.row = {"id": "plate", "source": "models/plate/cbpf/model.py",
                    "commands": "models/plate/solidcraft.json", "verification": "full"}
        self.plan = {"source_sha": "abc", "source_ref": "issue/report",
                     "forge": {"version": "def", "snapshot": "step0128"},
                     "solidcraft": {"version": "0.57.0"}, "models": [self.row]}
        self.folder = self.scope / "models/plate"
        self.folder.mkdir(parents=True)

    def put(self, path, value):
        path.write_text(json.dumps(value), encoding="utf-8")

    def performance(self, status="passed", sha="abc"):
        self.put(self.scope / "performance.json", {
            "status": status, "source_sha": sha, "elapsed_seconds": 65,
            "models": [{"id": "plate", "status": status, "elapsed_seconds": 64,
                        "phases": {"parameter_verification": {
                            "count": 1, "failures": 0, "elapsed_seconds": 50}},
                        "direct_rpc": {"inspect.interference": {
                            "count": 5, "elapsed_seconds": 40},
                            "parameters.change": {"count": 1, "elapsed_seconds": 1}}}],
        })

    def test_full_report_contains_actual_geometry_results_and_individual_cost(self):
        self.performance()
        self.put(self.folder / "verification-scope.json",
                 {"status": "passed", "qualification": "performed", "model_checks": True})
        self.put(self.folder / "measurements.json", [self.body])
        self.put(self.folder / "parameter-verification.json",
                 {"status": "passed", "edits": [{"after_persistence": "passed"}]})
        self.put(self.folder / "model-checks.json",
                 {"status": "passed", "tests": [{"name": "test_hole", "status": "passed", "edits": [{}]}]})
        self.put(self.folder / "reference-comparison.json",
                 {"status": "passed", "comparison": {"deviation": {"max_mm": 0.002},
                                                       "difference": {"volume_mm3": -0.003}}})
        path = write_report(self.repo, self.scope, self.plan, {"status": "passed", "elapsed_seconds": 75})
        report = path.read_text()
        self.assertIn("| plate | full | passed | passed | performed | 1 | 64.00 |", report)
        self.assertIn("| Volume (mm³) | 100.000000 | 100.000000 |", report)
        self.assertIn("Maximum sampled distance: 0.002 mm; limit 0.05 mm", report)
        self.assertIn("edited reopens passed: 1", report)
        self.assertIn("test_hole: **passed**", report)
        self.assertIn("Model-specific checks: 1 recorded tests, 1 recorded edits", report)
        self.assertIn("| Assembly verification | not applicable |", report)
        self.assertIn("| inspect.interference | 5 | 40.00 | 8.00 |", report)
        self.assertIn("| Most expensive recorded direct RPCs |", report)
        self.assertIn("Individual commands inside model generation (execute_model) are not measured here.", report)
        self.assertNotIn("Most expensive SolidCraft operations", report)
        self.assertIn("| parameter_verification | 1 | 0 | 50.00 |", report)
        self.assertIn("models/plate/verify/model.expected.yml", report)

    def test_individual_edit_latency_uses_each_returned_command_once(self):
        self.performance()
        self.put(self.folder / "parameter-verification.json", {
            "status": "passed", "edits": [
                {"requested_changes": {"width_mm": 20, "height_mm": 10},
                 "change": {"recomputed": 4, "restored": 1},
                 "change_elapsed_seconds": 1.25}]})
        self.put(self.folder / "model-checks.json", {"status": "passed", "tests": [
            {"name": "test_shared", "status": "passed", "edits": [
                {"parameter": "width_mm", "value": 20, "native_response": {},
                 "parameter_evidence": "parameter-verification.json", "edit_index": 0}]},
            {"name": "test_edits", "status": "passed", "edits": [
                {"parameter": "length_mm", "value": 820, "change_elapsed_seconds": 8.5,
                 "native_response": {"recomputed": 95, "restored": 1}},
                {"changes": {"length_mm": 800, "thickness_mm": 18},
                 "native_response": {"recomputed": 0, "restored": 0}},
                {"configuration_drive": "Installed", "enabled": True, "native_response": {}}]}]})
        report = render_report(self.repo, self.scope, self.plan)
        self.assertIn("| Declared sequence | width_mm=20, height_mm=10 | 1.25 | 4 | 1 |", report)
        self.assertIn("| test_edits | length_mm=820 | 8.50 | 95 | 1 |", report)
        self.assertIn("| test_edits | length_mm=800, thickness_mm=18 | — | 0 | 0 |", report)
        self.assertNotIn("| test_shared | width_mm=", report)
        self.assertNotIn("| test_edits | Installed=", report)
        self.assertIn("zero does not prove that geometry was unchanged", report)

    def test_zero_recorded_calls_are_distinct_from_missing_performance(self):
        self.performance()
        path = self.scope / "performance.json"
        performance = json.loads(path.read_text())
        performance["models"][0]["direct_rpc"].pop("parameters.change")
        self.put(path, performance)
        report = render_report(self.repo, self.scope, self.plan)
        self.assertIn("| plate | full | passed | not recorded | not recorded | 0 | 64.00 |", report)

    def test_partial_run_keeps_unstarted_variant_and_failed_check_visible(self):
        self.performance("failed")
        self.put(self.folder / "verification-scope.json",
                 {"status": "failed", "qualification": "pending", "failure_stage": "verification",
                  "error": {"type": "RuntimeError", "message": "geometry mismatch"}})
        self.put(self.folder / "reference-comparison.json", {"status": "failed"})
        self.plan["models"].append({**self.row, "id": "later", "commands": "models/later/solidcraft.json"})
        report = render_report(self.repo, self.scope, self.plan, {"status": "failed"})
        self.assertIn("| plate | full | failed | failed | pending |", report)
        self.assertIn("| later | full | not started | not recorded | not recorded |", report)
        self.assertIn("reference-comparison.json) | failed |", report)
        self.assertIn("Failure: verification — RuntimeError: geometry mismatch", report)
        self.assertIn("| Nominal geometry | not confirmed |", report)

    def test_focused_run_does_not_claim_full_qualification_or_step_comparison(self):
        self.row["verification"] = "focused"
        self.performance()
        self.put(self.folder / "verification-scope.json",
                 {"status": "passed", "qualification": "deferred", "model_checks": True})
        report = render_report(self.repo, self.scope, self.plan, {"status": "passed"})
        self.assertIn("| plate | focused | passed | passed | deferred |", report)
        self.assertIn("| Independent STEP comparison | not requested |", report)

    def test_baseline_does_not_claim_missing_focused_checks_were_requested(self):
        self.row["verification"] = "baseline"
        self.performance()
        self.put(self.folder / "verification-scope.json",
                 {"status": "passed", "qualification": "deferred", "model_checks": False})
        report = render_report(self.repo, self.scope, self.plan)
        self.assertIn("| Model-specific checks | not requested |", report)

    def test_missing_contract_and_wrong_source_are_not_passes(self):
        self.performance(sha="wrong")
        self.put(self.folder / "verification-scope.json",
                 {"status": "passed", "qualification": "performed"})
        self.put(self.folder / "measurements.json", [self.body])
        (self.owner / "verify/model.expected.yml").unlink()
        report = render_report(self.repo, self.scope, self.plan)
        self.assertIn("Evidence identity mismatch", report)
        self.assertIn("No independent expectation file", report)
        self.assertNotIn("| plate | full | passed | passed | performed |", report)
        self.assertIn("| Nominal geometry | no contract |", report)

    def test_failed_runtime_preparation_reports_planned_variants(self):
        report = render_report(self.repo, self.scope, self.plan,
                               {"status": "failed", "failure": {"stage": "prepare_runtime", "type": "RuntimeError"}})
        self.assertIn("Pipeline failure: prepare_runtime (RuntimeError)", report)
        self.assertIn("| plate | full | not started | not recorded | not recorded |", report)

    def test_planned_coverage_survives_partial_execution(self):
        path = self.owner / "verify/model.expected.yml"
        contract = json.loads(path.read_text())
        contract.update({
            "assembly": {},
            "edits": [{"name": "width", "value": 20}, {"name": "width", "value": 30}],
            "edited_reopen": [{"name": "width", "value": 20}],
        })
        self.put(path, contract)
        self.put(self.folder / "parameter-verification.json",
                 {"status": "failed", "edits": [{"after_persistence": "passed"}]})
        self.put(self.folder / "verification-scope.json",
                 {"status": "failed", "selected_model_tests": ["test_one", "test_two"]})
        self.put(self.folder / "model-checks.json",
                 {"status": "failed", "tests": [{"name": "test_one", "status": "passed"}]})
        report = render_report(self.repo, self.scope, self.plan)
        self.assertIn("Declared edits: 1 completed / 2 planned", report)
        self.assertIn("Edited assembly reopens: 1 passed / 1 planned", report)
        self.assertIn("Model-specific tests: 1 passed / 2 selected; 1 recorded", report)
        for file in ("parameter-verification.json", "model-checks.json", "verification-scope.json"):
            (self.folder / file).unlink()
        report = render_report(self.repo, self.scope, self.plan)
        self.assertIn("Declared edits: 0 completed / 2 planned", report)
        self.assertIn("Edited assembly reopens: 0 passed / 1 planned", report)
        self.assertNotIn("selected; ", report)
        for mode in ("baseline", "focused"):
            self.row["verification"] = mode
            report = render_report(self.repo, self.scope, self.plan)
            self.assertIn("Declared edits: 0 completed / 0 planned", report)
            self.assertIn("Edited assembly reopens: 0 passed / 0 planned", report)

    def test_source_links_pin_exact_revision_and_measurements_are_local(self):
        self.plan["source_sha"] = "a" * 40
        self.put(self.folder / "measurements.json", [self.body])
        with patch.dict("os.environ", {"GITHUB_REPOSITORY": "owner/catalog"}):
            report = render_report(self.repo, self.scope, self.plan)
        prefix = "https://github.com/owner/catalog/blob/" + "a" * 40 + "/"
        self.assertIn(prefix + "models/plate/verify/verification.md", report)
        self.assertIn(prefix + "models/plate/verify/model.expected.yml", report)
        self.assertIn("[Nominal geometry](models/plate/measurements.json)", report)
        with patch.dict("os.environ", {"GITHUB_REPOSITORY": ""}):
            report = render_report(self.repo, self.scope, self.plan)
        self.assertIn("[Verification specification](../../models/plate/verify/verification.md)", report)

    def test_empty_selection_is_not_a_passing_cad_build(self):
        self.plan["models"] = []
        report = render_report(self.repo, self.scope, self.plan)
        self.assertIn("No CAD models selected", report)
        self.assertIn("Build result: **not started**", report)
