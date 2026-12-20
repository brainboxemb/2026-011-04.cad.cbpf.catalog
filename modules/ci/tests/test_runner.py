from pathlib import Path
import os
import unittest
from unittest.mock import patch

from cad_model_build.config import ForgePin, ModelConfig, ProjectConfig, SolidCraftPin
from cad_model_ci.config import BuildSelection
from cad_model_ci.items import PythonModule
from cad_model_ci.runner import execute, test_module


class RunnerTests(unittest.TestCase):
    def setUp(self):
        self.project = ProjectConfig(
            stable_branch="main", development_branch="dev", build_branch="build",
            forge=ForgePin("brainboxemb/lib.py.solidcraft.forge", "v0.14.0"),
            solidcraft=SolidCraftPin("example/runtime:v1", "0.57.0"),
            models_root=Path("models"), output_root=Path("build"),
        )
        self.box = ModelConfig("box", Path("models/box"), (), (), ())
        self.assembly = ModelConfig("assembly", Path("models/assembly"), (), (), ())

    @patch("cad_model_ci.runner._run")
    def test_module_runs_from_source_without_installing_package(self, run):
        module = PythonModule("build", Path("modules/build"))
        test_module(module)
        command = run.call_args.args[0]
        env = run.call_args.kwargs["env"]
        self.assertEqual(command[:3], [os.sys.executable, "-m", "unittest"])
        self.assertIn(str(Path("modules/build/src").resolve()), env["PYTHONPATH"])

    @patch.dict(os.environ, {}, clear=True)
    @patch("cad_model_ci.runner._run")
    @patch("cad_model_ci.runner.execute_build")
    def test_build_uses_selected_inventory_without_another_process(self, build, run):
        models = (self.box,)
        execute(repo=Path("."), project=self.project,
                selection=BuildSelection("dev", (), ("box",), ("build",)),
                namespace="dev", modules=(), models=models)
        run.assert_not_called()
        build.assert_called_once_with(
            repo=Path("."), project=self.project, models=models, selected_ids=("box",),
            namespace="dev", source_ref="dev", source_base_ref=None, verification="full",
            qualification=False, full_models=(), selected_targets=None)

    @patch.dict(os.environ, {"GITHUB_EVENT_NAME": "pull_request", "GITHUB_BASE_REF": "exp"}, clear=True)
    @patch("cad_model_ci.runner.execute_build")
    def test_experiment_pr_passes_real_source_and_base(self, build):
        execute(repo=Path("."), project=self.project,
                selection=BuildSelection("issue/383-experiment", (), ("box",),
                                         ("build",), verification="full"),
                namespace="exp", modules=(), models=(self.box,))
        self.assertEqual(build.call_args.kwargs["namespace"], "exp")
        self.assertEqual(build.call_args.kwargs["source_ref"], "issue/383-experiment")
        self.assertEqual(build.call_args.kwargs["source_base_ref"], "exp")

    @patch("cad_model_ci.runner.execute_build")
    def test_independent_qualification_uses_existing_runner_without_publication_previews(self, build):
        execute(repo=Path("."), project=self.project,
                selection=BuildSelection("dev", (), ("box",), ("build",), verification="full"),
                namespace="dev", modules=(), models=(self.box,), qualification=True)
        self.assertTrue(build.call_args.kwargs["qualification"])
        self.assertEqual(build.call_args.kwargs["verification"], "full")

    @patch("cad_model_ci.runner.execute_build")
    def test_impacted_regression_passes_full_owner_override(self, build):
        execute(repo=Path("."), project=self.project,
                selection=BuildSelection("dev", (), ("box", "assembly"), ("build",),
                                         verification="regression", full_models=("box",)),
                namespace="dev", modules=(), models=(self.box, self.assembly), qualification=True)
        self.assertTrue(build.call_args.kwargs["qualification"])
        self.assertEqual(build.call_args.kwargs["verification"], "regression")
        self.assertEqual(build.call_args.kwargs["full_models"], ("box",))
        self.assertEqual(build.call_args.kwargs["selected_ids"], ("box", "assembly"))

    @patch("cad_model_ci.runner.execute_build")
    @patch("cad_model_ci.runner.test_module")
    def test_execute_tests_modules_and_builds_models_only(self, test, build):
        module = PythonModule("ci", Path("modules/ci"))
        execute(repo=Path("."), project=self.project,
                selection=BuildSelection("issue/36", ("ci",), ("box",), ("test", "build")),
                namespace="dev", modules=(module,), models=(self.box,))
        test.assert_called_once_with(module)
        build.assert_called_once()
        self.assertEqual(build.call_args.kwargs["namespace"], "dev")
        self.assertEqual(build.call_args.kwargs["models"], (self.box,))
        self.assertEqual(build.call_args.kwargs["source_ref"], "issue/36")

    @patch("cad_model_ci.runner.execute_build")
    @patch("cad_model_ci.runner._run")
    def test_report_only_runs_existing_documentation_file(self, run, build):
        module = PythonModule("ci", Path("modules/ci"))
        execute(repo=Path("."), project=self.project,
                selection=BuildSelection("docs/review", ("ci",), (), ("test",),
                                         reason="report-only"),
                namespace="dev", modules=(module,), models=())
        run.assert_called_once()
        self.assertEqual(run.call_args.args[0][-2:],
                         ["-p", "test_documentation_layout.py"])
        build.assert_not_called()

    @patch("cad_model_ci.runner.execute_build")
    def test_no_model_selection_does_not_start_a_native_build(self, build):
        execute(repo=Path("."), project=self.project,
                selection=BuildSelection("dev", (), (), ("build",)),
                namespace="dev", modules=(), models=())
        build.assert_not_called()


if __name__ == "__main__":
    unittest.main()
