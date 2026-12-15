from pathlib import Path
import json
from unittest.mock import Mock
from types import SimpleNamespace
import tempfile
import unittest

from cad_model_build.drawing_artifacts import export_declared_drawings, attach_drawing_artifacts


class NativeDrawingArtifactTests(unittest.TestCase):
    def test_explicit_native_exports_and_plan_paths(self):
        class Engine:
            def create_drawing(self, model, *, name):
                return name

            def inspect_drawing(self, drawing):
                return {"name": drawing, "sheets": [{"name": "Sheet 1"}]}

            def export(self, drawing, path):
                path.write_bytes(b"%PDF-1.7" if path.suffix == ".pdf" else b"\x89PNG\r\n\x1a\n")

        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp)
            root = output / "models/plate"
            root.mkdir(parents=True)
            model = SimpleNamespace(drawings=[SimpleNamespace(name="Plate", artifact_stem="Plate")])
            export_declared_drawings(Engine(), model, root)
            plan = {"models": [{"commands": "models/plate/solidcraft.json", "drawings": []}]}
            attach_drawing_artifacts(output, plan)
            (row,) = plan["models"][0]["drawings"]
            self.assertEqual(row["path"], "models/plate/drawings/Plate.pdf")
            self.assertEqual(row["preview"], "models/plate/drawings/Plate.png")
            self.assertEqual(row["inspect"], "models/plate/drawings/Plate.json")
            (root / "drawings/Plate.pdf").write_bytes(b"not PDF")
            with self.assertRaises(RuntimeError):
                attach_drawing_artifacts(output, plan)

    def test_invalid_or_duplicate_drawing_names_fail_before_export(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            engine = Mock()
            for stems in (("../escape",), ("Plate", "Plate"), ("",), (".",)):
                model = SimpleNamespace(drawings=[
                    SimpleNamespace(name=stem, artifact_stem=stem) for stem in stems])
                with self.subTest(stems=stems), self.assertRaises(RuntimeError):
                    export_declared_drawings(engine, model, root)
            engine.create_drawing.assert_not_called()
            engine.export.assert_not_called()

    def test_manifest_cannot_escape_model_directory(self):
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp)
            root = output / "models/plate"
            root.mkdir(parents=True)
            (root / "drawing-artifacts.json").write_text(json.dumps([{
                "name": "Bad", "path": "../escape.pdf",
                "preview": "drawings/Bad.png", "inspect": "drawings/Bad.json",
            }]))
            plan = {"models": [{"commands": "models/plate/solidcraft.json", "drawings": []}]}
            with self.assertRaisesRegex(RuntimeError, "Invalid native drawing artifact path"):
                attach_drawing_artifacts(output, plan)
