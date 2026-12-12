from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from cad_model_build.config import read_models
from cad_model_ci.config import ConfigError
from cad_model_ci.project_descriptors import validate_project_descriptors


class ProjectDescriptorTests(unittest.TestCase):
    def test_inventory_and_refusals(self):
        with TemporaryDirectory() as temporary:
            repo = Path(temporary).resolve()
            owner = repo / "models" / "part"
            base = owner / "cbpf"
            base.mkdir(parents=True)
            (owner / "ci.yml").write_text(
                "schema: 1\nid: part\nbuilder: forge\nvariants:\n"
                "  - {id: part, source: cbpf/model.py}\n"
                "  - {id: second, source: cbpf/second.py}\n"
                "qualifications:\n  - {id: internal, source: cbpf/internal.py}\n",
                encoding="utf-8",
            )
            for name in ("model.py", "second.py", "internal.py"):
                (base / name).write_text("pass\n", encoding="utf-8")
            models = read_models(repo, Path("models"))
            descriptor = base / "proj.yml"
            with self.assertRaises(ConfigError):
                validate_project_descriptors(repo, models)
            valid = ("schema: 2\nimport_paths: ['.']\ntargets:\n"
                     "  - {name: First, entry: model.py}\n"
                     "  - {name: Second, entry: second.py}\n")
            descriptor.write_text(valid, encoding="utf-8")
            validate_project_descriptors(repo, models)
            for invalid in (
                valid.replace("second.py", "internal.py"),
                valid.replace("second.py", "../second.py"),
                valid.replace("Second", "first"),
                valid.replace("second.py", "model.py"),
                valid.replace("['.']", "['../..']"),
                valid + "schema: 2\n",
                "schema: 1\nentry: model.py\nimport_paths: []\n",
            ):
                descriptor.write_text(invalid, encoding="utf-8")
                with self.subTest(invalid=invalid), self.assertRaises(ConfigError):
                    validate_project_descriptors(repo, models)

    def test_checked_in_catalog(self):
        repo = Path(__file__).resolve().parents[3]
        models = read_models(repo, Path("models"))
        validate_project_descriptors(repo, models)
