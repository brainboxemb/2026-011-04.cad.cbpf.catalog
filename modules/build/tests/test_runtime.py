from pathlib import Path
import tempfile
import unittest
from unittest.mock import Mock, call, patch

from cad_model_build.runtime import (
    _build_snapshot_one, _native_host_paths, _snapshot, _stl_options, run_snapshot_batch,
)


class NativeHostPolicyTests(unittest.TestCase):
    def test_explicit_and_legacy_connector_contracts(self):
        for snapshot in ("step0115", "step0116", "step0117", "step0118"):
            for paths in ([], ["/usr/share/fonts"]):
                with self.subTest(snapshot=snapshot, paths=paths):
                    plan = {"forge": {"snapshot": snapshot},
                            "solidcraft": {"allowed_paths": paths}}
                    expected = None if snapshot in ("step0115", "step0116") else tuple(paths)
                    self.assertEqual(_native_host_paths(plan), expected)

    def test_unapproved_grants_fail_for_every_connector(self):
        for snapshot in ("step0116", "step0117"):
            for paths in (["/"], ["/usr/share/fonts", "/tmp"], None):
                with self.subTest(snapshot=snapshot, paths=paths):
                    plan = {"forge": {"snapshot": snapshot},
                            "solidcraft": {"allowed_paths": paths}}
                    with self.assertRaisesRegex(RuntimeError, "unapproved"):
                        _native_host_paths(plan)


