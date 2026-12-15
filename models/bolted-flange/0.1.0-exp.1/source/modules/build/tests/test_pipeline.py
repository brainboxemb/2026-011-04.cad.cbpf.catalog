import json
from pathlib import Path
import tempfile
from threading import Event
import unittest
from unittest.mock import patch

from cad_model_build.config import BuildConfigError, ForgePin, ProjectConfig, SolidCraftPin
from cad_model_build.pipeline import _prepare_output, execute
from cad_model_build.plan import plan_digest


class PipelineTests(unittest.TestCase):
    def project(self):
        return ProjectConfig(
            stable_branch="main",
            development_branch="dev",
            build_branch="build",
            forge=ForgePin("brainboxemb/lib.py.cad.cbpf", "a" * 40, "step0121"),
            solidcraft=SolidCraftPin(
                "ghcr.io/brainboxemb/cad-solidcraft:v0.3.5",
                "0.48.1",
            ),
            models_root=Path("models"),
            output_root=Path("build"),
        )

    def test_unpinned_project_is_rejected_before_execution(self):
        from dataclasses import replace
        with tempfile.TemporaryDirectory() as tmp:
            project = replace(self.project(), forge=ForgePin("brainboxemb/lib.py.solidcraft.forge", "v0.14.0"))
            with self.assertRaisesRegex(BuildConfigError, "exact snapshot and commit SHA"):
                execute(repo=Path(tmp), namespace="dev", selected_ids=(),
                        project=project, models=())

    @patch("cad_model_build.pipeline.discover_models")
    @patch("cad_model_build.pipeline.load_project")
    @patch("cad_model_build.plan.source_sha", return_value="b" * 40)
    def test_supplied_inventory_does_not_read_configuration_again(self, _sha, load, discover):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            path = execute(repo=repo, namespace="dev", selected_ids=(),
                           project=self.project(), models=())
            self.assertEqual(json.loads(path.read_text())["models"], [])
            load.assert_not_called()
            discover.assert_not_called()

    @patch("cad_model_build.pipeline.run_native_batch")
    @patch("cad_model_build.pipeline.build_wheel")
    @patch("cad_model_build.pipeline.write_plan")
    @patch("cad_model_build.pipeline.resolve_plan")
    @patch("cad_model_build.pipeline.discover_models", return_value=())
    @patch("cad_model_build.pipeline.load_project")
    def test_empty_selection_writes_plan_without_forge_or_docker(
        self,
        load_project,
        _discover,
        resolve_plan,
        write_plan,
        build_wheel,
        run_native,
    ):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            load_project.return_value = self.project()
            resolve_plan.return_value = {"models": []}
            expected = repo / "build/dev/build-plan.json"
            write_plan.return_value = expected

            actual = execute(repo=repo, namespace="dev", selected_ids=())

            self.assertEqual(actual, expected)
            build_wheel.assert_not_called()
            run_native.assert_not_called()

    @patch("cad_model_build.pipeline.pull_runtime")
    @patch("cad_model_build.pipeline.attach_drawing_artifacts")
    @patch("cad_model_build.pipeline.run_native_batch")
    @patch("cad_model_build.pipeline.build_wheel")
    @patch("cad_model_build.pipeline.write_plan")
    @patch("cad_model_build.pipeline.resolve_plan")
    @patch("cad_model_build.pipeline.discover_models", return_value=())
    @patch("cad_model_build.pipeline.load_project")
    def test_non_empty_selection_runs_one_native_batch_and_attaches_drawings(
        self,
        load_project,
        _discover,
        resolve_plan,
        write_plan,
        build_wheel,
        run_native,
        attach,
        pull,
    ):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            project = self.project()
            load_project.return_value = project
            resolve_plan.return_value = {"models": [{"id": "box"}]}
            expected = repo / "build/dev/build-plan.json"
            write_plan.return_value = expected
            wheel = repo / "cbpf.whl"
            wheel_started = Event()
            image_started = Event()

            def make_wheel(*args):
                wheel_started.set()
                if not image_started.wait(5):
                    raise AssertionError("image preparation did not overlap wheel creation")
                return wheel

            identity = {"id": "sha256:" + "a" * 64, "repo_digests": []}

            def make_image(*args):
                from cad_model_build.performance import phase
                with phase("docker_pull"):
                    image_started.set()
                    if not wheel_started.wait(5):
                        raise AssertionError("wheel creation did not overlap image preparation")
                return identity

            build_wheel.side_effect = make_wheel
            pull.side_effect = make_image
            actual = execute(
                repo=repo,
                namespace="dev",
                source_ref="issue/review",
                selected_ids=("box",),
            )

            self.assertEqual(actual, expected)
            self.assertEqual(
                resolve_plan.call_args.kwargs["source_ref"],
                "issue/review",
            )
            self.assertEqual(build_wheel.call_args.args[0], project.forge)
            pull.assert_called_once_with(repo, project.solidcraft.image)
            run_native.assert_called_once()
            self.assertEqual(run_native.call_args.kwargs["image_id"], identity["id"])
            attach.assert_called_once_with(repo / "build/dev", resolve_plan.return_value)
            profile = json.loads((repo / "build/dev/host-performance.json").read_text())
            self.assertEqual(profile["status"], "passed")
            self.assertEqual(profile["variant_count"], 1)
            self.assertEqual(profile["runtime_image"], identity)
            self.assertEqual(profile["plan_sha256"], plan_digest(resolve_plan.return_value))
            self.assertIn("forge_wheel", profile["phases"])
            self.assertIn("docker_pull", profile["phases"])
            self.assertIn("prepare_runtime", profile["phases"])
            self.assertIn("finalize_plan", profile["phases"])
            self.assertNotIn("failure", profile)
            self.assertNotIn("forge_compile", profile["phases"])


    def test_repeated_build_replaces_only_its_local_scope(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp).resolve()
            scope = repo / "build/exp"
            old = scope / "models/old"
            old.mkdir(parents=True)
            (old / "model.sc").write_text("stale")
            (scope / "host-performance.json").write_text('{"status": "passed"}')
            for sibling in ("main", "dev", "test", "pages", "pages-input"):
                path = repo / "build" / sibling
                path.mkdir()
                (path / "keep").touch()
            _prepare_output(repo, scope)
            self.assertFalse(scope.exists())
            for sibling in ("main", "dev", "test", "pages", "pages-input"):
                self.assertTrue((repo / "build" / sibling / "keep").exists())

    def test_replacement_refuses_source_and_generated_checkouts(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp).resolve()
            source = repo / "models/exp"
            source.mkdir(parents=True)
            (source / "keep").touch()
            build = repo / "build"
            build.mkdir()
            (build / "exp").symlink_to(source, target_is_directory=True)
            for path in (source, build, build / "exp"):
                with self.subTest(path=path), self.assertRaises(BuildConfigError):
                    _prepare_output(repo, path)
                self.assertTrue((source / "keep").exists())
            generated = build / "generated"
            (generated / ".git").mkdir(parents=True)
            (generated / "dev").mkdir()
            (generated / "dev/keep").touch()
            with self.assertRaisesRegex(BuildConfigError, "separate Git checkout"):
                _prepare_output(repo, generated / "dev")
            self.assertTrue((generated / "dev/keep").exists())

    @patch("cad_model_build.pipeline.run_native_batch")
    @patch("cad_model_build.pipeline.pull_runtime")
    @patch("cad_model_build.pipeline.build_wheel", side_effect=RuntimeError("wheel failed"))
    @patch("cad_model_build.pipeline.resolve_plan", return_value={"models": [{"id": "box"}]})
    def test_failed_retry_replaces_previous_completion_report(
            self, resolve_plan, build_wheel, pull, run_native):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            report = repo / "build/dev/host-performance.json"
            report.parent.mkdir(parents=True)
            report.write_text(json.dumps({"status": "passed"}))
            old = repo / "build/dev/models/old"
            old.mkdir(parents=True)
            (old / "model.sc").write_text("old geometry")

            def fail_after_invalidation(*args):
                self.assertFalse(report.exists())
                self.assertFalse(old.exists())
                raise RuntimeError("wheel failed")

            build_wheel.side_effect = fail_after_invalidation
            with self.assertRaisesRegex(RuntimeError, "wheel failed"):
                execute(repo=repo, namespace="dev", selected_ids=("box",),
                        project=self.project(), models=())
            self.assertEqual(json.loads(report.read_text())["status"], "failed")
            run_native.assert_not_called()

    @patch("cad_model_build.pipeline.run_native_batch")
    @patch("cad_model_build.pipeline.pull_runtime", side_effect=RuntimeError("pull failed"))
    @patch("cad_model_build.pipeline.build_wheel")
    @patch("cad_model_build.pipeline.resolve_plan", return_value={"models": [{"id": "box"}]})
    def test_failed_image_preparation_does_not_run_native(
            self, resolve_plan, build_wheel, pull, run_native):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            with self.assertRaisesRegex(RuntimeError, "pull failed"):
                execute(repo=repo, namespace="dev", selected_ids=("box",),
                        project=self.project(), models=())
            report = json.loads((repo / "build/dev/host-performance.json").read_text())
            self.assertEqual(report["status"], "failed")
            self.assertEqual(report["phases"]["prepare_runtime"]["failures"], 1)
            self.assertEqual(report["failure"], {"stage": "prepare_runtime", "type": "RuntimeError"})
            build_wheel.assert_called_once()
            run_native.assert_not_called()

    @patch("cad_model_build.pipeline.attach_drawing_artifacts")
    @patch("cad_model_build.pipeline.run_native_batch")
    @patch("cad_model_build.pipeline.pull_runtime",
           return_value={"id": "sha256:" + "a" * 64, "repo_digests": []})
    @patch("cad_model_build.pipeline.build_wheel")
    @patch("cad_model_build.pipeline.resolve_plan", return_value={"models": [{"id": "box"}]})
    def test_native_or_finalization_failure_never_qualifies(
            self, resolve_plan, build_wheel, pull, run_native, attach):
        for stage, failing in (("docker_run", run_native), ("finalize_plan", attach)):
            with self.subTest(stage=stage), tempfile.TemporaryDirectory() as tmp:
                run_native.reset_mock()
                attach.reset_mock()
                failing.side_effect = RuntimeError("stage failed")
                try:
                    with self.assertRaisesRegex(RuntimeError, "stage failed"):
                        execute(repo=Path(tmp), namespace="dev", selected_ids=("box",),
                                project=self.project(), models=())
                    report = json.loads((Path(tmp) / "build/dev/host-performance.json").read_text())
                    self.assertEqual(report["status"], "failed")
                    self.assertEqual(report["failure"], {"stage": stage, "type": "RuntimeError"})
                    self.assertIsNotNone(report["runtime_image"])
                    if stage == "docker_run":
                        attach.assert_not_called()
                    else:
                        self.assertEqual(report["phases"]["finalize_plan"]["failures"], 1)
                finally:
                    failing.side_effect = None


if __name__ == "__main__":
    unittest.main()
