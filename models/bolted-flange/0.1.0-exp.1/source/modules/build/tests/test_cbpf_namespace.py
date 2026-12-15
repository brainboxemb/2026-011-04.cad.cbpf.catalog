"""Enforce CBPF model-local paths and reject retired namespace imports."""
import ast
from pathlib import Path
import unittest

import yaml


class CbpfNamespaceTests(unittest.TestCase):
    def setUp(self):
        self.root = Path(__file__).resolve().parents[3] / "models"

    def test_model_sources_do_not_import_retired_forge_namespace(self):
        sources = [path for path in self.root.rglob("*.py")
                   if "cbpf" in path.relative_to(self.root).parts]
        self.assertTrue(sources, "model namespace audit must cover actual sources")
        legacy = []
        for source in sources:
            tree = ast.parse(source.read_text(encoding="utf-8"), filename=str(source))
            for node in ast.walk(tree):
                if isinstance(node, ast.Import):
                    names = [name.name for name in node.names]
                elif isinstance(node, ast.ImportFrom) and node.level == 0:
                    names = [node.module or ""]
                else:
                    continue
                for name in names:
                    parts = name.split(".")
                    if parts[0] == "forge" or (parts[0] == "models" and "forge" in parts):
                        legacy.append((str(source.relative_to(self.root)), node.lineno, name))
        self.assertEqual(legacy, [])

    def test_all_configured_model_sources_are_cbpf(self):
        owners = 0
        for config in sorted(self.root.rglob("ci.yml")):
            data = yaml.safe_load(config.read_text(encoding="utf-8"))
            if data.get("kind") == "group":
                continue
            owners += 1
            sources = [data["source"]] if "source" in data else [
                row["source"] for row in data["variants"]]
            sources += [row["source"] for row in data.get("qualifications", [])]
            for source in sources:
                self.assertEqual(Path(source).parts[0], "cbpf", (config, source))
        self.assertGreater(owners, 0)

    def test_model_directories_and_declared_source_paths(self):
        old_dirs = [str(path.relative_to(self.root)) for path in self.root.rglob("forge")
                    if path.is_dir()]
        self.assertEqual(old_dirs, [])

        def inspect(value, owner):
            if isinstance(value, dict):
                for key, child in value.items():
                    if key == "source" and isinstance(child, str):
                        check(child, owner)
                    elif key == "source_files" and isinstance(child, list):
                        for source in child:
                            check(source, owner)
                    else:
                        inspect(child, owner)
            elif isinstance(value, list):
                for child in value:
                    inspect(child, owner)

        def check(source, owner):
            if not isinstance(source, str) or not source.endswith(".py"):
                return
            self.assertNotIn("forge", Path(source).parts, (owner, source))
            self.assertTrue((owner.parent / source).is_file(), (owner, source))

        for name in ("ci.yml", "model.yml"):
            for config in self.root.rglob(name):
                if "reference" in config.relative_to(self.root).parts:
                    continue
                inspect(yaml.safe_load(config.read_text(encoding="utf-8")), config)
