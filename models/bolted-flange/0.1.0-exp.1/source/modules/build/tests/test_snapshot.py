"""Check that the verification profiles select the intended native gates."""
import json
import runpy
from pathlib import Path
import tempfile
import unittest

import yaml
from unittest.mock import Mock, patch

from cad_model_build.snapshot import execute_model


class SnapshotVerificationTests(unittest.TestCase):
    def execute(self, profile, *, sidecar=True, contract=True,
                fail_checks=False, required_checks=False, model_tests=None,
                assembly=False, shared=False):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / "cbpf" / "model.py"
            (root / "ci.yml").touch()
            source.parent.mkdir()
            (root / "verify").mkdir()
            if sidecar:
                code = "def test_example(model): pass\n"
                if shared:
                    code += "REUSE_ASSEMBLY_EDITS = {'test_example': ('width', 2)}\n"
                (root / "verify" / "model.verify.py").write_text(code)
            if contract:
                (root / "verify" / "model.expected.yml").write_text(yaml.safe_dump({
                    "tolerance_mm": 0.001, "tolerance_mm3": 0.01,
                    "bodies": [{"closed": True}],
                    "parameters": {}, "reference_step": {},
                    "model_checks": required_checks,
                    **({"assembly": {}} if assembly else {}),
                }))
            engine, backend = Mock(), Mock(trace=[])
            engine.measure.return_value = []
            engine.load_file_model.return_value.to_dict.return_value = {}
            engine.load_file_model.return_value.drawings = ()
            engine.execute.return_value.simulated = False
            batch = Mock(models=[])
            batch.session.return_value = (engine, backend)
            with (
                patch("cad_model_build.snapshot.reset_document", return_value="doc"),
                patch("cad_model_build.snapshot.verify_measurements") as nominal,
                patch("cad_model_build.snapshot.verify_current_parameters", return_value={}) as baseline,
                patch("cad_model_build.snapshot.verify_saved_parameters") as legacy,
                patch("cad_model_build.snapshot.verify_saved_reference") as reference,
                patch("cad_model_build.snapshot.verify_model_checks") as checks,
                patch("cad_model_build.snapshot.runpy.run_path", wraps=runpy.run_path) as load_tests,
                patch("cad_model_build.snapshot.observe_assembly",
                      return_value={"placement_labels": {"Part": {"path": [1]}}}),
                patch("cad_model_build.snapshot.SharedAssemblyEditChecks") as shared_runner,
            ):
                if fail_checks:
                    checks.side_effect = RuntimeError("design assertion failed")
                scope_path = root / "verification-scope.json"
                try:
                    execute_model(source=source, saved=root / "model.sc",
                                  commands=root / "commands.json", batch=batch,
                                  verification=profile, model_tests=model_tests)
                except RuntimeError:
                    scope = json.loads(scope_path.read_text())
                    self.assertEqual(scope["status"], "failed")
                    self.assertNotEqual(scope["qualification"], "performed")
                    if fail_checks:
                        self.assertEqual(scope["selected_model_tests"], ["test_example"])
                    else:
                        nominal.assert_not_called()
                        checks.assert_not_called()
                    raise
                scope = json.loads(scope_path.read_text())
                self.assertEqual(scope["status"], "passed")
                self.assertEqual(load_tests.call_count, checks.call_count + shared_runner.call_count)
                if checks.called:
                    self.assertEqual([name for name, _ in checks.call_args.kwargs["tests"]],
                                     scope["selected_model_tests"])
                    self.assertEqual(checks.call_args.kwargs["test_selection"], scope["model_test_selection"])
                    self.assertEqual(checks.call_args.kwargs["verification"], profile)
                    self.assertEqual(scope["selected_model_tests"], ["test_example"])
                elif shared_runner.called:
                    self.assertEqual(scope["model_checks_execution"], "shared-assembly-edits")
                    self.assertEqual(shared_runner.call_args.kwargs["verification"], profile)
                    self.assertEqual(scope["selected_model_tests"], ["test_example"])
                    self.assertEqual([name for name, _ in shared_runner.call_args.args[0]],
                                     ["test_example"])
                    self.assertEqual(legacy.call_args.kwargs["on_assembly_edit"],
                                     shared_runner.return_value.observe)
                    shared_runner.return_value.finish.assert_called_once()
                    shared_runner.return_value.write.assert_called_once()
                else:
                    self.assertEqual(scope["selected_model_tests"], [])
                    self.assertEqual(scope["model_test_selection"], "not_requested")
                return (baseline.call_count, legacy.call_count, checks.call_count,
                        reference.call_count, scope["model_checks"])

    def test_early_failure_has_explicit_scope_and_available_session_trace(self):
        for method, stage in (
                ("session", "session"), ("reset", "document_reset"),
                ("load_file_model", "load_model"), ("execute", "execute_model"),
                ("measure", "measure_save"), ("save", "measure_save")):
            with self.subTest(method=method), tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp)
                engine, backend = Mock(), Mock(trace=[{"old": True}])
                engine.load_file_model.return_value.to_dict.return_value = {}
                engine.load_file_model.return_value.drawings = ()
                engine.execute.return_value.simulated = False
                engine.measure.return_value = []
                batch = Mock(models=[])
                batch.session.return_value = (engine, backend)
                with (patch("cad_model_build.snapshot.reset_document", return_value="doc") as reset,
                      patch("cad_model_build.snapshot._verify_model") as verify):
                    failed = (batch.session if method == "session" else
                              reset if method == "reset" else getattr(engine, method))
                    failed.side_effect = RuntimeError(f"{method} failed")
                    with self.assertRaisesRegex(RuntimeError, f"{method} failed"):
                        execute_model(source=root / "model.py", saved=root / "model.sc",
                                      commands=root / "solidcraft.json", batch=batch)
                    verify.assert_not_called()
                scope = json.loads((root / "verification-scope.json").read_text())
                self.assertEqual(scope["status"], "failed")
                self.assertNotEqual(scope["qualification"], "performed")
                self.assertEqual(scope["failure_stage"], stage)
                self.assertEqual(scope["error"]["message"], f"{method} failed")
                self.assertFalse((root / "solidcraft.json").exists())
                if method == "session":
                    self.assertFalse((root / "session.json").exists())
                else:
                    self.assertEqual(json.loads((root / "session.json").read_text()), [])

    def test_baseline_does_not_run_parameter_edit_suites(self):
        self.assertEqual(self.execute("baseline"), (1, 0, 0, 0, False))

    def test_focused_runs_model_owned_suite_without_full_checks(self):
        self.assertEqual(self.execute("focused"), (1, 0, 1, 0, True))

    def test_full_runs_both_model_owned_and_legacy_suites(self):
        self.assertEqual(self.execute("full"), (0, 1, 1, 1, True))

    def test_regression_preserves_saved_and_reference_checks(self):
        self.assertEqual(self.execute("regression"), (0, 1, 1, 1, True))
        self.assertEqual(self.execute("regression", sidecar=False), (0, 1, 0, 1, False))

    def test_assembly_sidecar_is_loaded_once_without_shared_edits(self):
        for profile in ("full", "regression"):
            with self.subTest(profile=profile):
                self.assertEqual(self.execute(profile, assembly=True), (0, 1, 1, 1, True))

    def test_shared_assembly_edits_keep_full_checks_in_both_modes(self):
        for profile in ("full", "regression"):
            with self.subTest(profile=profile):
                self.assertEqual(self.execute(profile, assembly=True, shared=True),
                                 (0, 1, 0, 1, True))
        self.assertEqual(self.execute("focused", assembly=True, shared=True), (1, 0, 1, 0, True))
        self.assertEqual(self.execute("baseline", assembly=True, shared=True), (1, 0, 0, 0, False))

    def test_explicit_groups_reach_the_native_runner(self):
        groups = {"model": ["test_example"], "regression": ["test_example"]}
        self.assertEqual(self.execute("regression", model_tests=groups), (0, 1, 1, 1, True))
        self.assertEqual(self.execute("full", model_tests=groups), (0, 1, 1, 1, True))
        with self.assertRaisesRegex(RuntimeError, "require model.verify.py"):
            self.execute("full", sidecar=False, model_tests=groups)

    def test_unknown_explicit_test_fails_before_verification(self):
        with self.assertRaisesRegex(RuntimeError, "Unknown tests"):
            self.execute("full", model_tests={"model": ["test_example"],
                                             "regression": ["test_missing"]})

    def test_regression_failure_is_not_swallowed(self):
        with self.assertRaisesRegex(RuntimeError, "design assertion failed"):
            self.execute("regression", fail_checks=True)

    def test_full_without_sidecar_preserves_legacy_checks(self):
        self.assertEqual(self.execute("full", sidecar=False), (0, 1, 0, 1, False))

    def test_full_model_owned_failure_is_not_swallowed(self):
        with self.assertRaisesRegex(RuntimeError, "design assertion failed"):
            self.execute("full", fail_checks=True)

    def test_full_sidecar_requires_independent_contract(self):
        with self.assertRaisesRegex(RuntimeError, "needs a model contract"):
            self.execute("full", contract=False)

    def test_migrated_contract_cannot_silently_lose_model_checks(self):
        for profile in ("baseline", "focused", "regression", "full"):
            with self.subTest(profile=profile):
                with self.assertRaisesRegex(RuntimeError, "requires its model-owned Python tests"):
                    self.execute(profile, sidecar=False, required_checks=True)

    def test_model_checks_declaration_must_be_boolean(self):
        with self.assertRaisesRegex(RuntimeError, "must be a boolean"):
            self.execute("full", required_checks="yes")
