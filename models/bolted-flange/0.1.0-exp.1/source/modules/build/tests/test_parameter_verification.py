from dataclasses import dataclass
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import Mock, patch

from cad_model_build.parameter_verification import (
    _edit_request, _edited_reopen_flags, _verify_edit_result,
    verify_appearance, verify_presentation, verify_table,
)


class ParameterVerificationTests(unittest.TestCase):
    def setUp(self):
        self.row = {"unit": "mm", "value": 50, "error": None}
        self.expected = {"size_mm": {"unit": "mm", "value": 50}}
        self.table = {"user": {"size_mm": self.row},
                      "all": {"size_mm": self.row, "Box.length": self.row}}

    def test_feature_inputs_are_not_user_parameters(self):
        verify_table(self.table, self.expected, ["radius_mm"])

    def test_extra_user_parameter_rejected(self):
        self.table["user"]["radius_mm"] = self.row
        with self.assertRaisesRegex(RuntimeError, "Expected user parameters"):
            verify_table(self.table, self.expected, ["radius_mm"])

    def test_hidden_alias_rejected(self):
        self.table["all"]["radius_mm"] = self.row
        with self.assertRaisesRegex(RuntimeError, "Unexpected named"):
            verify_table(self.table, self.expected, ["radius_mm"])

    def test_wrong_unit_rejected(self):
        self.row["unit"] = "cm"
        with self.assertRaisesRegex(RuntimeError, "Incorrect native parameter"):
            verify_table(self.table, self.expected, [])


    def test_native_presentation_checks_physical_mass_and_color(self):
        body = {"volume_mm3": 1000}
        expected = {"material": "PETG prototype", "density_g_cm3": 1.27,
                    "color": "#30343B"}
        measured = {"material": "PETG prototype", "volume_mm3": 1000,
                    "mass_kg": 0.00127}
        definition = {"name": "PETG prototype", "density_g_cm3": 1.27}
        look = {"color": "#30343b"}
        verify_presentation(body, measured, definition, look, expected)
        for actual, material, appearance in (
            ({**measured, "mass_kg": 0.002}, definition, look),
            ({**measured, "material": "Other"}, definition, look),
            (measured, {**definition, "density_g_cm3": 2}, look),
            (measured, definition, {"color": "#FFFFFF"}),
        ):
            with self.assertRaisesRegex(RuntimeError, "Native material/mass/appearance"):
                verify_presentation(body, actual, material, appearance, expected)


    def test_single_edit_preserves_native_request(self):
        request, values = _edit_request(
            {"name": "size_mm", "value": 60}, self.expected
        )
        self.assertEqual(request, {"name": "size_mm", "expression": 60})
        self.assertEqual(values, {"size_mm": 60})

    def test_coupled_dimensions_use_one_atomic_native_request(self):
        expected = {**self.expected, "wall_mm": {"unit": "mm", "value": 4}}
        changes = {"size_mm": 60, "wall_mm": 2}
        request, values = _edit_request({"changes": changes}, expected)
        self.assertEqual(request, {"changes": changes})
        self.assertEqual(values, changes)
        self.assertIsNot(values, changes)
        self.assertEqual(expected["wall_mm"]["value"], 4)

    def test_invalid_atomic_parameter_edit_rejected(self):
        for edit in (
            {"changes": {}},
            {"changes": ["size_mm"]},
            {"changes": {"unknown_mm": 1}},
            {"changes": {"size_mm": 60}, "name": "size_mm", "value": 50},
        ):
            with self.subTest(edit=edit), self.assertRaises(RuntimeError):
                _edit_request(edit, self.expected)


    def test_native_cached_restore_is_valid_for_a_real_edit(self):
        for result in (
            {"errors": [], "recomputed": 1},
            {"errors": [], "recomputed": 0, "restored": 2},
        ):
            _verify_edit_result(result, {"size_mm": 60}, self.expected)

    def test_native_noop_or_error_is_rejected(self):
        for result, value in (
            ({"errors": [], "recomputed": 0}, 60),
            ({"errors": [], "recomputed": 0, "restored": 2}, 50),
            ({"errors": ["failure"], "recomputed": 1}, 60),
        ):
            with self.subTest(result=result), self.assertRaises(RuntimeError):
                _verify_edit_result(result, {"size_mm": value}, self.expected)

    def test_appearance_only_does_not_require_material(self):
        expected = {"color": "#B80D0A"}
        verify_appearance({"color": "#b80d0a"}, expected)
        for actual in ({}, {"color": "#FFFFFF"}, None):
            with self.assertRaisesRegex(RuntimeError, "Native appearance mismatch"):
                verify_appearance(actual, expected)