class SnapshotRuntimeTests(unittest.TestCase):
    @patch("cad_model_build.runtime._snapshot")
    @patch("cad_model_build.snapshot_batch.export_model")
    @patch("cad_model_build.snapshot.execute_model")
    def test_independent_qualification_keeps_native_exports_and_explicit_explosion(
            self, execute, export, snapshot):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            batch = Mock()
            backend = Mock()
            backend.trace = []
            batch.session.return_value = (None, backend)
            batch.models = [{}]
            batch.native_snapshots = []
            execute.side_effect = lambda **kwargs: kwargs["saved"].write_bytes(b"sc")
            export.side_effect = lambda backend, target, **kwargs: target.write_bytes(b"data")

            def capture(target, camera, **kwargs):
                target.write_bytes(b"png")
                return True
            batch.snapshot.side_effect = capture
            camera = {"target": [0, 0, 0], "yaw": 0, "pitch": 0, "distance": 90}
            row = {"id": "box", "source": "models/box/cbpf/model.py",
                   "commands": "models/box/solidcraft.json", "verification": "full",
                   "native": {"sc": "models/box/model.sc", "step": "models/box/model.step",
                              "stl": "models/box/model.stl", "png": None},
                   "snapshots": [{"path": "models/box/exploded.png",
                                  "exploded_view": "Review", "camera": camera},
                                 {"path": "models/box/open.png", "configuration": "Open", "camera": camera}]}
            _build_snapshot_one(root, row, batch)
            self.assertEqual(execute.call_args.kwargs["verification"], "full")
            self.assertEqual([call.kwargs["format"] for call in export.call_args_list],
                             ["step", "stl"])
            self.assertEqual(batch.snapshot.call_args_list, [
                call(root / "models/box/exploded.png", camera, exploded_view="Review"),
                call(root / "models/box/open.png", camera, exploded_view=None, configuration="Open"),
            ])
            snapshot.assert_not_called()
            self.assertFalse((root / "models/box/model.png").exists())
            self.assertTrue((root / "models/box/exploded.png").exists())

    @patch("cad_model_build.runtime._export_snapshot")
    @patch("cad_model_build.snapshot.execute_model")
    def test_test_preview_survives_failed_verification(self, execute, export):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            row = {"id": "box", "source": "models/box/cbpf/model.py",
                   "commands": "models/box/solidcraft.json",
                   "native": {"sc": "models/box/model.sc"}}
            batch = Mock(models=[{}])

            def fail_after_preview(**kwargs):
                kwargs["preview"]()
                raise RuntimeError("volume mismatch")

            execute.side_effect = fail_after_preview
            with self.assertRaisesRegex(RuntimeError, "volume mismatch"):
                _build_snapshot_one(root, row, batch, review=True)
            export.assert_called_once_with(root, row, batch)
            self.assertTrue((root / "models/box/preview-ready.json").is_file())

    @patch("cad_model_build.runtime._export_snapshot")
    @patch("cad_model_build.snapshot.execute_model")
    def test_permanent_failure_does_not_export(self, execute, export):
        with tempfile.TemporaryDirectory() as tmp:
            row = {"id": "box", "source": "models/box/cbpf/model.py",
                   "commands": "models/box/solidcraft.json",
                   "native": {"sc": "models/box/model.sc"}}
            execute.side_effect = RuntimeError("volume mismatch")
            with self.assertRaisesRegex(RuntimeError, "volume mismatch"):
                _build_snapshot_one(Path(tmp), row, Mock())
            export.assert_not_called()
            self.assertNotIn("preview", execute.call_args.kwargs)

    @patch("cad_model_build.runtime.write_reports")
    @patch("cad_model_build.runtime._build_snapshot_one")
    @patch("cad_model_build.snapshot_batch.SnapshotBatch")
    def test_test_failure_does_not_skip_independent_sibling(self, batch_type, build, reports):
        with tempfile.TemporaryDirectory() as tmp:
            batch = Mock(models=[], starts=[], native_snapshots=[], snapshot_process_starts=[])
            batch.__enter__ = Mock(return_value=batch)
            batch.__exit__ = Mock(return_value=False)
            batch_type.return_value = batch
            root = Path(tmp)
            rows = [{"id": name, "owner": name, "source": name + ".py",
                     "commands": "models/" + name + "/solidcraft.json"}
                    for name in ("failed", "built")]
            def execute(root, row, batch, **kwargs):
                batch.models.append({"source": row["source"]})
                if row["id"] == "failed":
                    raise RuntimeError("model failed")
            build.side_effect = execute
            plan = {"namespace": "test", "models": rows,
                    "forge": {"snapshot": "step0146"}, "solidcraft": {}}
            with self.assertRaisesRegex(RuntimeError, "TEST variants failed: failed"):
                run_snapshot_batch(root, plan, root, version_probes=1)
            self.assertEqual([c.args[1]["id"] for c in build.call_args_list],
                             ["failed", "built"])
            self.assertEqual(reports.call_args.args[2]["status"], "failed")
            self.assertEqual([m["status"] for m in reports.call_args.args[2]["models"]],
                             ["failed", "passed"])

    @patch("cad_model_build.runtime.subprocess.run")
    def test_primary_snapshot_uses_solidcraft_default_camera(self, run):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            saved = root / "model.sc"
            saved.write_text("model", encoding="utf-8")
            target = root / "model.png"

            def fake_run(command, **kwargs):
                Path(command[command.index("--out") + 1]).write_bytes(b"png")

            run.side_effect = fake_run
            _snapshot(saved, target, None)

            command = run.call_args.args[0]
            self.assertNotIn("--camera", command)

    @patch("cad_model_build.runtime.subprocess.run")
    def test_primary_snapshot_can_define_camera(self, run):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            saved = root / "model.sc"
            saved.write_text("model", encoding="utf-8")
            target = root / "model.png"

            def fake_run(command, **kwargs):
                Path(command[command.index("--out") + 1]).write_bytes(b"png")

            run.side_effect = fake_run
            _snapshot(saved, target, {"yaw": -0.4})

            command = run.call_args.args[0]
            self.assertIn("--camera", command)

    @patch("cad_model_build.runtime.subprocess.run")
    def test_additional_snapshot_can_define_camera(self, run):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            saved = root / "model.sc"
            saved.write_text("model", encoding="utf-8")
            target = root / "top.png"

            def fake_run(command, **kwargs):
                Path(command[command.index("--out") + 1]).write_bytes(b"png")

            run.side_effect = fake_run
            _snapshot(saved, target, {"pitch": -1.55})

            command = run.call_args.args[0]
            self.assertIn("--camera", command)

    def test_stl_options_reject_conflicts_and_invalid_native_range(self):
        self.assertEqual(_stl_options({}), (None, None))
        for value in (True, "0.04", float("nan"), 0.0001, 1001):
            with self.subTest(value=value), self.assertRaisesRegex(RuntimeError, "chord_mm"):
                _stl_options({"stl": {"chord_mm": value}})
        with self.assertRaisesRegex(RuntimeError, "mutually exclusive"):
            _stl_options({"stl": {"quality": "fine", "chord_mm": 0.04}})

if __name__ == "__main__":
    unittest.main()
