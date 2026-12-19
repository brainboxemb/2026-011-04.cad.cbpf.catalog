import sys
import tempfile
import types
import unittest
from pathlib import Path
from unittest.mock import Mock, call, patch
import struct

from cad_model_build.snapshot_batch import SnapshotBatch, export_model, reset_document


class SnapshotBatchTests(unittest.TestCase):
    def test_two_roles_open_once_and_close_once(self):
        class Connector:
            def __init__(self, command, workspace, **host_options):
                self._process = None
                self.host_options = host_options

            def open(self):
                self._process = types.SimpleNamespace(pid=id(self))

        class Backend:
            def __init__(self, connector):
                self.connector = connector
                self.trace = ()

        class Forge:
            def set_import_paths(self, paths):
                self.import_paths = paths

            def configure_backend(self, backend):
                self.backend = backend

            def __enter__(self):
                self.backend.connector.open()
                return self

            def __exit__(self, *exc):
                closed.append(self)

        closed = []
        modules = {
            "cbpf.backend.solidcraft": types.SimpleNamespace(
                SolidCraftConnector=Connector, SolidCraftBackend=Backend),
            "cbpf.forge": types.SimpleNamespace(Forge=Forge),
        }
        with patch.dict(sys.modules, modules):
            for paths in (None, (), ("/usr/share/fonts",)):
                with self.subTest(paths=paths):
                    closed.clear()
                    with SnapshotBatch(Path("."), import_paths=("models/**/cbpf",),
                                       allowed_paths=paths) as batch:
                        build = batch.session("build")
                        verify = batch.session("verify")
                        expected = {} if paths is None else {"allowed_paths": paths}
                        for engine, backend in (build, verify):
                            self.assertEqual(engine.import_paths, ("models/**/cbpf",))
                            self.assertEqual(backend.connector.host_options, expected)
                        for _ in range(5):
                            self.assertIs(batch.session("build"), build)
                            self.assertIs(batch.session("verify"), verify)
                        self.assertEqual([x["role"] for x in batch.starts], ["build", "verify"])
                        self.assertNotEqual(batch.starts[0]["pid"], batch.starts[1]["pid"])
                    self.assertEqual(closed, [verify[0], build[0]])

    @patch("cad_model_build.snapshot_batch.query")
    def test_reset_requires_new_empty_document(self, query):
        engine = Mock()
        engine.measure.return_value = ()
        query.side_effect = [
            {"document_id": "old"}, {}, {"document_id": "new"},
            {"parameters": [], "cycles": []},
            {"bodies": [], "params": [], "sketches": [], "selection": [],
             "timeline": [], "active_sketch": None, "path": None},
            {"active": 0, "active_path": [], "pending_moves": [],
             "components": [{"id": 0, "bodies": 0, "features": 0, "sketches": 0,
                             "construction": 0, "occurrences": [], "children": []}]},
        ]
        self.assertEqual(reset_document(engine, Mock()), "new")
        self.assertEqual(query.call_args_list[1].args[1], "file.new")

    @patch("cad_model_build.snapshot_batch.query")
    def test_reset_rejects_reused_identity(self, query):
        query.side_effect = [{"document_id": "same"}, {}, {"document_id": "same"}]
        with self.assertRaisesRegex(RuntimeError, "new document identity"):
            reset_document(Mock(), Mock())

    @patch("cad_model_build.snapshot_batch.query")
    def test_reset_rejects_body_and_parameter_leak(self, query):
        engine = Mock()
        engine.measure.return_value = ("body",)
        query.side_effect = [{"document_id": "a"}, {}, {"document_id": "b"}]
        with self.assertRaisesRegex(RuntimeError, "contains bodies"):
            reset_document(engine, Mock())
        engine.measure.return_value = ()
        query.side_effect = [
            {"document_id": "a"}, {}, {"document_id": "b"},
            {"parameters": ["old"], "cycles": []},
        ]
        with self.assertRaisesRegex(RuntimeError, "contains parameters"):
            reset_document(engine, Mock())

    @patch("cad_model_build.snapshot_batch.query")
    def test_reset_rejects_residual_sketch_or_selection(self, query):
        engine = Mock()
        engine.measure.return_value = ()
        query.side_effect = [
            {"document_id": "a"}, {}, {"document_id": "b"},
            {"parameters": [], "cycles": []},
            {"bodies": [], "params": [], "sketches": ["Sketch1"], "selection": [],
             "timeline": [], "active_sketch": None, "path": None},
        ]
        with self.assertRaisesRegex(RuntimeError, "residual design state"):
            reset_document(engine, Mock())

    @patch("cad_model_build.snapshot_batch.query")
    def test_export_uses_active_native_session_and_quality(self, query):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "model.stl"
            def write(backend, command, params):
                Path(params["path"]).write_bytes(b"native")
            query.side_effect = write
            backend = Mock()
            export_model(backend, target, format="stl", quality="fine")
            query.assert_called_once_with(backend, "file.export", {
                "path": str(target.resolve()), "format": "stl", "quality": "fine"})

    @patch("cad_model_build.snapshot_batch.query")
    def test_export_without_quality_uses_native_default(self, query):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "model.stl"
            backend = Mock()
            query.side_effect = lambda *args: target.write_bytes(b"stl")
            export_model(backend, target, format="stl")
            query.assert_called_once_with(backend, "file.export", {
                "path": str(target.resolve()), "format": "stl"})

    @patch("cad_model_build.snapshot_batch.query")
    def test_export_maps_chord_mm_to_native_chord(self, query):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "model.stl"
            def write(backend, command, params):
                Path(params["path"]).write_bytes(b"native")
            query.side_effect = write
            backend = Mock()
            export_model(backend, target, format="stl", chord_mm=0.04)
            query.assert_called_once_with(backend, "file.export", {
                "path": str(target.resolve()), "format": "stl", "chord": 0.04})
            with self.assertRaisesRegex(RuntimeError, "mutually exclusive"):
                export_model(backend, target, format="stl", quality="fine", chord_mm=0.04)

    @patch("cad_model_build.snapshot_batch.query")
    def test_configuration_capture_restores_and_records_original(self, query):
        batch = SnapshotBatch(Path("."))
        backend = Mock()
        engine = Mock()
        batch._sessions["build"] = (engine, backend)
        table = {"active": "Closed", "matches": True,
                 "rows": [{"name": "Closed"}, {"name": "Open"}]}
        query.side_effect = [table, {"active": "Open", "matches": True, "errors": []},
                             {"active": "Closed", "matches": True, "errors": []}]
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "open.png"
            engine.screenshot.side_effect = lambda path, **kw: path.write_bytes(
                bytes.fromhex("89504e470d0a1a0a") + bytes(8) + struct.pack(">II", 1280, 800))
            self.assertTrue(batch.snapshot(target, None, configuration="Open"))
            self.assertEqual(query.call_args_list, [
                call(backend, "config.table", {}),
                call(backend, "config.activate", {"row": "Open"}),
                call(backend, "config.activate", {"row": "Closed"}),
            ])
            self.assertEqual(batch.native_snapshots[0]["configuration"], "Open")
            self.assertEqual(batch.native_snapshots[0]["original_configuration"], "Closed")
            self.assertTrue(batch.native_snapshots[0]["configuration_restored"])

    @patch("cad_model_build.snapshot_batch.query")
    def test_configuration_capture_restores_on_failure(self, query):
        batch = SnapshotBatch(Path("."))
        backend, engine = Mock(), Mock()
        batch._sessions["build"] = (engine, backend)
        table = {"active": "Closed", "matches": True,
                 "rows": [{"name": "Closed"}, {"name": "Open"}]}
        query.side_effect = [table, {"active": "Open", "matches": True, "errors": []},
                             {"active": "Closed", "matches": True, "errors": []}]
        engine.screenshot.side_effect = RuntimeError("capture failed")
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaisesRegex(RuntimeError, "capture failed"):
                batch.snapshot(Path(tmp) / "open.png", None, configuration="Open")
        self.assertEqual(query.call_args_list[-1], call(backend, "config.activate", {"row": "Closed"}))
        self.assertEqual(batch.native_snapshots, [])

    @patch("cad_model_build.snapshot_batch.query")
    def test_configuration_capture_refuses_invalid_state(self, query):
        batch = SnapshotBatch(Path("."))
        batch._sessions["build"] = (Mock(), Mock())
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "open.png"
            for table in ({"active": "Closed", "matches": False,
                           "rows": [{"name": "Closed"}, {"name": "Open"}]},
                          {"active": "Closed", "matches": True,
                           "rows": [{"name": "Closed"}]}):
                query.return_value = table
                query.reset_mock()
                with self.assertRaisesRegex(RuntimeError, "matching active configuration"):
                    batch.snapshot(path, None, configuration="Open")
                self.assertEqual(query.call_count, 1)
            with self.assertRaisesRegex(RuntimeError, "supported native camera"):
                batch.snapshot(path, {"yaw": 0}, configuration="Open")
            with self.assertRaisesRegex(RuntimeError, "both configuration and exploded"):
                batch.snapshot(path, None, configuration="Open", exploded_view="Review")
            self.assertFalse(path.exists())

    @patch("cad_model_build.snapshot_batch.subprocess.run")
    def test_presentation_invocations_reported_separately(self, run):
        batch = SnapshotBatch(Path("."))
        command = ["solidcraft-cli", "snapshot", "model.sc"]
        batch.run_snapshot_cli(command, check=True)
        run.assert_called_once_with(command, check=True)
        self.assertEqual(batch.snapshot_process_starts[0]["status"], "passed")
        self.assertEqual(batch.starts, [])
