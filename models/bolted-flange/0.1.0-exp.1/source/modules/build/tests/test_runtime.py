from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import Mock, patch

from cad_model_build.runtime import (
    _build_snapshot_one, _native_host_paths, _snapshot, _stl_options,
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
            snapshot.side_effect = lambda saved, target, *args, **kwargs: target.write_bytes(b"png")
            row = {"id": "box", "source": "models/box/cbpf/model.py",
                   "commands": "models/box/solidcraft.json", "verification": "full",
                   "native": {"sc": "models/box/model.sc", "step": "models/box/model.step",
                              "stl": "models/box/model.stl", "png": None},
                   "snapshots": [{"path": "models/box/exploded.png",
                                  "exploded_view": "Review", "camera": {}}]}
            _build_snapshot_one(root, row, batch)
            self.assertEqual(execute.call_args.kwargs["verification"], "full")
            self.assertEqual([call.kwargs["format"] for call in export.call_args_list],
                             ["step", "stl"])
            batch.snapshot.assert_not_called()
            self.assertEqual(snapshot.call_args.args[2], {})
            self.assertEqual(snapshot.call_args.args[3], "Review")
            self.assertFalse((root / "models/box/model.png").exists())
            self.assertTrue((root / "models/box/exploded.png").exists())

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


    @patch("cad_model_build.runtime.subprocess.run")
    def test_exploded_snapshot_uses_isolated_saved_design_checkpoint(self, run):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            saved = root / "model.sc"
            saved.write_bytes(b"assembled")
            target = root / "exploded.png"

            def fake_run(command, **kwargs):
                if command[1] == "run":
                    script = Path(command[2])
                    payload = __import__("json").loads(script.read_text())
                    self.assertEqual(
                        payload,
                        {
                            "commands": [{
                                "command": "explode.show",
                                "params": {"view": "Assembly review"},
                            }]
                        },
                    )
                    checkpoint = Path(command[command.index("--save") + 1])
                    checkpoint.write_bytes(b"exploded")
                elif command[1] == "snapshot":
                    source = Path(command[2])
                    self.assertNotEqual(source, saved)
                    self.assertEqual(source.read_bytes(), b"exploded")
                    Path(command[command.index("--out") + 1]).write_bytes(b"png")
                else:
                    self.fail(f"unexpected SolidCraft command: {command}")

            run.side_effect = fake_run
            _snapshot(
                saved,
                target,
                {"yaw": -0.4},
                exploded_view="Assembly review",
            )

            self.assertEqual(run.call_count, 2)
            self.assertEqual(saved.read_bytes(), b"assembled")
            self.assertEqual(target.read_bytes(), b"png")

    @patch("cad_model_build.runtime.subprocess.run")
    def test_missing_exploded_view_fails_clearly(self, run):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            saved = root / "model.sc"
            saved.write_bytes(b"assembled")
            target = root / "exploded.png"
            run.side_effect = subprocess.CalledProcessError(
                1,
                ["solidcraft-cli", "run"],
            )

            with self.assertRaisesRegex(
                RuntimeError,
                "could not select exploded view 'Missing'",
            ):
                _snapshot(
                    saved,
                    target,
                    None,
                    exploded_view="Missing",
                )

    def test_stl_options_reject_conflicts_and_invalid_native_range(self):
        self.assertEqual(_stl_options({}), (None, None))
        for value in (True, "0.04", float("nan"), 0.0001, 1001):
            with self.subTest(value=value), self.assertRaisesRegex(RuntimeError, "chord_mm"):
                _stl_options({"stl": {"chord_mm": value}})
        with self.assertRaisesRegex(RuntimeError, "mutually exclusive"):
            _stl_options({"stl": {"quality": "fine", "chord_mm": 0.04}})

if __name__ == "__main__":
    unittest.main()
