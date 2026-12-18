import json
import os
from pathlib import Path
import tempfile
import shutil
import subprocess
import unittest

import yaml
from unittest.mock import patch

from cad_model_build.config import ForgePin, ProjectConfig, SolidCraftPin
from cad_model_build.pipeline import _prepare_output
from cad_model_build.plan import plan_digest, resolve_plan, write_plan
from cad_model_build.publish import _update_scope
from cad_model_ci.config import BuildSelection
from cad_model_ci.items import PythonModule, discover_models
from cad_model_ci.promotion import (BUNDLE, CANDIDATE_BUNDLE, DEV_BUNDLE, DEV_REUSED, ORIGIN, RECEIPT,
                                    STABLE_REUSED, retain_reused_promotion, retain_reused_main_output,
                                    reusable_main_output,
                                    receipt, retain_dev_qualification, retain_full_dev_candidate,
                                    retain_full_publication,
                                    reusable_dev_qualification, reusable_promotion, stage_bundle, validate_bundle,
                                    write_receipt)


class PromotionBundleTests(unittest.TestCase):
    def write(self, path, value):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(value), encoding="utf-8")

    def completed_plan(self, path, plan):
        """Fixture for the same final-plan completion record the host writes."""
        self.write(path, plan)
        self.write(path.with_name("host-performance.json"), {
            "schema": 1, "status": "passed",
            **{key: plan[key] for key in ("source_sha", "verification", "forge", "solidcraft")},
            "variant_count": len(plan["models"]), "plan_sha256": plan_digest(plan),
        })

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.project = ProjectConfig("main", "dev", "build", ForgePin("owner/repo", "pin", "step0107"),
                                     SolidCraftPin("example/runtime:v1", "0.57.0", ("/usr/share/fonts",)),
                                     Path("models"), Path("build"))
        self.output = self.root / "build"
        self.scope = self.output / "main"
        self.expected = {"source_sha": "source", "cbpf_pin": "pin",
                         "cbpf_snapshot": "step0107", "models": ["box"]}
        self.owner = self.root / "models/box"
        self.source = self.owner / "cbpf/model.py"
        self.verify_source = self.owner / "verify/model.py"
        self.source.parent.mkdir(parents=True)
        self.verify_source.parent.mkdir(parents=True)
        self.runtime = {"image": "example/runtime:v1", "version": "0.57.0",
                        "allowed_paths": ["/usr/share/fonts"]}
        self.source.write_text("# geometry")
        self.write(self.owner / "ci.yml", {"schema": 1, "id": "box",
                                                   "builder": "forge", "source": "cbpf/model.py"})
        self.verify_source.with_suffix(".expected.yml").write_text(yaml.safe_dump(
            {"tolerance_mm": 0.001, "tolerance_mm3": 0.001, "bodies": [{}],
             "parameters": {}, "reference_step": {}, "assembly": {}}))
        self.verify_source.with_suffix(".verify.py").write_text(
            "def test_first(model): pass\ndef test_second(model): pass\n")
        self.write(self.output / RECEIPT, self.expected)
        self.completed_plan(self.scope / "build-plan.json", {
            "namespace": "main", "source_sha": "source", "verification": "full",
            "forge": {"repository": "owner/repo", "version": "pin", "snapshot": "step0107"},
            "solidcraft": self.runtime,
            "models": [{"id": "box", "owner": "box", "verification": "full",
                        "built_source_sha": "source", "source": "models/box/cbpf/model.py",
                        "root": "models/box"}],
        })
        self.model = self.scope / "models/box"
        self.names = ["test_first", "test_second"]
        self.verification_scope = {
            "profile": "full", "model_contract": True, "qualification": "performed",
            "status": "passed", "model_checks": True, "model_test_selection": "all",
            "selected_model_tests": self.names, "model_checks_execution": "independent",
        }
        self.model_report = {
            "profile": "full", "status": "passed", "test_selection": "all",
            "model_checks_execution": "independent",
            "selected_tests": self.names,
            "tests": [{"name": name, "status": "passed", "edits": [{"parameter": "width"}]}
                      for name in self.names],
        }
        self.write(self.model / "verification-scope.json", self.verification_scope)
        self.measurements = [{"name": "Body", "closed": True, "volume_mm3": 1.0,
                              "minimum": [0, 0, 0], "maximum": [1, 1, 1]}]
        self.assembly = {"identities": [], "components": [], "mass": {"occurrences": []},
                         "placement_labels": {}, "interference": [], "appearances": [],
                         "cylinder_axes": [], "body_geometry": self.measurements}
        self.write(self.model / "measurements.json", self.measurements)
        self.write(self.model / "assembly-verification.json", self.assembly)
        for name in ("parameter-verification.json", "reference-comparison.json"):
            self.write(self.model / name, {"status": "passed"})
        self.write(self.model / "model-checks.json", self.model_report)

    def test_stage_and_validate_full_evidence(self):
        stage_bundle(self.root, self.project, self.expected)
        bundle = self.output / BUNDLE
        validate_bundle(self.root, bundle, self.expected, self.project)
        self.assertTrue((bundle / "models/box/reference-comparison.json").is_file())

    def test_fixed_nominal_evidence_is_accepted_but_malformed_evidence_is_not(self):
        observation = {"parameters": {"user": {}, "all": {}},
                       "geometry": self.measurements, "body_count": 1, "checks": []}
        rows = [{"name": name, "status": "passed", "edits": [],
                 "nominal": [observation]} for name in self.names]
        self.write(self.model / "model-checks.json", {**self.model_report, "tests": rows})
        stage_bundle(self.root, self.project, self.expected)
        bundle = self.output / BUNDLE
        validate_bundle(self.root, bundle, self.expected, self.project)
        path = bundle / "models/box/model-checks.json"
        for malformed in ({"geometry": []}, {"body_count": 2},
                          {"parameters": {"user": {"width": {}}, "all": {}}},
                          {"checks": None}):
            broken = {**rows[1], "nominal": [{**observation, **malformed}]}
            self.write(path, {**self.model_report, "tests": [rows[0], broken]})
            with self.subTest(malformed=malformed), self.assertRaises(ValueError):
                validate_bundle(self.root, bundle, self.expected, self.project)

    def test_reuse_requires_exact_successful_host_completion(self):
        stage_bundle(self.root, self.project, self.expected)
        bundle = self.output / BUNDLE
        path = bundle / "host-performance.json"
        report = json.loads(path.read_text())
        for changes in ({"status": "failed"}, {"source_sha": "other"},
                        {"verification": "regression"}, {"forge": {}},
                        {"solidcraft": {}}, {"variant_count": 2},
                        {"variant_count": True}, {"plan_sha256": "wrong"}):
            self.write(path, {**report, **changes})
            with self.subTest(changes=changes), self.assertRaisesRegex(
                    ValueError, "completion report"):
                validate_bundle(self.root, bundle, self.expected, self.project)
        path.unlink()
        with self.assertRaisesRegex(ValueError, "completion report"):
            validate_bundle(self.root, bundle, self.expected, self.project)
        self.write(path, {key: value for key, value in report.items()
                          if key != "plan_sha256"})
        with self.assertRaisesRegex(ValueError, "completion report"):
            validate_bundle(self.root, bundle, self.expected, self.project)
        self.write(path, report)
        plan_path = bundle / "build-plan.json"
        plan = json.loads(plan_path.read_text())
        self.write(plan_path, {**plan, "source_ref": "another-ref"})
        with self.assertRaisesRegex(ValueError, "completion report"):
            validate_bundle(self.root, bundle, self.expected, self.project)

    def test_reduced_model_report_cannot_be_used_as_full_evidence(self):
        stage_bundle(self.root, self.project, self.expected)
        bundle = self.output / BUNDLE
        for report in ({"profile": "regression"}, {"test_selection": "regression"}):
            self.write(bundle / "models/box/model-checks.json",
                       {"status": "passed", **report})
            with self.assertRaisesRegex(ValueError, "Reduced regression tests"):
                validate_bundle(self.root, bundle, self.expected, self.project)

    def test_model_test_inventory_and_completion_must_match(self):
        stage_bundle(self.root, self.project, self.expected)
        bundle = self.output / BUNDLE
        model = bundle / "models/box"
        scope_path, report_path = model / "verification-scope.json", model / "model-checks.json"
        for scope in ({"status": "pending"}, {"status": "failed"},
                      {"selected_model_tests": ["test_first"]}, {"model_test_selection": "model"}):
            self.write(scope_path, {**self.verification_scope, **scope})
            with self.subTest(scope=scope), self.assertRaises(ValueError):
                validate_bundle(self.root, bundle, self.expected, self.project)
        self.write(scope_path, self.verification_scope)
        rows = self.model_report["tests"]
        for report in (
                {"tests": []},
                {"tests": rows[:1]},
                {"tests": [rows[0], rows[0]]},
                {"tests": [rows[0], {**rows[1], "status": "failed"}]},
                {"tests": [rows[0], {**rows[1], "edits": []}]},
                {"tests": list(reversed(rows))},
                {"selected_tests": ["test_first"]}, {"profile": "focused"},
                {"model_checks_execution": "shared-assembly-edits"}):
            self.write(report_path, {**self.model_report, **report})
            with self.subTest(report=report), self.assertRaises(ValueError):
                validate_bundle(self.root, bundle, self.expected, self.project)
        # Shared assembly assertions execute in the authored parameter-edit order.
        self.write(scope_path, {**self.verification_scope,
                                "model_checks_execution": "shared-assembly-edits"})
        self.write(report_path, {**self.model_report, "model_checks_execution": "shared-assembly-edits",
                                 "tests": list(reversed(rows))})
        validate_bundle(self.root, bundle, self.expected, self.project)

    def test_explicit_groups_cannot_be_replaced_by_a_shorter_successful_report(self):
        groups = {"model": self.names, "regression": ["test_second"]}
        config = json.loads((self.owner / "ci.yml").read_text())
        self.write(self.owner / "ci.yml", {**config, "verification": groups})
        contract_path = self.verify_source.with_suffix(".expected.yml")
        contract = yaml.safe_load(contract_path.read_text())
        del contract["assembly"]
        contract_path.write_text(yaml.safe_dump(contract))
        (self.model / "assembly-verification.json").unlink()
        plan_path = self.scope / "build-plan.json"
        plan = json.loads(plan_path.read_text())
        plan["models"][0]["model_tests"] = groups
        self.completed_plan(plan_path, plan)
        scope = {**self.verification_scope, "model_test_selection": "model"}
        report = {**self.model_report, "test_selection": "model"}
        self.write(self.model / "verification-scope.json", scope)
        self.write(self.model / "model-checks.json", report)
        stage_bundle(self.root, self.project, self.expected)
        bundle = self.output / BUNDLE
        model = bundle / "models/box"
        self.write(model / "verification-scope.json", {**scope, "selected_model_tests": ["test_second"]})
        self.write(model / "model-checks.json", {**report, "selected_tests": ["test_second"],
                                                "tests": report["tests"][1:]})
        with self.assertRaisesRegex(ValueError, "test selection"):
            validate_bundle(self.root, bundle, self.expected, self.project)
        self.write(model / "verification-scope.json", scope)
        self.write(model / "model-checks.json", report)
        del plan["models"][0]["model_tests"]
        self.write(bundle / "build-plan.json", plan)
        with self.assertRaisesRegex(ValueError, "inventory mismatch"):
            validate_bundle(self.root, bundle, self.expected, self.project)

    def test_required_sidecar_cannot_disappear(self):
        stage_bundle(self.root, self.project, self.expected)
        path = self.verify_source.with_suffix(".expected.yml")
        contract = yaml.safe_load(path.read_text())
        path.write_text(yaml.safe_dump({**contract, "model_checks": True}))
        self.verify_source.with_suffix(".verify.py").unlink()
        with self.assertRaisesRegex(ValueError, "requires its Python tests"):
            validate_bundle(self.root, self.output / BUNDLE, self.expected, self.project)

    def test_derived_body_inventory_is_validated_by_promotion(self):
        path = self.verify_source.with_suffix(".expected.yml")
        contract = yaml.safe_load(path.read_text())
        del contract["bodies"]
        contract["unordered_bodies"] = True
        contract["assembly"] = {"placements": [
            {"label": "box", **{k: v for k, v in self.measurements[0].items() if k != "name"}}
        ]}
        path.write_text(yaml.safe_dump(contract))
        stage_bundle(self.root, self.project, self.expected)
        bundle = self.output / BUNDLE
        validate_bundle(self.root, bundle, self.expected, self.project)
        model = bundle / "models/box"
        self.write(model / "measurements.json", [])
        self.write(model / "assembly-verification.json", {**self.assembly, "body_geometry": []})
        with self.assertRaisesRegex(ValueError, "measurements"):
            validate_bundle(self.root, bundle, self.expected, self.project)
        contract["assembly"]["placements"][0].pop("volume_mm3")
        path.write_text(yaml.safe_dump(contract))
        with self.assertRaisesRegex(ValueError, "Invalid promotion verification contract"):
            validate_bundle(self.root, bundle, self.expected, self.project)

    def test_joint_motion_evidence_is_retained_and_complete(self):
        path = self.verify_source.with_suffix(".expected.yml")
        contract = yaml.safe_load(path.read_text())
        geometry = [{k: v for k, v in self.measurements[0].items() if k != "name"}]
        initial = {"requested_deg": 60, "value_deg": 60, "bodies": geometry}
        states = [{"requested_deg": 90, "value_deg": 90, "bodies": geometry},
                  initial]
        contract["joint_motion"] = {"initial": initial, "states": states,
                                     "reopen_after": 0}
        path.write_text(yaml.safe_dump(contract))
        identity = [1, 2, 3, 4, 5]
        observed = {"identity": identity, "joint": {}, "fixed": {}, "moving": {},
                    "geometry": self.measurements}
        report = {"identity": identity, "status": "passed", "initial_reopened": observed,
                  "states": [{**{k: state[k] for k in ("requested_deg", "value_deg")},
                              "status": "passed", "drive": {}, "observation": observed,
                              **({"reopened": observed} if i == 0 else {})}
                             for i, state in enumerate(states)]}
        self.write(self.model / "joint-baseline.json", observed)
        self.write(self.model / "joint-verification.json", report)
        stage_bundle(self.root, self.project, self.expected)
        bundle = self.output / BUNDLE
        model = bundle / "models/box"
        self.assertEqual(json.loads((model / "joint-baseline.json").read_text()), observed)
        self.assertEqual(json.loads((model / "joint-verification.json").read_text()), report)
        validate_bundle(self.root, bundle, self.expected, self.project)
        for key in ("joint-baseline.json", "joint-verification.json"):
            original = json.loads((model / key).read_text())
            (model / key).unlink()
            with self.assertRaises(FileNotFoundError):
                validate_bundle(self.root, bundle, self.expected, self.project)
            self.write(model / key, original)
        invalid = (
            {**report, "status": "failed"},
            {**report, "states": report["states"][:1]},
            {**report, "identity": [0, 2, 3, 4, 5]},
            {**report, "initial_reopened": {}},
            {**report, "states": [{**report["states"][0], "requested_deg": 91},
                                  report["states"][1]]},
            {**report, "states": [{k: v for k, v in report["states"][0].items()
                                   if k != "reopened"}, report["states"][1]]},
            {**report, "states": [{**report["states"][0], "observation": {}},
                                  report["states"][1]]},
        )
        for incomplete in invalid:
            with self.subTest(report=incomplete):
                self.write(model / "joint-verification.json", incomplete)
                with self.assertRaisesRegex(ValueError, "joint"):
                    validate_bundle(self.root, bundle, self.expected, self.project)
        self.write(model / "joint-verification.json", report)
        self.write(model / "joint-baseline.json", {**observed, "geometry": []})
        with self.assertRaisesRegex(ValueError, "joint"):
            validate_bundle(self.root, bundle, self.expected, self.project)

    def test_missing_or_failed_model_evidence_rejected(self):
        self.write(self.model / "reference-comparison.json", {"status": "failed"})
        with self.assertRaises(ValueError):
            stage_bundle(self.root, self.project, self.expected)

    def test_readable_but_incomplete_native_reports_rejected(self):
        stage_bundle(self.root, self.project, self.expected)
        bundle = self.output / BUNDLE
        model = bundle / "models/box"
        for filename, value, reason in (
                ("measurements.json", [], "measurements"),
                ("measurements.json", [{}], "measurements"),
                ("assembly-verification.json", {}, "assembly"),
                ("assembly-verification.json", {**self.assembly, "body_geometry": []}, "assembly")):
            with self.subTest(filename=filename, value=value):
                original = json.loads((model / filename).read_text())
                self.write(model / filename, value)
                with self.assertRaisesRegex(ValueError, reason):
                    validate_bundle(self.root, bundle, self.expected, self.project)
                self.write(model / filename, original)

    def test_migrated_contract_and_model_checks_cannot_be_omitted(self):
        stage_bundle(self.root, self.project, self.expected)
        bundle = self.output / BUNDLE
        (bundle / "models/box/model-checks.json").unlink()
        with self.assertRaises(FileNotFoundError):
            validate_bundle(self.root, bundle, self.expected, self.project)

    def test_obsolete_adjacent_contract_is_rejected(self):
        stage_bundle(self.root, self.project, self.expected)
        self.write(self.source.with_suffix(".expected.json"), {})
        with self.assertRaisesRegex(ValueError, "Obsolete"):
            validate_bundle(self.root, self.output / BUNDLE, self.expected, self.project)

    def test_wrong_runtime_pin_or_font_scope_is_rejected(self):
        stage_bundle(self.root, self.project, self.expected)
        bundle = self.output / BUNDLE
        plan_path = bundle / "build-plan.json"
        plan = json.loads(plan_path.read_text())
        for override in ({"version": "0.54.1"}, {"allowed_paths": ["/"]}):
            self.write(plan_path, {**plan, "solidcraft": {**self.runtime, **override}})
            with self.assertRaisesRegex(ValueError, "runtime configuration"):
                validate_bundle(self.root, bundle, self.expected, self.project)

    def test_receipt_only_cannot_be_reused(self):
        bundle = self.output / BUNDLE
        self.write(bundle / RECEIPT, self.expected)
        with self.assertRaises(FileNotFoundError):
            validate_bundle(self.root, bundle, self.expected, self.project)

    def test_wrong_source_and_wrong_profile_rejected(self):
        stage_bundle(self.root, self.project, self.expected)
        bundle = self.output / BUNDLE
        self.write(bundle / "models/box/verification-scope.json", {
            "profile": "baseline", "qualification": "deferred", "model_contract": True})
        with self.assertRaises(ValueError):
            validate_bundle(self.root, bundle, self.expected, self.project)

    def test_missing_variant_or_qualification_case_rejected(self):
        for field in ("variants", "qualifications"):
            with self.subTest(field=field):
                config = {"schema": 1, "id": "box", "builder": "forge"}
                if field == "variants":
                    config[field] = [{"id": "box", "source": "cbpf/model.py"},
                                     {"id": "box-extra", "source": "cbpf/model.py"}]
                else:
                    config["source"] = "cbpf/model.py"
                    config[field] = [{"id": "box-extra", "source": "cbpf/model.py"}]
                self.write(self.owner / "ci.yml", config)
                bundle = self.output / BUNDLE
                if not bundle.exists():
                    with self.assertRaises(ValueError):
                        stage_bundle(self.root, self.project, self.expected)
                else:
                    with self.assertRaises(ValueError):
                        validate_bundle(self.root, bundle, self.expected, self.project)

    def test_variant_source_must_match_declared_source(self):
        stage_bundle(self.root, self.project, self.expected)
        bundle = self.output / BUNDLE
        plan_path = bundle / "build-plan.json"
        plan = json.loads(plan_path.read_text())
        other = self.source.parent / "other.py"
        other.write_text("# another source")
        plan["models"][0]["source"] = "models/box/cbpf/other.py"
        self.write(plan_path, plan)
        with self.assertRaises(ValueError):
            validate_bundle(self.root, bundle, self.expected, self.project)

    def test_full_main_archives_private_cases_without_promotion_claim(self):
        config = {"schema": 1, "id": "box", "builder": "forge", "source": "cbpf/model.py",
                  "qualifications": [{"id": "box-private", "source": "cbpf/model.py"}]}
        self.write(self.owner / "ci.yml", config)
        plan_path = self.scope / "build-plan.json"
        plan = json.loads(plan_path.read_text())
        plan["models"].append({**plan["models"][0], "id": "box-private",
                               "qualification_only": True})
        self.completed_plan(plan_path, plan)
        for file in self.model.iterdir():
            self.write(self.scope / "models/box-private" / file.name,
                       json.loads(file.read_text()))
        selection = BuildSelection("main", None, None, ("test", "build"), verification="full")
        with patch.dict(os.environ, {"GITHUB_EVENT_NAME": "push"}, clear=True), \
             patch("cad_model_ci.promotion.git", side_effect=["source", "tree"]):
            retain_full_publication(self.root, self.project, "main", selection, (),
                                    discover_models(self.root, self.project))
        archive = self.scope / "qualification"
        data = json.loads((archive / RECEIPT).read_text())
        self.assertIsNone(data["pull_request"])
        self.assertEqual(data["source_sha"], "source")
        self.assertTrue((archive / "models/box-private/reference-comparison.json").is_file())
        validate_bundle(self.root, archive, data, self.project)


    def independent_evidence(self):
        scope = self.output / "dev"
        shutil.copytree(self.scope, scope)
        path = scope / "build-plan.json"
        plan = json.loads(path.read_text())
        self.completed_plan(path, {**plan, "namespace": "dev"})
        models = discover_models(self.root, self.project)
        selection = BuildSelection("dev", None, None, ("test", "build"), verification="full")
        with patch("cad_model_ci.promotion.git", side_effect=["source", "tree"]):
            retain_dev_qualification(self.root, self.project, "dev", selection, (), models)
        return models, selection

    def test_regression_cannot_create_full_reuse_artifact(self):
        models = discover_models(self.root, self.project)
        selection = BuildSelection("dev", None, None, ("test", "build"),
                                   verification="regression")
        retain_dev_qualification(self.root, self.project, "dev", selection, (), models)
        self.assertFalse((self.output / DEV_BUNDLE).exists())

    def test_partial_dev_qualification_does_not_create_reuse_artifact(self):
        other = self.root / "models/other"
        (other / "cbpf").mkdir(parents=True)
        (other / "cbpf/model.py").write_text("# another active model")
        self.write(other / "ci.yml", {"schema": 1, "id": "other", "builder": "forge",
                                     "source": "cbpf/model.py"})
        models = tuple(model for model in discover_models(self.root, self.project)
                       if model.id == "box")
        self.assertEqual(len(models), 1)
        for selected in ((), models):
            selection = BuildSelection("dev", (), tuple(m.id for m in selected),
                                       ("test", "build"), verification="full")
            retain_dev_qualification(self.root, self.project, "dev", selection, (), selected)
            self.assertFalse((self.output / DEV_BUNDLE).exists())

    def test_all_active_models_with_subset_module_tests_can_be_archived(self):
        scope = self.output / "dev"
        shutil.copytree(self.scope, scope)
        path = scope / "build-plan.json"
        plan = json.loads(path.read_text())
        self.completed_plan(path, {**plan, "namespace": "dev"})
        models = discover_models(self.root, self.project)
        modules = (PythonModule("build", self.root / "modules/build"),)
        selection = BuildSelection("dev", ("build",), ("box",),
                                   ("test", "build"), verification="full")
        with patch("cad_model_ci.promotion.git", side_effect=["source", "tree"]):
            retain_dev_qualification(self.root, self.project, "dev", selection, modules, models)
        expected = receipt(self.project, "source", "tree", None, modules, models)
        validate_bundle(self.root, self.output / DEV_BUNDLE, expected, self.project, namespace="dev")
        self.assertEqual(expected["modules"], ["build"])

    def test_exact_independent_evidence_survives_promotion_without_relabeling_plan(self):
        models, selection = self.independent_evidence()
        independent = receipt(self.project, "source", "tree", None, (), models)
        origin = {"kind": "exact-dev-full-qualification", "receipt": independent,
                  "run_id": 25, "run_attempt": 2}
        shutil.copytree(self.output / DEV_BUNDLE, self.output / DEV_REUSED)
        selection = BuildSelection("dev", None, None, ("test", "build"), verification="baseline")
        context = {"GITHUB_EVENT_NAME": "pull_request", "GITHUB_BASE_REF": "main",
                   "GITHUB_REF": "refs/pull/17/merge"}
        with patch.dict(os.environ, context, clear=True), \
             patch("cad_model_ci.promotion.git", side_effect=["source", "tree"]):
            with self.assertRaises(RuntimeError):
                write_receipt(self.root, self.project, "dev", selection, (), models)
        with patch.dict(os.environ, context, clear=True), \
             patch("cad_model_ci.promotion.git", side_effect=["source", "tree"]):
            write_receipt(self.root, self.project, "dev", selection, (), models, reused_dev=origin)
        bundle = self.output / BUNDLE
        expected = receipt(self.project, "source", "tree", 17, (), models)
        validate_bundle(self.root, bundle, expected, self.project)
        self.assertEqual(json.loads((bundle / "build-plan.json").read_text())["namespace"], "dev")
        self.assertEqual(json.loads((bundle / ORIGIN).read_text()), origin)
        self.write(bundle / ORIGIN, {**origin, "receipt": {**independent, "source_tree": "wrong"}})
        with self.assertRaisesRegex(ValueError, "origin"):
            validate_bundle(self.root, bundle, expected, self.project)

    def test_reuse_requires_exact_successful_independent_run_and_artifact(self):
        models, _ = self.independent_evidence()
        event = self.root / "event.json"
        self.write(event, {"pull_request": {
            "head": {"repo": {"full_name": "owner/repo"}, "ref": "dev", "sha": "source"},
            "base": {"repo": {"full_name": "owner/repo"}, "ref": "main"}}})
        context = {"GH_TOKEN": "token", "GITHUB_REPOSITORY": "owner/repo",
                   "GITHUB_EVENT_NAME": "pull_request", "GITHUB_HEAD_REF": "dev",
                   "GITHUB_BASE_REF": "main", "GITHUB_EVENT_PATH": str(event)}
        run = {"id": 25, "run_attempt": 2, "event": "workflow_dispatch", "head_branch": "dev",
               "head_repository": {"full_name": "owner/repo"}, "path": ".github/workflows/ci.yml",
               "display_title": "Catalog qualification source", "status": "completed",
               "conclusion": "success"}
        def reuse(candidate, download_error=None):
            with patch.dict(os.environ, context, clear=True), \
                 patch("cad_model_ci.promotion.git", side_effect=["source", "tree"]), \
                 patch("cad_model_ci.promotion._json", return_value={"workflow_runs": [candidate]}), \
                 patch("cad_model_ci.promotion._download_dev_bundle", side_effect=download_error,
                       return_value=receipt(self.project, "source", "tree", None, (), models)) as download:
                result = reusable_dev_qualification(self.root, self.project, (), models)
                return result, download.call_count
        (origin, reason), calls = reuse(run)
        self.assertEqual(reason, "exact-dev-full-qualification")
        self.assertEqual(origin["run_attempt"], 2)
        self.assertEqual(calls, 1)
        for override in ({"display_title": "Catalog qualification other"}, {"conclusion": "failure"},
                         {"head_repository": {"full_name": "fork/repo"}}, {"run_attempt": 0}):
            (origin, reason), calls = reuse({**run, **override})
            self.assertIsNone(origin)
            self.assertEqual(calls, 0)
        (origin, reason), calls = reuse(run, FileNotFoundError("expired"))
        self.assertIsNone(origin)
        self.assertEqual(reason, "no-complete-exact-dev-evidence")
        self.assertEqual(calls, 1)
        self.write(event, {"pull_request": {
            "head": {"repo": {"full_name": "fork/repo"}, "ref": "dev", "sha": "source"},
            "base": {"repo": {"full_name": "owner/repo"}, "ref": "main"}}})
        (origin, reason), calls = reuse(run)
        self.assertIsNone(origin)
        self.assertEqual(calls, 0)


    def complete_stable_baseline(self, source):
        """Use the actual pipeline cleanup, then simulate successful CAD output."""
        plan = json.loads((self.scope / "build-plan.json").read_text())
        staged = self.output / STABLE_REUSED
        self.assertTrue(staged.is_dir())
        self.assertFalse((self.scope / "qualification").exists())
        _prepare_output(self.root, self.scope)
        self.assertFalse(self.scope.exists())
        self.assertTrue(staged.is_dir())
        plan.update(source_sha=source, source_ref="main", verification="baseline")
        for row in plan["models"]:
            row.update(built_source_sha=source, verification="baseline")
        self.completed_plan(self.scope / "build-plan.json", plan)
        self.write(self.model / "verification-scope.json",
                   {"profile": "baseline", "qualification": "deferred"})

    def test_full_reuse_roundtrip_preserves_native_evidence_and_baseline_scope(self):
        # Exercise the actual staging/download/rebind/install implementations.
        # Only the external GitHub metadata/transport and Git identities are mocked.
        models, _ = self.independent_evidence()
        independent = receipt(self.project, "source", "tree", None, (), models)
        primary_modules = (PythonModule("build", self.root / "modules/build"),
                           PythonModule("ci", self.root / "modules/ci"))
        event = self.root / "event.json"
        self.write(event, {"pull_request": {
            "head": {"repo": {"full_name": "owner/repo"}, "ref": "dev", "sha": "source"},
            "base": {"repo": {"full_name": "owner/repo"}, "ref": "main"}}})
        context = {"GH_TOKEN": "token", "GITHUB_REPOSITORY": "owner/repo",
                   "GITHUB_EVENT_NAME": "pull_request", "GITHUB_HEAD_REF": "dev",
                   "GITHUB_BASE_REF": "main", "GITHUB_REF": "refs/pull/17/merge",
                   "GITHUB_EVENT_PATH": str(event)}
        independent_run = {"id": 25, "run_attempt": 2, "event": "workflow_dispatch",
                           "head_branch": "dev", "head_repository": {"full_name": "owner/repo"},
                           "path": ".github/workflows/ci.yml",
                           "display_title": "Catalog qualification source",
                           "status": "completed", "conclusion": "success"}
        promotion_run = {"id": 123, "run_attempt": 3, "event": "pull_request",
                         "head_sha": "source", "head_branch": "dev",
                         "head_repository": {"full_name": "owner/repo"},
                         "path": ".github/workflows/ci.yml",
                         "display_title": "CI 17/merge", "status": "completed",
                         "conclusion": "success"}
        merged_pr = {"number": 17, "merged_at": "date", "merge_commit_sha": "target",
                     "head": {"ref": "dev", "sha": "source", "repo": {"full_name": "owner/repo"}},
                     "base": {"ref": "main", "repo": {"full_name": "owner/repo"}}}
        archived = {
            "dev-full-qualification-source-25-2": (25, self.output / DEV_BUNDLE),
            "stable-promotion-source-123-3": (123, self.output / BUNDLE),
        }

        def download(command, **kwargs):
            self.assertEqual(command[:3], ["gh", "run", "download"])
            self.assertEqual(command[command.index("--repo") + 1], "owner/repo")
            name = command[command.index("--name") + 1]
            run, bundle = archived[name]
            self.assertEqual(command[3], str(run))
            destination = Path(command[command.index("--dir") + 1])
            shutil.copytree(bundle, destination, dirs_exist_ok=True)

        with patch.dict(os.environ, context, clear=True), \
             patch("cad_model_ci.promotion.git", side_effect=["source", "tree"]), \
             patch("cad_model_ci.promotion._json", return_value={"workflow_runs": [independent_run]}), \
             patch("cad_model_ci.promotion.subprocess.run", side_effect=download):
            origin, reason = reusable_dev_qualification(self.root, self.project, primary_modules, models)
        self.assertEqual(reason, "exact-dev-full-qualification")
        self.assertEqual(origin["receipt"], independent)
        baseline = BuildSelection("dev", None, None, ("test", "build"), verification="baseline")
        with patch.dict(os.environ, context, clear=True), \
             patch("cad_model_ci.promotion.git", side_effect=["source", "tree"]):
            write_receipt(self.root, self.project, "dev", baseline, primary_modules, models, reused_dev=origin)

        # The primary stable build's own scope is truthful and separate.
        self.write(self.model / "verification-scope.json",
                   {"profile": "baseline", "qualification": "deferred"})
        expected = receipt(self.project, "source", "tree", 17, primary_modules, models)

        def publish_reuse():
            with patch.dict(os.environ, context, clear=True), \
                 patch("cad_model_ci.promotion.git",
                       side_effect=["target", "parent source", "tree", "tree"]), \
                 patch("cad_model_ci.promotion._json",
                       side_effect=[[merged_pr], {"workflow_runs": [promotion_run]}]), \
                 patch("cad_model_ci.promotion.subprocess.run", side_effect=download):
                return reusable_promotion(self.root, self.project, primary_modules, models)

        reused, reason = publish_reuse()
        self.assertEqual(reason, "exact-promotion-receipt")
        self.assertEqual(reused["receipt"], expected)
        self.complete_stable_baseline("target")
        with patch("cad_model_ci.promotion.git", side_effect=["target", "tree"]):
            retain_reused_promotion(self.root, self.project, reused)
        installed = self.scope / "qualification"
        self.assertFalse((self.output / STABLE_REUSED).exists())
        validate_bundle(self.root, installed, expected, self.project)
        self.assertEqual(json.loads((installed / ORIGIN).read_text()), origin)
        self.assertEqual(origin["receipt"]["modules"], [])
        self.assertEqual(expected["modules"], ["build", "ci"])
        # The independent receipt must not invent unrelated modules.
        for invalid in (["unknown"], ["build", "build"], ["ci", "build"]):
            self.write(installed / ORIGIN, {**origin, "receipt": {**independent, "modules": invalid}})
            with self.assertRaisesRegex(ValueError, "origin"):
                validate_bundle(self.root, installed, expected, self.project)
        self.write(installed / ORIGIN, origin)
        self.assertEqual(json.loads((installed / "build-plan.json").read_text())["namespace"], "dev")
        self.assertEqual(json.loads((self.model / "verification-scope.json").read_text())["profile"],
                         "baseline")
        # A subsequently incomplete archive must not install partial proof.
        shutil.rmtree(installed)
        (self.output / BUNDLE / "models/box/assembly-verification.json").unlink()
        reused, reason = publish_reuse()
        self.assertIsNone(reused)
        self.assertEqual(reason, "no-successful-matching-receipt")
        self.assertFalse(installed.exists())

    def test_staged_promotion_requires_successful_unchanged_baseline_and_complete_proof(self):
        models = discover_models(self.root, self.project)
        expected = receipt(self.project, "source", "tree", 17, (), models)
        reused = {"receipt": expected, "stable_source_sha": "target",
                  "run_id": 123, "run_attempt": 2}
        stage_bundle(self.root, self.project, expected)
        staged = self.output / STABLE_REUSED
        staged.parent.mkdir(parents=True)
        (self.output / BUNDLE).rename(staged)
        self.complete_stable_baseline("target")
        installed = self.scope / "qualification"
        plan_path = self.scope / "build-plan.json"
        plan = json.loads(plan_path.read_text())
        host = self.scope / "host-performance.json"
        report = json.loads(host.read_text())

        def retain(identities=("target", "tree")):
            with patch("cad_model_ci.promotion.git", side_effect=identities):
                retain_reused_promotion(self.root, self.project, reused)

        with self.assertRaisesRegex(ValueError, "source changed"):
            retain(("other", "tree"))
        with self.assertRaisesRegex(ValueError, "source changed"):
            retain(("target", "other"))
        self.completed_plan(plan_path, {**plan, "verification": "full"})
        with self.assertRaisesRegex(ValueError, "stable baseline"):
            retain()
        self.completed_plan(plan_path, plan)
        self.write(host, {**report, "status": "failed"})
        with self.assertRaisesRegex(ValueError, "completion report"):
            retain()
        self.write(host, report)

        proof = staged / "models/box/reference-comparison.json"
        original = proof.read_bytes()
        proof.unlink()
        with self.assertRaises(OSError):
            retain()
        self.assertFalse(installed.exists())
        proof.write_bytes(original)

        self.write(staged / RECEIPT, {**expected, "source_sha": "other"})
        with self.assertRaisesRegex(ValueError, "receipt mismatch"):
            retain()
        self.write(staged / RECEIPT, expected)
        installed.mkdir()
        with self.assertRaisesRegex(ValueError, "destination already exists"):
            retain()
        installed.rmdir()

        # Missing staged evidence cannot be treated as a successful reuse.
        temporary = self.output / "temporarily-absent"
        staged.rename(temporary)
        with self.assertRaises(OSError):
            retain()
        temporary.rename(staged)
        self.assertFalse(installed.exists())
        retain()
        self.assertTrue(installed.is_dir())
        self.assertFalse(staged.exists())
        validate_bundle(self.root, installed, expected, self.project)

    def report_only_fixture(self):
        """Create real ancestor and target commits plus a complete older bundle."""
        from cad_model_ci.promotion import git
        git(self.root, "init", "-q")
        git(self.root, "config", "user.email", "test@example.invalid")
        git(self.root, "config", "user.name", "Test")
        (self.root / ".gitignore").write_text("build/\n")
        git(self.root, "add", "models", ".gitignore")
        git(self.root, "commit", "-qm", "CAD inputs")
        prior = git(self.root, "rev-parse", "HEAD")
        prior_tree = git(self.root, "rev-parse", "HEAD^{tree}")
        report = self.root / "docs/dhf/changes/0153-example.md"
        report.parent.mkdir(parents=True)
        report.write_text("A report, not a CAD input.")
        git(self.root, "add", "docs")
        git(self.root, "commit", "-qm", "Change report")
        target = git(self.root, "rev-parse", "HEAD")
        target_tree = git(self.root, "rev-parse", "HEAD^{tree}")

        scope = self.output / "dev"
        shutil.copytree(self.scope, scope)
        path = scope / "build-plan.json"
        plan = json.loads(path.read_text())
        plan.update(namespace="dev", source_sha=prior)
        for row in plan["models"]:
            row["built_source_sha"] = prior
        self.completed_plan(path, plan)
        models = discover_models(self.root, self.project)
        selection = BuildSelection("dev", None, None, ("test", "build"), verification="full")
        with patch("cad_model_ci.promotion.git", side_effect=[prior, prior_tree]):
            retain_dev_qualification(self.root, self.project, "dev", selection, (), models)
        original = receipt(self.project, prior, prior_tree, None, (), models)
        expected = receipt(self.project, target, target_tree, 17, (), models)
        return models, original, expected

    def test_main_output_reuse_checks_real_generated_scope_and_actual_runtime(self):
        from cad_model_ci.promotion import git
        models, original, expected = self.report_only_fixture()
        prior, target = original["source_sha"], expected["source_sha"]
        image = {"id": "sha256:" + "a" * 64,
                 "repo_digests": ["example/runtime@sha256:" + "b" * 64]}
        # Full promotion proof from the exact DEV source, using the existing
        # validator and its independent model evidence fixture.
        path = self.scope / "build-plan.json"
        plan = json.loads(path.read_text())
        plan["source_sha"] = target
        for row in plan["models"]:
            row["built_source_sha"] = target
        self.completed_plan(path, plan)
        host = path.with_name("host-performance.json")
        self.write(host, {**json.loads(host.read_text()), "runtime_image": image})
        stage_bundle(self.root, self.project, expected)
        staged = self.output / STABLE_REUSED
        staged.parent.mkdir(parents=True)
        (self.output / BUNDLE).rename(staged)
        shutil.rmtree(self.scope)
        full_host = staged / "host-performance.json"
        full_report = json.loads(full_host.read_text())

        # Materialize a complete older MAIN baseline from the actual plan
        # resolver and publisher, not the full-proof fixture's reduced plan.
        git(self.root, "checkout", "--detach", prior)
        candidate = self.output / "old-main"
        baseline = resolve_plan(repo=self.root, project=self.project, models=models,
                                selected_ids=("box",), namespace="main",
                                source_ref="main", verification="baseline")
        for row in baseline["models"]:
            for name in (row["commands"], *row["native"].values(),
                         *(item["path"] for item in row["snapshots"])):
                if name is not None:
                    artifact = candidate / name
                    artifact.parent.mkdir(parents=True, exist_ok=True)
                    artifact.write_bytes(b"fixture")
        write_plan(candidate, baseline)
        self.completed_plan(candidate / "build-plan.json", baseline)
        host = candidate / "host-performance.json"
        self.write(host, {**json.loads(host.read_text()), "runtime_image": image})

        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        root = Path(temporary.name)
        generated = root / "generated"
        generated.mkdir()
        remote = root / "origin.git"
        _update_scope(worktree=generated, candidate_scope=candidate,
                      candidate_plan=baseline, active_ids={"box"},
                      namespace="main", full=True)
        git(root, "init", "--bare", str(remote))
        git(generated, "init", "-b", "build")
        git(generated, "config", "user.email", "test@example.invalid")
        git(generated, "config", "user.name", "Test")
        git(generated, "add", ".")
        git(generated, "commit", "-qm", "older published MAIN")
        git(generated, "remote", "add", "origin", str(remote))
        git(generated, "push", "origin", "build")
        generated_sha = git(generated, "rev-parse", "HEAD")

        merged = git(self.root, "commit-tree", expected["source_tree"], "-p", prior,
                     "-p", target, "-m", "Promotion")
        git(self.root, "checkout", "--detach", merged)
        git(self.root, "remote", "add", "origin", str(remote))
        git(self.root, "push", "origin", "HEAD:refs/heads/main")
        reused = {"receipt": expected, "stable_source_sha": merged,
                  "run_id": 25, "run_attempt": 1}
        self.assertEqual(git(self.root, "status", "--porcelain"), "")
        original_files = {file.relative_to(staged): file.read_bytes()
                          for file in staged.rglob("*") if file.is_file()}
        remote_before = git(remote, "show-ref")
        with patch("cad_model_ci.promotion.pull_runtime", return_value=image) as pull:
            evidence, reason = reusable_main_output(self.root, self.project, models, reused)
        self.assertEqual(reason, "complete-unchanged-main-output")
        pull.assert_called_once_with(self.root, self.project.solidcraft.image)
        self.assertEqual(evidence["model_source_sha"], prior)
        self.assertEqual(evidence["generated_sha"], generated_sha)
        self.assertEqual(evidence["completed_plan_sha256"], plan_digest(baseline))
        self.assertEqual(evidence["runtime_image"], image)
        retain_reused_main_output(self.root, self.project, reused, evidence)
        self.assertEqual(git(remote, "show-ref"), remote_before)
        self.assertFalse(self.scope.exists())
        self.assertEqual({file.relative_to(staged): file.read_bytes()
                          for file in staged.rglob("*") if file.is_file()}, original_files)

        # A different full-proof image must reject before attempting a pull.
        self.write(full_host, {**full_report, "runtime_image": None})
        with patch("cad_model_ci.promotion.pull_runtime") as pull, \
             patch("cad_model_ci.promotion.published_main_snapshot") as snapshot:
            self.assertEqual(reusable_main_output(self.root, self.project, models, reused),
                             (None, "published-main-runtime-evidence-mismatch"))
            pull.assert_not_called()
            snapshot.assert_not_called()
        self.write(full_host, full_report)
        with patch("cad_model_ci.promotion.pull_runtime", return_value={**image, "id": "changed"}):
            self.assertEqual(reusable_main_output(self.root, self.project, models, reused),
                             (None, "published-main-runtime-changed"))
        with patch("cad_model_ci.promotion.pull_runtime", side_effect=OSError("unavailable")):
            self.assertEqual(reusable_main_output(self.root, self.project, models, reused),
                             (None, "published-main-evidence-unavailable"))

        required = staged / "models/box/reference-comparison.json"
        original_bytes = required.read_bytes()
        required.unlink()
        with self.assertRaises(OSError):
            retain_reused_main_output(self.root, self.project, reused, evidence)
        required.write_bytes(original_bytes)
        self.source.write_text("# dirty model")
        with patch("cad_model_ci.promotion.pull_runtime") as pull:
            self.assertEqual(reusable_main_output(self.root, self.project, models, reused),
                             (None, "published-main-dirty-source"))
            pull.assert_not_called()
        with self.assertRaisesRegex(ValueError, "checkout changed"):
            retain_reused_main_output(self.root, self.project, reused, evidence)
        git(self.root, "reset", "--hard", merged)

        # A changed source or missing legacy metadata must fail before
        # materializing any generated model files or acquiring Docker.
        self.source.write_text("# new committed geometry")
        git(self.root, "add", "models")
        git(self.root, "commit", "-qm", "geometry change")
        changed = git(self.root, "rev-parse", "HEAD")
        changed_receipt = {**expected, "source_tree": git(self.root, "rev-parse", "HEAD^{tree}")}
        with patch("cad_model_ci.promotion.published_main_snapshot") as snapshot, \
             patch("cad_model_ci.promotion.pull_runtime") as pull:
            self.assertEqual(reusable_main_output(
                self.root, self.project, models,
                {**reused, "stable_source_sha": changed, "receipt": changed_receipt}),
                (None, "published-main-inputs-changed-or-unavailable"))
            snapshot.assert_not_called()
            pull.assert_not_called()
        git(self.root, "reset", "--hard", merged)
        (generated / "main/completed-build-plan.json").unlink()
        git(generated, "add", "main")
        git(generated, "commit", "-qm", "legacy output without completed plan")
        git(generated, "push", "origin", "build")
        with patch("cad_model_ci.promotion.published_main_snapshot") as snapshot, \
             patch("cad_model_ci.promotion.pull_runtime") as pull:
            self.assertEqual(reusable_main_output(self.root, self.project, models, reused),
                             (None, "published-main-evidence-unavailable"))
            snapshot.assert_not_called()
            pull.assert_not_called()

    def test_report_only_evidence_roundtrip_preserves_original_results(self):
        from cad_model_ci.promotion import git
        models, original, expected = self.report_only_fixture()
        prior, target = original["source_sha"], expected["source_sha"]
        event = self.root / "event.json"
        self.write(event, {"pull_request": {
            "head": {"repo": {"full_name": "owner/repo"}, "ref": "dev", "sha": target},
            "base": {"repo": {"full_name": "owner/repo"}, "ref": "main"}}})
        context = {"GH_TOKEN": "token", "GITHUB_REPOSITORY": "owner/repo",
                   "GITHUB_EVENT_NAME": "pull_request", "GITHUB_HEAD_REF": "dev",
                   "GITHUB_BASE_REF": "main", "GITHUB_EVENT_PATH": str(event),
                   "GITHUB_REF": "refs/pull/17/merge"}
        run = {"id": 25, "run_attempt": 2, "event": "workflow_dispatch", "head_branch": "dev",
               "head_repository": {"full_name": "owner/repo"}, "path": ".github/workflows/ci.yml",
               "display_title": f"Catalog qualification {prior}", "status": "completed",
               "conclusion": "success"}
        archive = self.output / DEV_BUNDLE
        plan_bytes = (archive / "build-plan.json").read_bytes()
        original_files = {p.relative_to(archive): p.read_bytes() for p in archive.rglob("*")
                          if p.is_file() and p.name != RECEIPT}
        original_run = subprocess.run
        downloads = []

        def download(command, **kwargs):
            if command[:3] != ["gh", "run", "download"]:
                return original_run(command, **kwargs)
            name = command[command.index("--name") + 1]
            downloads.append(name)
            source = {f"dev-full-qualification-{prior}-25-2": archive,
                      f"stable-promotion-{target}-123-3": self.output / BUNDLE}[name]
            destination = Path(command[command.index("--dir") + 1])
            shutil.copytree(source, destination, dirs_exist_ok=True)

        with patch.dict(os.environ, context, clear=True), \
             patch("cad_model_ci.promotion._json", return_value={"workflow_runs": [run]}), \
             patch("cad_model_ci.promotion.subprocess.run", side_effect=download):
            origin, reason = reusable_dev_qualification(self.root, self.project, (), models)
            self.assertEqual(reason, "unchanged-cad-inputs-dev-full-qualification")
            self.assertEqual(origin["receipt"], original)
            selection = BuildSelection("dev", None, None, ("test", "build"), verification="baseline")
            write_receipt(self.root, self.project, "dev", selection, (), models, reused_dev=origin)
        bundle = self.output / BUNDLE
        validate_bundle(self.root, bundle, expected, self.project)
        self.assertEqual((bundle / "build-plan.json").read_bytes(), plan_bytes)
        self.assertEqual(json.loads((bundle / RECEIPT).read_text()), expected)
        self.assertEqual(json.loads((bundle / ORIGIN).read_text()), origin)
        for path, content in original_files.items():
            self.assertEqual((bundle / path).read_bytes(), content)

        # Simulate the real stable merge: the checked-out tree is the exact PR head.
        merged = git(self.root, "commit-tree", expected["source_tree"], "-p", prior,
                     "-p", target, "-m", "Promotion")
        git(self.root, "update-ref", "HEAD", merged)
        merged_pr = {"number": 17, "merged_at": "date", "merge_commit_sha": merged,
                     "head": {"ref": "dev", "sha": target, "repo": {"full_name": "owner/repo"}},
                     "base": {"ref": "main", "repo": {"full_name": "owner/repo"}}}
        promotion_run = {"id": 123, "run_attempt": 3, "event": "pull_request",
                         "head_sha": target, "head_branch": "dev",
                         "head_repository": {"full_name": "owner/repo"},
                         "path": ".github/workflows/ci.yml", "display_title": "CI 17/merge",
                         "status": "completed", "conclusion": "success"}
        with patch.dict(os.environ, context, clear=True), \
             patch("cad_model_ci.promotion._json",
                   side_effect=[[merged_pr], {"workflow_runs": [promotion_run]}]), \
             patch("cad_model_ci.promotion.subprocess.run", side_effect=download):
            reused, reason = reusable_promotion(self.root, self.project, (), models)
        self.assertEqual(reason, "exact-promotion-receipt")
        self.assertEqual(reused["receipt"], expected)
        self.complete_stable_baseline(merged)
        retain_reused_promotion(self.root, self.project, reused)
        installed = self.scope / "qualification"
        self.assertFalse((self.output / STABLE_REUSED).exists())
        validate_bundle(self.root, installed, expected, self.project)
        for path, content in original_files.items():
            self.assertEqual((installed / path).read_bytes(), content)
        self.assertEqual(len(downloads), 2)

        for invalid in (
            {**origin, "kind": "exact-dev-full-qualification"},
            {**origin, "receipt": {**original, "source_tree": "0" * 40}},
            {**origin, "receipt": {**original, "source_sha": "f" * 40}},
            {**origin, "receipt": {**original, "models": []}},
        ):
            self.write(installed / ORIGIN, invalid)
            with self.assertRaisesRegex(ValueError, "origin"):
                validate_bundle(self.root, installed, expected, self.project)
        self.write(installed / ORIGIN, origin)
        # Rebinding the outer receipt to a revision with changed geometry
        # must still fail, even though its original full archive is complete.
        self.source.write_text("# changed geometry")
        git(self.root, "add", "models")
        git(self.root, "commit", "-qm", "changed geometry")
        changed = {**expected, "source_sha": git(self.root, "rev-parse", "HEAD"),
                   "source_tree": git(self.root, "rev-parse", "HEAD^{tree}")}
        self.write(installed / RECEIPT, changed)
        with self.assertRaisesRegex(ValueError, "origin"):
            validate_bundle(self.root, installed, changed, self.project)
        git(self.root, "reset", "--hard", merged)
        self.write(installed / RECEIPT, expected)
        (installed / "models/box/reference-comparison.json").unlink()
        with self.assertRaises(OSError):
            validate_bundle(self.root, installed, expected, self.project)

    def test_report_only_reuse_prefers_exact_and_rejects_changed_inputs(self):
        from cad_model_ci.promotion import git
        models, original, expected = self.report_only_fixture()
        prior, target = original["source_sha"], expected["source_sha"]
        event = self.root / "event.json"
        self.write(event, {"pull_request": {
            "head": {"repo": {"full_name": "owner/repo"}, "ref": "dev", "sha": target},
            "base": {"repo": {"full_name": "owner/repo"}, "ref": "main"}}})
        context = {"GH_TOKEN": "token", "GITHUB_REPOSITORY": "owner/repo",
                   "GITHUB_EVENT_NAME": "pull_request", "GITHUB_HEAD_REF": "dev",
                   "GITHUB_BASE_REF": "main", "GITHUB_EVENT_PATH": str(event)}
        older = {"id": 25, "run_attempt": 2, "event": "workflow_dispatch", "head_branch": "dev",
                 "head_repository": {"full_name": "owner/repo"}, "path": ".github/workflows/ci.yml",
                 "display_title": f"Catalog qualification {prior}", "status": "completed",
                 "conclusion": "success"}
        exact = {**older, "id": 26, "display_title": f"Catalog qualification {target}"}
        with patch.dict(os.environ, context, clear=True), \
             patch("cad_model_ci.promotion._json", return_value={"workflow_runs": [older, exact]}), \
             patch("cad_model_ci.promotion._download_dev_bundle",
                   return_value={**expected, "pull_request": None}) as download:
            origin, reason = reusable_dev_qualification(self.root, self.project, (), models)
            self.assertEqual(reason, "exact-dev-full-qualification")
            self.assertEqual(origin["run_id"], 26)
            download.assert_called_once()
            self.assertEqual(download.call_args.args[1], exact)

        self.source.write_text("# changed geometry")
        git(self.root, "add", "models")
        git(self.root, "commit", "-qm", "Changed CAD input")
        changed = git(self.root, "rev-parse", "HEAD")
        self.write(event, {"pull_request": {
            "head": {"repo": {"full_name": "owner/repo"}, "ref": "dev", "sha": changed},
            "base": {"repo": {"full_name": "owner/repo"}, "ref": "main"}}})
        with patch.dict(os.environ, context, clear=True), \
             patch("cad_model_ci.promotion._json", return_value={"workflow_runs": [older]}), \
             patch("cad_model_ci.promotion._download_dev_bundle") as download:
            origin, reason = reusable_dev_qualification(self.root, self.project, (), models)
            self.assertIsNone(origin)
            self.assertEqual(reason, "no-complete-exact-dev-evidence")
            download.assert_not_called()

    def test_complete_full_pr_candidate_archive_preserves_test_namespace(self):
        scope = self.output / "test"
        shutil.copytree(self.scope, scope)
        path = scope / "build-plan.json"
        plan = json.loads(path.read_text())
        self.completed_plan(path, {**plan, "namespace": "test"})
        models = discover_models(self.root, self.project)
        selection = BuildSelection("feature/test", ("ci",), ("box",),
                                   ("test", "build"), output_scope="test", verification="full")
        event = self.root / "event.json"
        self.write(event, {"pull_request": {"number": 17,
            "head": {"repo": {"full_name": "owner/repo"}, "ref": "feature/test", "sha": "source"},
            "base": {"repo": {"full_name": "owner/repo"}, "ref": "dev"}}})
        context = {"GITHUB_EVENT_NAME": "pull_request", "GITHUB_BASE_REF": "dev",
                   "GITHUB_REPOSITORY": "owner/repo", "GITHUB_EVENT_PATH": str(event),
                   "GITHUB_REF": "refs/pull/17/merge"}
        with patch.dict(os.environ, context, clear=True), \
             patch("cad_model_ci.promotion.git", side_effect=["source", "tree"]):
            retain_full_dev_candidate(self.root, self.project, "feature/test",
                                      selection, (), models, "test")
        bundle = self.output / CANDIDATE_BUNDLE
        expected = receipt(self.project, "source", "tree", 17, (), models)
        validate_bundle(self.root, bundle, expected, self.project, namespace="test")
        self.assertFalse((self.output / DEV_BUNDLE).exists())

    def test_partial_or_fork_candidate_cannot_create_full_artifact(self):
        selection = BuildSelection("feature/test", (), (), ("test", "build"), verification="full")
        event = self.root / "event.json"
        self.write(event, {"pull_request": {"number": 17,
            "head": {"repo": {"full_name": "fork/repo"}, "ref": "feature/test", "sha": "source"},
            "base": {"repo": {"full_name": "owner/repo"}, "ref": "dev"}}})
        context = {"GITHUB_EVENT_NAME": "pull_request", "GITHUB_BASE_REF": "dev",
                   "GITHUB_REPOSITORY": "owner/repo", "GITHUB_EVENT_PATH": str(event),
                   "GITHUB_REF": "refs/pull/17/merge"}
        with patch.dict(os.environ, context, clear=True):
            retain_full_dev_candidate(self.root, self.project, "feature/test",
                                      selection, (), (), "dev")
            with patch("cad_model_ci.promotion.git", return_value="source"):
                retain_full_dev_candidate(self.root, self.project, "feature/test", selection,
                                          (), discover_models(self.root, self.project), "dev")
        self.assertFalse((self.output / CANDIDATE_BUNDLE).exists())


if __name__ == "__main__":
    unittest.main()