class SavedEditEvidenceTests(unittest.TestCase):
    def run_edits(self, *, fail_second=False):
        from cad_model_build.parameter_verification import verify_saved_parameters

        @dataclass
        class Measured:
            name: str = "Body"
            closed: bool = True
            minimum: tuple = (0, 0, 0)
            maximum: tuple = (1, 1, 1)
            volume_mm3: float = 1

        body = {"closed": True, "minimum": [0, 0, 0],
                "maximum": [1, 1, 1], "volume_mm3": 1}
        contract = {
            "tolerance_mm": 0.0001, "tolerance_mm3": 0.01,
            "bodies": [body], "parameters": {"size_mm": {"unit": "mm", "value": 50}},
            "edits": [
                {"name": "size_mm", "value": 60, "bodies": [body],
                 "planar_faces": [{"axis": "x", "interval_mm": [0, 1],
                                   "coordinates_mm": [0.5]}]},
                {"name": "size_mm", "value": 70, "bodies": [body]},
            ],
        }
        def table(value):
            row = {"unit": "mm", "value": value, "error": None}
            return {"user": {"size_mm": row}, "all": {"size_mm": row}}

        def query(backend, command, arguments):
            if command == "model.faces":
                return {"faces": [{"plane_normal": [1, 0, 0], "point": [0.5, 0, 0]}]}
            if command == "parameters.change":
                if fail_second and arguments["expression"] == 70:
                    raise RuntimeError("second edit failed")
                return {"errors": [], "recomputed": 1}
            return {}

        engine, backend = Mock(), Mock(trace=[])
        engine.measure.return_value = [Measured()]
        batch = Mock()
        batch.session.return_value = (engine, backend)
        with tempfile.TemporaryDirectory() as tmp:
            evidence = Path(tmp) / "parameter-verification.json"
            with (patch("cad_model_build.parameter_verification.reset_document"),
                  patch("cad_model_build.parameter_verification._query", side_effect=query),
                  patch("cad_model_build.parameter_verification.perf_counter",
                        side_effect=[10, 10.25, 20, 20.5]),
                  patch("cad_model_build.parameter_verification._parameter_table",
                        side_effect=[table(50), table(60), table(70)])):
                if fail_second:
                    with self.assertRaisesRegex(RuntimeError, "second edit failed"):
                        verify_saved_parameters(saved=Path(tmp) / "model.sc", batch=batch,
                                                contract=contract, evidence=evidence)
                else:
                    verify_saved_parameters(saved=Path(tmp) / "model.sc", batch=batch,
                                            contract=contract, evidence=evidence)
            return json.loads(evidence.read_text())

    def test_optional_face_evidence_is_not_carried_to_next_edit(self):
        report = self.run_edits()
        self.assertEqual(report["status"], "passed")
        first, second = report["edits"]
        self.assertEqual(first["after_planar_faces"],
                         [{"axis": "x", "coordinates_mm": [0.5]}])
        self.assertNotIn("after_planar_faces", second)
        self.assertNotIn("after_planar_faces", report)
        self.assertEqual(second["requested_changes"], {"size_mm": 70})
        self.assertEqual(first["change_elapsed_seconds"], 0.25)
        self.assertEqual(second["change_elapsed_seconds"], 0.5)

    def test_failed_edit_does_not_inherit_previous_observations(self):
        report = self.run_edits(fail_second=True)
        self.assertEqual(report["status"], "failed")
        self.assertEqual(report["error"]["message"], "second edit failed")
        self.assertEqual(report["requested_changes"], {"size_mm": 70})
        self.assertEqual(len(report["edits"]), 1)
        self.assertIn("after_planar_faces", report["edits"][0])
        for key in ("change", "change_elapsed_seconds", "after", "after_geometry", "after_planar_faces"):
            self.assertNotIn(key, report)


