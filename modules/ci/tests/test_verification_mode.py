import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from cad_model_ci.__main__ import _output_namespace, _selection, main, model_selection, verification_mode
from cad_model_build.config import ForgePin, ProjectConfig, SolidCraftPin
from cad_model_ci.config import BuildSelection, load_build
from cad_model_ci.history import last_successful_dev_sha
from cad_model_build.config import ModelConfig


class VerificationModeTests(unittest.TestCase):
    def project(self, snapshot="step0100"):
        return ProjectConfig("main", "dev", "build", ForgePin("owner/forge", "pin", snapshot),
                             SolidCraftPin("example/runtime:v1", "0.57.0"), Path("models"), Path("build"))

    def selection(self, mode=None):
        return BuildSelection("feature/test", None, None, ("build",), verification=mode)

    @patch.dict(os.environ, {"GITHUB_BASE_REF": "dev"}, clear=True)
    def test_exp_uses_its_own_output_namespace(self):
        self.assertEqual(_output_namespace(self.project(), "exp", self.selection("full")), "exp")
        self.assertEqual(_output_namespace(self.project(), "feature/test", self.selection()), "dev")

    @patch.dict(os.environ, {}, clear=True)
    def test_exp_requires_explicit_active_selection(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            models = (ModelConfig("part", Path("models/part"), (), (), ()),
                      ModelConfig("parked", Path("models/parked"), (), (), (), process=False))
            with self.assertRaisesRegex(ValueError, "explicit"):
                _selection(repo, self.project(), "exp", (), models)
            raw = ("schema: 1\nbranch: exp\nmodules: [ci]\nmodels: [part]\n"
                   "tasks: [test, build]\nverification: regression\n")
            path = repo / "build.yml"
            path.write_text(raw)
            self.assertEqual(_selection(repo, self.project(), "exp", (), models).models, ("part",))
            for invalid in (raw.replace("[part]", "all"), raw.replace("[part]", "[parked]"),
                            raw.replace("regression", "baseline"), raw + "output: {scope: test}\n"):
                path.write_text(invalid)
                with self.assertRaises(ValueError):
                    _selection(repo, self.project(), "exp", (), models)

    @patch.dict(os.environ, {"GITHUB_EVENT_NAME": "pull_request", "GITHUB_BASE_REF": "exp"}, clear=True)
    def test_exp_pr_uses_persistent_request_without_dev_impact(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            (repo / "build.yml").write_text(
                "schema: 1\nbranch: exp\nmodules: []\nmodels: [part]\n"
                "tasks: [build]\nverification: full\n")
            part = ModelConfig("part", Path("models/part"), (), (), ())
            parked = ModelConfig("other", Path("models/other"), (), (), (), process=False)
            selection = _selection(repo, self.project(), "issue/1-exp", (), (part, parked))
            self.assertEqual(selection.branch, "issue/1-exp")
            self.assertEqual(selection.models, ("part",))
            self.assertEqual(_output_namespace(self.project(), selection.branch, selection), "exp")
            self.assertIs(model_selection(self.project(), selection.branch, selection, (part, parked)), selection)
            with self.assertRaisesRegex(ValueError, "exactly one"):
                _selection(repo, self.project(), "issue/1-exp", (), (part, ModelConfig(
                    "other", Path("models/other"), (), (), ())))
            with self.assertRaisesRegex(ValueError, "temporary branch"):
                _selection(repo, self.project(), "dev", (), (part,))

    @patch.dict(os.environ, {"GITHUB_EVENT_NAME": "pull_request", "GITHUB_BASE_REF": "dev"}, clear=True)
    def test_exp_cannot_be_promoted_to_dev(self):
        with self.assertRaisesRegex(ValueError, "cannot be promoted"):
            _selection(Path("."), self.project(), "exp", (), ())

    @patch("cad_model_ci.__main__.discover_modules")
    @patch("cad_model_ci.__main__.current_branch", return_value="exp")
    @patch("cad_model_ci.__main__.load_project")
    def test_exp_cannot_start_independent_dev_qualification(self, load, branch, discover):
        load.return_value = self.project()
        with self.assertRaises(SystemExit) as failure:
            main(["--qualification"])
        self.assertEqual(failure.exception.code, 2)
        discover.assert_not_called()

    @patch.dict(os.environ, {}, clear=True)
    def test_exp_can_run_only_software_tests(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            path = repo / "build.yml"
            raw = "schema: 1\nbranch: exp\nmodules: [ci]\nmodels: []\ntasks: [test]\n"
            path.write_text(raw)
            selection = _selection(repo, self.project(), "exp", (), ())
            self.assertEqual(selection.tasks, ("test",))
            self.assertEqual(selection.models, ())
            self.assertIsNone(selection.verification)
            for bad in (raw.replace("[ci]", "[]"), raw.replace("models: []", "models: all"),
                        raw.replace("models: []", "models: [part]"),
                        raw.replace("tasks: [test]", "tasks: [test, build]")):
                path.write_text(bad)
                with self.assertRaises(ValueError):
                    _selection(repo, self.project(), "exp", (), ())

    @patch.dict(os.environ, {"GITHUB_BASE_REF": "dev"}, clear=True)
    def test_dev_defaults_to_baseline_but_can_explicitly_request_full(self):
        self.assertEqual(verification_mode(self.project(), "feature/test", self.selection()), "baseline")
        self.assertEqual(verification_mode(self.project(), "feature/test", self.selection("full")), "full")
        self.assertEqual(verification_mode(self.project(), "dev", self.selection()), "baseline")
        self.assertEqual(verification_mode(self.project(), "dev", self.selection(), qualification=True), "full")

    @patch.dict(os.environ, {}, clear=True)
    def test_legacy_release_and_stable_remain_full(self):
        self.assertEqual(verification_mode(self.project(), "main", self.selection()), "full")
        self.assertEqual(verification_mode(self.project(None), "dev", self.selection()), "full")
        with self.assertRaises(ValueError):
            verification_mode(self.project(None), "dev", self.selection("baseline"))

    @patch.dict(os.environ, {"GITHUB_BASE_REF": "main"}, clear=True)
    def test_stable_promotion_requires_full_verification(self):
        self.assertEqual(verification_mode(self.project(), "dev", self.selection()), "full")
        with self.assertRaises(ValueError):
            verification_mode(self.project(), "feature/test", self.selection("focused"))
        with self.assertRaises(ValueError):
            verification_mode(self.project(), "feature/test", self.selection("regression"))

    @patch.dict(os.environ, {"GITHUB_EVENT_NAME": "pull_request",
                             "GITHUB_BASE_REF": "main"}, clear=True)
    def test_promotion_ignores_root_work_request(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            (repo / "build.yml").write_text(
                "schema: 1\nbranch: dev\nmodules: []\nmodels: []\ntasks: [test]\n",
                encoding="utf-8")
            selected = _selection(repo, self.project(), "dev", (), ())
            self.assertIsNone(selected.modules)
            self.assertIsNone(selected.models)
            self.assertEqual(selected.tasks, ("test", "build"))
            self.assertEqual(verification_mode(self.project(), "dev", selected), "full")
            stable = _selection(repo, self.project(), "main", (), ())
            self.assertIsNone(stable.models)
            self.assertEqual(stable.tasks, ("test", "build"))

    def test_main_retains_reused_proof_only_after_successful_execution(self):
        from unittest.mock import Mock
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            reused = {"receipt": {}, "stable_source_sha": "target"}
            for failed in (False, True):
                with self.subTest(failed=failed), \
                     patch.dict(os.environ, {"GITHUB_EVENT_NAME": "push"}, clear=True), \
                     patch("cad_model_ci.__main__.Path.cwd", return_value=root), \
                     patch("cad_model_ci.__main__.load_project", return_value=self.project()), \
                     patch("cad_model_ci.__main__.current_branch", return_value="main"), \
                     patch("cad_model_ci.__main__.discover_modules", return_value=()), \
                     patch("cad_model_ci.__main__.discover_models", return_value=()), \
                     patch("cad_model_ci.__main__.reusable_promotion",
                           return_value=(reused, "exact-promotion-receipt")), \
                     patch("cad_model_ci.__main__.write_receipt"), \
                     patch("cad_model_ci.__main__.retain_full_publication"), \
                     patch("cad_model_ci.__main__.retain_full_dev_candidate"), \
                     patch("cad_model_ci.__main__.execute") as execute, \
                     patch("cad_model_ci.__main__.retain_reused_promotion") as retain:
                    order = Mock()
                    order.attach_mock(execute, "execute")
                    order.attach_mock(retain, "retain")
                    if failed:
                        execute.side_effect = RuntimeError("failed build")
                        with self.assertRaisesRegex(RuntimeError, "failed build"):
                            main([])
                        retain.assert_not_called()
                    else:
                        main([])
                        self.assertEqual([call[0] for call in order.mock_calls],
                                         ["execute", "retain"])
                        self.assertEqual(execute.call_args.kwargs["selection"].verification,
                                         "baseline")
                        retain.assert_called_once_with(root, self.project(), reused)

    def test_main_reuse_runs_all_software_tests_without_cad_and_retains_proof_after_success(self):
        from cad_model_ci.items import PythonModule
        from unittest.mock import Mock
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            reused = {"receipt": {}, "stable_source_sha": "target"}
            evidence = {"model_source_sha": "previous", "scope_tree": "tree"}
            modules = (PythonModule("ci", root / "modules/ci"),
                       PythonModule("build", root / "modules/build"))
            models = (ModelConfig("part", root / "models/part", (), (), ()),)
            decision_path = root / "build/stable-publication-verification.json"
            for failed in (False, True):
                with self.subTest(failed=failed), \
                     patch.dict(os.environ, {"GITHUB_EVENT_NAME": "push"}, clear=True), \
                     patch("cad_model_ci.__main__.Path.cwd", return_value=root), \
                     patch("cad_model_ci.__main__.load_project", return_value=self.project()), \
                     patch("cad_model_ci.__main__.current_branch", return_value="main"), \
                     patch("cad_model_ci.__main__.discover_modules", return_value=modules), \
                     patch("cad_model_ci.__main__.discover_models", return_value=models), \
                     patch("cad_model_ci.__main__.reusable_promotion",
                           return_value=(reused, "exact-promotion-receipt")), \
                     patch("cad_model_ci.__main__.reusable_main_output",
                           return_value=(evidence, "complete-unchanged-main-output")) as reuse, \
                     patch("cad_model_ci.__main__.write_receipt"), \
                     patch("cad_model_ci.__main__.retain_full_publication"), \
                     patch("cad_model_ci.__main__.retain_full_dev_candidate"), \
                     patch("cad_model_ci.__main__.execute") as execute, \
                     patch("cad_model_ci.__main__.retain_reused_promotion") as baseline, \
                     patch("cad_model_ci.__main__.retain_reused_main_output") as retain:
                    order = Mock()
                    order.attach_mock(execute, "execute")
                    order.attach_mock(retain, "retain")
                    if failed:
                        execute.side_effect = RuntimeError("failed software test")
                        with self.assertRaisesRegex(RuntimeError, "failed software test"):
                            main([])
                        retain.assert_not_called()
                        self.assertEqual(json.loads(decision_path.read_text())["verification"],
                                         "reuse-pending")
                    else:
                        main([])
                        self.assertEqual([call[0] for call in order.mock_calls],
                                         ["execute", "retain"])
                        retain.assert_called_once_with(root, self.project(), reused, evidence)
                        decision = json.loads(decision_path.read_text())
                        self.assertEqual(decision["verification"], "reused")
                        self.assertEqual(decision["reused_publication"], evidence)
                    reuse.assert_called_once_with(root, self.project(), models, reused)
                    baseline.assert_not_called()
                    self.assertEqual(execute.call_args.kwargs["selection"].tasks, ("test",))
                    self.assertEqual(execute.call_args.kwargs["models"], ())
                    self.assertEqual(execute.call_args.kwargs["modules"], modules)

    def test_known_runtime_change_requires_fresh_full_main_verification(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            reused = {"receipt": {}, "stable_source_sha": "target"}
            models = (ModelConfig("part", root / "models/part", (), (), ()),)
            with patch.dict(os.environ, {"GITHUB_EVENT_NAME": "push"}, clear=True), \
                 patch("cad_model_ci.__main__.Path.cwd", return_value=root), \
                 patch("cad_model_ci.__main__.load_project", return_value=self.project()), \
                 patch("cad_model_ci.__main__.current_branch", return_value="main"), \
                 patch("cad_model_ci.__main__.discover_modules", return_value=()), \
                 patch("cad_model_ci.__main__.discover_models", return_value=models), \
                 patch("cad_model_ci.__main__.reusable_promotion",
                       return_value=(reused, "exact-promotion-receipt")), \
                 patch("cad_model_ci.__main__.reusable_main_output",
                       return_value=(None, "published-main-runtime-changed")), \
                 patch("cad_model_ci.__main__.write_receipt"), \
                 patch("cad_model_ci.__main__.retain_full_publication") as retain_full, \
                 patch("cad_model_ci.__main__.retain_full_dev_candidate"), \
                 patch("cad_model_ci.__main__.execute") as execute, \
                 patch("cad_model_ci.__main__.retain_reused_promotion") as retain:
                main([])
                self.assertEqual(execute.call_args.kwargs["selection"].verification, "full")
                self.assertEqual(execute.call_args.kwargs["selection"].tasks, ("test", "build"))
                self.assertEqual(execute.call_args.kwargs["models"], models)
                retain.assert_not_called()
                retain_full.assert_called_once()
                decision = json.loads((root / "build/stable-publication-verification.json").read_text())
                self.assertEqual(decision["verification"], "full")
                self.assertEqual(decision["reason"], "promotion-runtime-changed")
                self.assertIsNone(decision["reused"])

    def test_explicit_work_branch_selection(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            for mode in ("baseline", "regression", "full", "unknown"):
                (repo / "build.yml").write_text(
                    "schema: 1\nbranch: feature/test\nmodules: []\nmodels: all\ntasks: [build]\n"
                    f"verification: {mode}\n",
                    encoding="utf-8",
                )
                if mode == "unknown":
                    with self.assertRaisesRegex(ValueError, "verification must be"):
                        load_build(repo, "feature/test")
                else:
                    self.assertEqual(load_build(repo, "feature/test").verification, mode)

    @patch("cad_model_ci.history._json")
    def test_qualification_cannot_advance_incremental_build_baseline(self, get):
        common = {"status": "completed", "conclusion": "success", "event": "workflow_dispatch"}
        get.return_value = {"workflow_runs": [
            {**common, "id": 2, "display_title": "Catalog qualification newer", "head_sha": "newer"},
            {**common, "id": 1, "display_title": "CI dev", "head_sha": "published"},
        ]}
        self.assertEqual(last_successful_dev_sha(repository="owner/repo", branch="dev",
                                                 token="token", current_run_id=3,
                                                 target_sha="current"), "published")


class DevelopmentModelScopeTests(unittest.TestCase):
    def setUp(self):
        self.project = ProjectConfig(
            "main", "dev", "build", ForgePin("owner/forge", "pin", "step0100"),
            SolidCraftPin("example/runtime:v1", "0.57.0"), Path("models"), Path("build"))
        self.models = (
            ModelConfig("part", Path("models/part"), (), (), ()),
            ModelConfig("assembly", Path("models/assembly"), (), (), (),
                     dependencies=("part",)),
        )

    def scope(self, mode, branch="feature/test", *, output=None):
        return BuildSelection(branch, (), ("part",), ("build",),
                              output_scope=output, verification=mode)

    @patch.dict(os.environ, {"GITHUB_BASE_REF": "dev"}, clear=True)
    def test_explicit_focused_and_full_development_work_scope_is_exact(self):
        for mode in ("focused", "regression", "full"):
            with self.subTest(mode=mode):
                selection = self.scope(mode)
                self.assertIs(model_selection(self.project, selection.branch,
                                              selection, self.models), selection)

    @patch.dict(os.environ, {"GITHUB_BASE_REF": "dev"}, clear=True)
    def test_baseline_and_preview_keep_downstream_impact(self):
        for selection in (self.scope(None), self.scope("baseline"),
                          self.scope("full", output="test")):
            result = model_selection(self.project, selection.branch, selection, self.models)
            self.assertEqual(result.models, ("part", "assembly"))

    @patch.dict(os.environ, {"GITHUB_BASE_REF": "main"}, clear=True)
    def test_stable_target_keeps_downstream_impact(self):
        selection = self.scope("full")
        self.assertEqual(model_selection(self.project, selection.branch, selection,
                                         self.models).models, ("part", "assembly"))

    @patch.dict(os.environ, {}, clear=True)
    def test_permanent_dev_and_qualification_keep_downstream_impact(self):
        for branch, qualification in (("dev", False), ("feature/test", True)):
            selection = self.scope("full", branch)
            self.assertEqual(model_selection(self.project, branch, selection, self.models,
                                             qualification=qualification).models,
                             ("part", "assembly"))
