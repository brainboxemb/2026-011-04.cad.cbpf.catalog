"""Verify the owner-local layout, including nested variants and real inventory."""
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

import yaml

from cad_model_build.measurements import verify_measurements
from cad_model_build.parameter_verification import expand_placement_edit
from cad_model_build.verification_paths import load_expectations, verification_path


class VerificationPathTests(unittest.TestCase):
    def test_variant_and_root_paths_are_distinct(self):
        with TemporaryDirectory() as temp:
            owner = Path(temp).resolve()
            (owner / "ci.yml").touch()
            for relative in ("model.py", "center/model.py", "center/variants/plain.py"):
                source = owner / "cbpf" / relative
                for suffix in (".expected.yml", ".verify.py"):
                    self.assertEqual(
                        verification_path(source, suffix),
                        (owner / "verify" / relative).with_suffix(suffix),
                    )

    def test_legacy_sidecar_is_rejected_even_when_new_file_exists(self):
        with TemporaryDirectory() as temp:
            owner = Path(temp)
            (owner / "ci.yml").touch()
            for name in ("cbpf", "verify"):
                (owner / name).mkdir()
                (owner / name / "model.expected.json").touch()
            with self.assertRaisesRegex(RuntimeError, "Obsolete verification file"):
                verification_path(owner / "cbpf/model.py", ".expected.yml")

    def test_real_catalog_verification_sidecars_resolve_to_existing_sources(self):
        models = Path(__file__).resolve().parents[3] / "models"
        count = 0
        for suffix in (".expected.yml", ".verify.py"):
            for path in models.rglob("*" + suffix):
                self.assertIn("verify", path.parts, path)
                owner = next(parent for parent in path.parents
                             if parent.name == "verify" and (parent.parent / "ci.yml").is_file())
                relative = path.relative_to(owner).as_posix()
                source = owner.parent / "cbpf" / (relative.removesuffix(suffix) + ".py")
                self.assertTrue(source.is_file(), source)
                self.assertEqual(verification_path(source, suffix), path)
                count += 1
        self.assertGreater(count, 0)

    def test_real_contracts_are_readable_and_active_entries_have_expectations(self):
        models = Path(__file__).resolve().parents[3] / "models"
        self.assertEqual(list(models.rglob("*.expected.json")), [])
        for path in models.rglob("*.expected.yml"):
            with self.subTest(path=path):
                load_expectations(path)
        for config in models.rglob("ci.yml"):
            data = yaml.safe_load(config.read_text(encoding="utf-8"))
            if data.get("kind") == "group" or not data.get("process", True):
                continue
            entries = ([{"source": data["source"]}] if "source" in data
                       else data["variants"]) + data.get("qualifications", [])
            for entry in entries:
                with self.subTest(source=entry["source"], owner=config.parent):
                    path = verification_path(config.parent / entry["source"], ".expected.yml")
                    self.assertTrue(path.is_file(), path)

    def test_bad_expectations_fail_with_filename(self):
        good = "tolerance_mm: 0.001\ntolerance_mm3: 0.01\nbodies: [{closed: true}]\n"
        with TemporaryDirectory() as temp:
            path = Path(temp) / "model.expected.yml"
            path.write_text(good)
            self.assertEqual(load_expectations(path)["tolerance_mm"], 0.001)
            for bad in (good + "bodies: []\n",
                        good.replace("closed: true", "closed: true, closed: false"),
                        good + "unknown_assertion: true\n",
                        good.replace("0.001", ".nan"),
                        good.replace("0.001", "true"),
                        good.replace("[{closed: true}]", "[]"),
                        good + "model_checks: 'yes'\n",
                        "!!python/object:example {}"):
                with self.subTest(bad=bad):
                    path.write_text(bad)
                    with self.assertRaisesRegex(RuntimeError, "model.expected.yml"):
                        load_expectations(path)


    def test_single_body_assembly_projection_preserves_nominal_and_edited_contract(self):
        board = {"closed": True, "minimum": [0, 0, 0],
                 "maximum": [2, 3, 4], "volume_mm3": 24}
        placement = {**board, "label": "Board", "definition": "Board",
                     "frame": {"origin": [0, 0, 0], "x": [1, 0, 0],
                               "y": [0, 1, 0], "z": [0, 0, 1]}}
        compact = {"tolerance_mm": 0.0001, "tolerance_mm3": 0.01,
                   "unordered_bodies": True,
                   "assembly": {"placements": [placement], "contacts": []}}
        with TemporaryDirectory() as temp:
            path = Path(temp) / "model.expected.yml"
            path.write_text(yaml.safe_dump(compact))
            derived = load_expectations(path)
            path.write_text(yaml.safe_dump({**compact, "bodies": [board]}))
            explicit = load_expectations(path)
        self.assertEqual(derived, explicit)
        verify_measurements([board], derived)
        for actual in ({**board, "closed": False},
                       {**board, "minimum": [1, 0, 0]},
                       {**board, "volume_mm3": 23}):
            with self.subTest(actual=actual), self.assertRaises(RuntimeError):
                verify_measurements([actual], derived)
        for edit in (
            {"placement_changes": {"Board": {"maximum": [4, 3, 4],
                                              "volume_mm3": 48}}},
            {"placement_changes": {}},
        ):
            self.assertEqual(expand_placement_edit(derived, edit),
                             expand_placement_edit(explicit, edit))

    def test_incomplete_implicit_body_contract_fails_closed(self):
        body = {"label": "Board", "closed": True,
                "minimum": [0, 0, 0], "maximum": [2, 3, 4], "volume_mm3": 24}
        base = {"tolerance_mm": 0.0001, "tolerance_mm3": 0.01,
                "unordered_bodies": True}
        invalid_placements = (
            None, [], ["Board"], [body, body],
            [{k: v for k, v in body.items() if k != "minimum"}],
            [{**body, "bodies": [body]}], [{**body, "closed": "yes"}],
            [{"bodies": []}], [{"bodies": ["bad"]}],
            [{"bodies": [{k: v for k, v in body.items() if k != "maximum"}]}],
            [{"bodies": [{**body, "bodies": [body]}]}],
            [{**body, "minimum": [0, 0]}],
            [{**body, "minimum": [3, 0, 0]}],
            [{**body, "maximum": [2, True, 4]}],
            [{**body, "volume_mm3": float("nan")}],
            [{**body, "volume_mm3": -1}],
        )
        invalid = [base, {**base, "unordered_bodies": False,
                          "assembly": {"placements": [body]}}]
        invalid.extend({**base, "assembly": {"placements": p}}
                       for p in invalid_placements)
        with TemporaryDirectory() as temp:
            path = Path(temp) / "model.expected.yml"
            for contract in invalid:
                with self.subTest(contract=contract):
                    path.write_text(yaml.safe_dump(contract))
                    with self.assertRaisesRegex(RuntimeError, "model.expected.yml"):
                        load_expectations(path)


    def test_complete_multi_body_projection_preserves_unordered_inventory(self):
        a = {"closed": True, "minimum": [0, 0, 0],
             "maximum": [2, 3, 4], "volume_mm3": 24}
        b = {"closed": True, "minimum": [5, 0, 0],
             "maximum": [7, 3, 4], "volume_mm3": 24}
        c = {"closed": True, "minimum": [10, 0, 0],
             "maximum": [11, 1, 1], "volume_mm3": 1}
        compact = {"tolerance_mm": 0.0001, "tolerance_mm3": 0.01,
                   "unordered_bodies": True,
                   "assembly": {"placements": [{"bodies": [a, b]}, c], "contacts": []}}
        with TemporaryDirectory() as temp:
            path = Path(temp) / "model.expected.yml"
            path.write_text(yaml.safe_dump(compact))
            derived = load_expectations(path)
            path.write_text(yaml.safe_dump({**compact, "bodies": [a, b, c]}))
            self.assertEqual(derived, load_expectations(path))
        verify_measurements([c, b, a], derived)
        with self.assertRaises(RuntimeError):
            verify_measurements([c, b, {**a, "volume_mm3": 23}], derived)
        with self.assertRaises(RuntimeError):
            expand_placement_edit(derived, {"placement_changes": {}})