class CompactAssemblyEditTests(unittest.TestCase):
    def setUp(self):
        self.body = {"closed": True, "minimum": [0, 0, 0],
                     "maximum": [2, 3, 4], "volume_mm3": 24}
        self.placement = {
            **self.body, "label": "Board", "definition": "Board",
            "frame": {"origin": [0, 0, 0], "x": [1, 0, 0],
                      "y": [0, 1, 0], "z": [0, 0, 1]},
            "material": "Wood",
        }
        self.contract = {"bodies": [self.body],
                         "assembly": {"placements": [self.placement], "contacts": []}}

    def test_sparse_edit_preserves_unmentioned_invariants_and_baseline(self):
        from cad_model_build.parameter_verification import expand_placement_edit

        edit = {"name": "width_mm", "value": 4,
                "placement_changes": {"Board": {"maximum": [4, 3, 4],
                                                "volume_mm3": 48, "origin": [1, 0, 0]}}}
        expanded = expand_placement_edit(self.contract, edit)
        expected = {**self.body, "maximum": [4, 3, 4], "volume_mm3": 48}
        self.assertEqual(expanded["bodies"], [expected])
        self.assertEqual(expanded["assembly"]["placements"], [
            {**self.placement, **expected,
             "frame": {**self.placement["frame"], "origin": [1, 0, 0]}}
        ])
        self.assertEqual(self.placement["frame"]["origin"], [0, 0, 0])
        self.assertEqual(self.body["volume_mm3"], 24)
        restore = expand_placement_edit(self.contract, {"placement_changes": {}})
        self.assertEqual(restore["bodies"], self.contract["bodies"])
        self.assertEqual(restore["assembly"], self.contract["assembly"])

    def test_explicit_multi_body_edit_projects_identical_geometry(self):
        from cad_model_build.parameter_verification import expand_placement_edit

        other = {**self.body, "minimum": [3, 0, 0], "maximum": [5, 3, 4]}
        housing = {**self.body, "maximum": [2, 3, 5], "volume_mm3": 30}
        placement = {"definition": "Housing", "frame": self.placement["frame"],
                     "bodies": [housing, other]}
        contract = {**self.contract, "unordered_bodies": True}
        edit = {"name": "height_mm", "value": 5,
                "assembly": {"placements": [placement], "contacts": []}}
        result = expand_placement_edit(contract, edit)
        self.assertEqual(result, {**edit, "bodies": [housing, other]})
        self.assertNotIn("bodies", edit)
        for bad in (
            {**contract, "unordered_bodies": False},
            {k: v for k, v in contract.items() if k != "assembly"},
        ):
            with self.assertRaises(RuntimeError):
                expand_placement_edit(bad, edit)
        for broken in ({}, {"placements": []},
                       {"placements": [{**placement, "bodies": [{"closed": True}]}]}):
            with self.assertRaises(RuntimeError):
                expand_placement_edit(contract, {**edit, "assembly": broken})

    def test_legacy_and_explicit_telemetry_are_preserved(self):
        from cad_model_build.parameter_verification import expand_placement_edit

        legacy = {"bodies": [], "assembly": {}}
        self.assertIs(expand_placement_edit(self.contract, legacy), legacy)
        row = expand_placement_edit(self.contract, {
            "placement_changes": {}, "zero_counter_issue": "forge#494"})
        self.assertEqual(row["zero_counter_issue"], "forge#494")

    def test_invalid_or_ambiguous_expectations_fail_closed(self):
        from cad_model_build.parameter_verification import expand_placement_edit

        for edit in (
            {"placement_changes": {"Typo": {}}},
            {"placement_changes": {"Board": {"material": "Other"}}},
            {"placement_changes": {"Board": {"origin": [], "frame": {}}}},
            {"placement_changes": {"Board": None}},
            {"placement_changes": {}, "bodies": []},
        ):
            with self.subTest(edit=edit), self.assertRaises(RuntimeError):
                expand_placement_edit(self.contract, edit)
        self.contract["bodies"] = []
        with self.assertRaisesRegex(RuntimeError, "baseline body/placement mismatch"):
            expand_placement_edit(self.contract, {"placement_changes": {}})


class EditedPersistencePolicyTests(unittest.TestCase):
    def setUp(self):
        self.edits = [{"name": "width_mm", "value": 4},
                      {"name": "width_mm", "value": 3},
                      {"changes": {"height_mm": 5, "depth_mm": 2}}]

    def test_existing_assembly_contract_still_reopens_every_edit(self):
        self.assertEqual(_edited_reopen_flags({"assembly": {}}, self.edits),
                         (True, True, True))

    def test_explicit_representative_states_are_selected_exactly(self):
        contract = {"assembly": {}, "edited_reopen": [
            {"name": "width_mm", "value": 4},
            {"changes": {"height_mm": 5, "depth_mm": 2}},
        ]}
        self.assertEqual(_edited_reopen_flags(contract, self.edits), (True, False, True))

    def test_missing_ambiguous_or_empty_selection_fails_closed(self):
        for selectors in (
            [],
            [{"name": "width_mm"}],
            [{"name": "width_mm", "value": 99}],
            [self.edits[0], self.edits[0]],
            "selected",
        ):
            with self.subTest(selectors=selectors), self.assertRaises(RuntimeError):
                _edited_reopen_flags({"assembly": {}, "edited_reopen": selectors}, self.edits)
        with self.assertRaises(RuntimeError):
            _edited_reopen_flags({"edited_reopen": [self.edits[0]]}, self.edits)
        with self.assertRaises(RuntimeError):
            _edited_reopen_flags({"assembly": {}, "edited_reopen": [self.edits[0]]},
                                 [self.edits[0], self.edits[0]])
