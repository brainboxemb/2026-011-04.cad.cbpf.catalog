import copy
from math import pi
import unittest
from unittest.mock import patch

from cad_model_build.assembly_verification import (
    verify_assembly, physical_assembly_change, verify_local_cylinder_axes,
    native_cylinder_lines, verify_sheet_flat_pattern, observe_assembly,
)
from cad_model_build.parameter_verification import _verify_edit_counters, _zero_counter_issue
from cad_model_build.measurements import verify_measurements


def frame(x):
    return {"origin": [x, 0, 0], "x": [1, 0, 0], "y": [0, 1, 0], "z": [0, 0, 1]}


class AssemblyVerificationTests(unittest.TestCase):
    def setUp(self):
        self.bodies = [
            {"name": name, "closed": True, "volume_mm3": 8,
             "minimum": [x-1, -1, 0], "maximum": [x+1, 1, 2]}
            for name, x in (("seed", -5), ("copy", 5))
        ]
        self.tree = {"components": [
            {"id": 0, "name": "root", "bodies": []},
            {"id": 1, "name": "Part", "bodies": ["seed"]},
        ]}
        self.mass = {"occurrences": [
            {"component": 1, "occurrence": i, "path": [i], "frame": frame(x),
             "bodies": [{"name": name, "closed": True, "volume_mm3": 8}]}
            for i, x, name in ((2, -5, "seed"), (3, 5, "copy"))
        ]}
        self.interference = {"unchecked": [], "budget_exceeded": False,
                             "checked": 2, "interferences": []}
        self.contract = {"placements": [
            {"definition": "Part", "frame": frame(x), "volume_mm3": 8}
            for x in (-5, 5)
        ], "contacts": []}

    def verify(self):
        return verify_assembly(self.bodies, self.tree, self.mass, self.interference,
                               self.contract, tolerance_mm=0.0001, tolerance_mm3=0.05)

    def test_linked_placements(self):
        identities, _ = self.verify()
        self.assertEqual(identities, [(1, 2, (2,)), (1, 3, (3,))])

    def linked_bore_contract(self):
        for placement in self.contract["placements"]:
            placement.update(definition_key="part", no_children=True,
                             local_cylinder_axes=[{"axis": "z", "point_mm": [0.5, 0, 0],
                                                   "radius_mm": 0.25}])
        self.contract["linked_bore_definitions"] = ["part"]
        # The second instance turns 90 degrees about Z; local +X becomes +Y.
        rotated = {"origin": [5, 0, 0], "x": [0, 1, 0], "y": [-1, 0, 0], "z": [0, 0, 1]}
        self.contract["placements"][1]["frame"] = rotated
        self.mass["occurrences"][1]["frame"] = rotated
        first = {"faces": [{"cylinder": {"origin": [-4.5, 0, 0], "axis": [0, 0, 1],
                                        "radius": 0.25}}]}
        second = {"faces": [{"cylinder": {"origin": [5, 0.5, 2], "axis": [0, 0, -1],
                                         "radius": 0.25}}]}
        return first, second

    def observe_bores(self, replies, *, reuse=False):
        with patch("cad_model_build.assembly_verification.query",
                   side_effect=[self.tree, self.mass, self.interference, *replies]) as rpc:
            report = observe_assembly(None, self.bodies, self.contract,
                                      tolerance_mm=0.0001, tolerance_mm3=0.05,
                                      reuse_linked_bores=reuse)
        return report, rpc

    def test_linked_bore_proof_matches_rotated_native_observation_and_reuses_one_query(self):
        first, second = self.linked_bore_contract()
        direct, rpc = self.observe_bores([first, second])
        self.assertEqual(rpc.call_count, 5)
        self.assertEqual(direct["cylinder_axes"][1]["verification"], "direct-linked-audit")
        reused, rpc = self.observe_bores([first], reuse=True)
        self.assertEqual(rpc.call_count, 4)
        self.assertEqual(reused["cylinder_axes"][1]["verification"], "linked-definition")
        self.assertEqual(reused["cylinder_axes"][1]["representative_body"], "seed")
        self.assertEqual(direct["cylinder_axes"][1]["native_lines"],
                         reused["cylinder_axes"][1]["native_lines"])

    def test_linked_bore_proof_rejects_moved_bore_and_wrong_pose(self):
        first, second = self.linked_bore_contract()
        second["faces"][0]["cylinder"]["origin"][1] = 0.6
        with self.assertRaisesRegex(RuntimeError, "Linked native cylinder lines disagree"):
            self.observe_bores([first, second])
        shifted = copy.deepcopy(first)
        shifted["faces"][0]["cylinder"]["origin"][0] += 0.1
        with self.assertRaisesRegex(RuntimeError, "Expected local cylinder axis"):
            self.observe_bores([shifted], reuse=True)
        self.mass["occurrences"][1]["frame"] = frame(5)
        with self.assertRaisesRegex(RuntimeError, "native placement"):
            self.observe_bores([first], reuse=True)

    def test_linked_bore_proof_does_not_accept_distinct_native_definitions(self):
        first, _ = self.linked_bore_contract()
        self.tree["components"].append({"id": 4, "name": "Part", "bodies": ["copy"]})
        self.mass["occurrences"][1]["component"] = 4
        with self.assertRaisesRegex(RuntimeError, "shared component definitions"):
            self.observe_bores([first], reuse=True)

    def test_wrong_owner_rejected(self):
        self.tree["components"][0]["bodies"] = ["stray"]
        with self.assertRaisesRegex(RuntimeError, "ownership"):
            self.verify()

    def test_wrong_pose_rejected(self):
        self.mass["occurrences"][1]["frame"] = frame(-5)
        with self.assertRaisesRegex(RuntimeError, "native placement"):
            self.verify()

    def test_unchecked_interference_rejected(self):
        self.interference["unchecked"] = ["unknown"]
        with self.assertRaisesRegex(RuntimeError, "Incomplete"):
            self.verify()

    def test_unexpected_interference_rejected(self):
        self.interference["interferences"] = [{"a": "seed", "b": "copy", "volume_mm3": 1}]
        with self.assertRaisesRegex(RuntimeError, "Unexpected assembly interferences"):
            self.verify()

    def test_unordered_measurement_retains_strict_geometry(self):
        contract = {"bodies": self.bodies, "unordered_bodies": True,
                    "tolerance_mm": 0.0001, "tolerance_mm3": 0.05}
        verify_measurements(list(reversed(self.bodies)), contract)
        wrong = copy.deepcopy(self.bodies)
        wrong[0]["volume_mm3"] = 10
        with self.assertRaisesRegex(RuntimeError, "geometric match"):
            verify_measurements(wrong, contract)

    def test_zero_counter_requires_physical_change(self):
        identities, _ = self.verify()
        before = {"identities": identities, "mass": self.mass}
        after = copy.deepcopy(before)
        def observed():
            return physical_assembly_change(before, after, tolerance_mm=0.0001, tolerance_mm3=0.05)
        response = {"errors": [], "recomputed": 0, "restored": 0}
        self.assertFalse(observed())
        with self.assertRaisesRegex(RuntimeError, "Native parameter edit failed"):
            _verify_edit_counters(response, physical_change=observed())
        after["mass"]["occurrences"][0]["frame"] = frame(-6)
        self.assertTrue(observed())
        _verify_edit_counters(response, physical_change=observed())
        after["identities"] = []
        self.assertFalse(observed())

    def test_zero_counter_accepts_independent_volume_change(self):
        identities, _ = self.verify()
        before = {"identities": identities, "mass": self.mass}
        after = copy.deepcopy(before)
        after["mass"]["occurrences"][0]["bodies"][0]["volume_mm3"] = 9
        self.assertTrue(physical_assembly_change(before, after, tolerance_mm=0.0001, tolerance_mm3=0.05))

    def test_wrong_parent_rejected(self):
        for placement in self.contract["placements"]:
            placement["parent_definition"] = "root"
        self.tree["components"][1]["parent"] = 0
        self.verify()
        self.tree["components"][1]["parent"] = 9
        with self.assertRaisesRegex(RuntimeError, "native placement"):
            self.verify()

    def test_invalid_counters_rejected_even_with_physical_change(self):
        for response in ({"recomputed": -1}, {"recomputed": True}, {"recomputed": 1, "restored": -1}):
            with self.subTest(response=response), self.assertRaises(RuntimeError):
                _verify_edit_counters(response, physical_change=True)


    def test_physical_change_detects_local_bore_shift_without_pose_or_volume_change(self):
        identities, _ = self.verify()
        before = {"identities": identities, "mass": self.mass,
                  "body_geometry": self.bodies}
        after = copy.deepcopy(before)

        def observed():
            return physical_assembly_change(before, after, tolerance_mm=0.0001,
                                            tolerance_mm3=0.05)

        def report(origin, axis, split=False):
            face = {"cylinder": {"origin": origin, "axis": axis, "radius": 2.7}}
            faces = [face, copy.deepcopy(face)] if split else [face]
            return [{"body": "seed", "native_lines": native_cylinder_lines(faces, 0.0001)}]

        before["cylinder_axes"] = report([24, 0, 0], [0, 0, 1])
        after["cylinder_axes"] = report([24, 0, 11], [0, 0, -1], split=True)
        self.assertFalse(observed())
        after["cylinder_axes"] = report([25, 0, 11], [0, 0, -1])
        self.assertTrue(observed())
        del after["cylinder_axes"]
        self.assertFalse(observed())

    def test_zero_counter_exception_requires_explicit_tracked_edit(self):
        contract = {"assembly": self.contract}
        edit = {"assembly": self.contract}
        changed = {"recomputed": 0, "restored": 0}
        self.assertIsNone(_zero_counter_issue(contract, edit))
        with self.assertRaises(RuntimeError):
            _verify_edit_counters(changed, physical_change=bool(_zero_counter_issue(contract, edit)))
        edit["zero_counter_issue"] = "upstream#494"
        self.assertEqual(_zero_counter_issue(contract, edit), "upstream#494")
        _verify_edit_counters(changed, physical_change=bool(_zero_counter_issue(contract, edit)))
        for invalid_contract, invalid_edit in (({}, edit), (contract, {"zero_counter_issue": "upstream#494"}),
                                                (contract, {**edit, "zero_counter_issue": ""}),
                                                (contract, {**edit, "zero_counter_issue": True})):
            with self.subTest(edit=invalid_edit), self.assertRaises(RuntimeError):
                _zero_counter_issue(invalid_contract, invalid_edit)


    def multi_body_fixture(self):
        self.tree["components"][1]["bodies"].append("detail")
        for index, row in enumerate(self.mass["occurrences"]):
            x = row["frame"]["origin"][0]
            name = f"detail-{index}"
            detail = {"name": name, "closed": True, "volume_mm3": 2,
                      "minimum": [x-1, 2, 0], "maximum": [x+1, 3, 1]}
            self.bodies.append(detail)
            row["bodies"].append({"name": name, "closed": True, "volume_mm3": 2})
            p = self.contract["placements"][index]
            p.pop("volume_mm3")
            p["bodies"] = [dict(self.bodies[index]), dict(detail)]
            p["no_children"] = True
        self.interference["checked"] = 4

    def test_multi_body_linked_component_does_not_need_child_components(self):
        self.multi_body_fixture()
        identities, matched = self.verify()
        self.assertEqual(identities, [(1, 2, (2,)), (1, 3, (3,))])
        self.assertEqual(len(matched), 4)
        self.mass["occurrences"][0]["bodies"].reverse()
        self.verify()
        self.tree["components"][1]["children"] = [{"id": 9}]
        with self.assertRaisesRegex(RuntimeError, "Unexpected child components"):
            self.verify()

    def test_multi_body_contract_rejects_misowned_detail_with_same_volume(self):
        self.multi_body_fixture()
        self.mass["occurrences"][0]["bodies"][1], self.mass["occurrences"][1]["bodies"][1] = (
            self.mass["occurrences"][1]["bodies"][1], self.mass["occurrences"][0]["bodies"][1])
        with self.assertRaisesRegex(RuntimeError, "native placement"):
            self.verify()

    def test_multi_body_contract_rejects_missing_bounds(self):
        self.multi_body_fixture()
        del self.contract["placements"][0]["bodies"][1]["minimum"]
        with self.assertRaisesRegex(RuntimeError, "complete body geometry"):
            self.verify()

    def test_physical_change_checks_nonfirst_body_and_world_bounds(self):
        self.multi_body_fixture()
        identities, _ = self.verify()
        before = {"identities": identities, "mass": self.mass, "body_geometry": self.bodies}
        after = copy.deepcopy(before)
        def observed():
            return physical_assembly_change(before, after, tolerance_mm=0.0001, tolerance_mm3=0.05)
        self.assertFalse(observed())
        after["mass"]["occurrences"][0]["bodies"][1]["volume_mm3"] = 3
        self.assertTrue(observed())
        after = copy.deepcopy(before)
        after["body_geometry"][2]["minimum"][1] += 1
        after["body_geometry"][2]["maximum"][1] += 1
        self.assertTrue(observed())
        after["mass"]["occurrences"][0]["bodies"][1]["name"] = "unexpected"
        self.assertFalse(observed())


    def test_equal_display_names_can_identify_distinct_definitions(self):
        self.tree["components"].append({"id": 4, "name": "Part", "bodies": ["copy"]})
        self.mass["occurrences"][1]["component"] = 4
        self.contract["placements"][0]["definition_key"] = "left"
        self.contract["placements"][1]["definition_key"] = "right"
        self.verify()
        self.contract["placements"][1]["definition_key"] = "left"
        with self.assertRaisesRegex(RuntimeError, "shared component definitions"):
            self.verify()

    def test_linked_groups_cannot_be_exchanged(self):
        self.tree["components"].append({"id": 4, "name": "Part", "bodies": ["copy"]})
        self.mass["occurrences"][1]["component"] = 4
        # Each group needs two linked occurrences, not merely two definitions
        # with the same display name.
        for index, row in enumerate(copy.deepcopy(self.mass["occurrences"])):
            x = 20 + index * 10
            row.update(occurrence=10+index, path=[10+index], frame=frame(x))
            row["bodies"][0]["name"] = f"extra{index}"
            self.mass["occurrences"].append(row)
            self.bodies.append({"name": f"extra{index}", "closed": True,
                                "volume_mm3": 8, "minimum": [x-1,-1,0],
                                "maximum": [x+1,1,2]})
            self.contract["placements"].append({"definition": "Part",
                "frame": frame(x), "volume_mm3": 8})
        self.interference["checked"] = 4
        for index, placement in enumerate(self.contract["placements"]):
            placement["definition_key"] = "left" if index % 2 == 0 else "right"
        self.verify()
        self.mass["occurrences"][2]["component"] = 4
        self.mass["occurrences"][3]["component"] = 1
        with self.assertRaisesRegex(RuntimeError, "Expected linked placements"):
            self.verify()

    def test_contact_requires_exact_occurrence_pair(self):
        for label, p in zip(("seed", "copy"), self.contract["placements"], strict=True):
            p["label"] = label
        self.contract["contacts"] = [{"placements": ["seed", "copy"], "volume_mm3": 1}]
        self.interference["interferences"] = [{
            "a_part": {"component": "Part", "path_ids": [2]},
            "b_part": {"component": "Part", "path_ids": [3]},
            "volume_mm3": 1,
        }]
        self.verify()
        self.interference["interferences"][0]["b_part"]["path_ids"] = [5]
        with self.assertRaisesRegex(RuntimeError, "Unexpected contact count"):
            self.verify()


    def test_nested_body_cylindrical_wall_uses_the_matched_physical_body(self):
        self.multi_body_fixture()
        housing = self.contract["placements"][0]["bodies"][0]
        housing["cylindrical_walls"] = [{"center_mm": [-5, 0],
                                        "radius_mm": 0.5,
                                        "z_interval_mm": [0.5, 2]}]
        faces = {"faces": [{"cylinder": {"radius": 0.5, "origin": [-5, 0, 0],
                                        "axis": [0, 0, 1]},
                            "area": 2 * pi * 0.5 * 1.5,
                            "centroid": [-5, 0, 1.25]}]}
        report, rpc = self.observe_bores([faces])
        self.assertEqual(rpc.call_count, 4)
        self.assertEqual(rpc.call_args.args[1:], ("model.faces", {"body": "seed"}))
        self.assertEqual(report["cylindrical_walls"][0]["body"], "seed")
        bad = copy.deepcopy(faces)
        bad["faces"][0]["area"] /= 2
        with self.assertRaisesRegex(RuntimeError, "Expected cylindrical wall"):
            self.observe_bores([bad])



class LocalCylinderAxisTests(unittest.TestCase):
    def test_quarter_turn_and_reversed_native_axis(self):
        pose = {"origin": [100, 12, 200], "x": [0, 0, -1],
                "y": [0, 1, 0], "z": [1, 0, 0]}
        expected = [{"axis": "z", "point_mm": [25, 0, 0], "radius_mm": 2.7},
                    {"axis": "x", "point_mm": [0, 0, -43], "radius_mm": 2.7}]
        faces = [{"cylinder": {"origin": [110, 12, 175], "axis": [-1, 0, 0], "radius": 2.7}},
                 {"cylinder": {"origin": [57, 12, 195], "axis": [0, 0, 1], "radius": 2.7}}]
        self.assertEqual(len(verify_local_cylinder_axes(faces, pose, expected, 1e-4)), 2)
        faces[0]["cylinder"]["origin"][2] += 1
        with self.assertRaisesRegex(RuntimeError, "Expected local cylinder axis"):
            verify_local_cylinder_axes(faces, pose, expected, 1e-4)

class SheetFlatPatternTests(unittest.TestCase):
    def test_exact_native_sheet_contract(self):
        flat = {"rule": "Sheet rule", "thickness": 2, "k_factor": 0.4,
                "bends": [{}, {}], "cutout_shapes": [{}], "pockets": [],
                "roll_table": [{"angle_deg": 90, "radius": 1.0, "length": 8.4}],
                "flat_size_mm": [30, 8.4, 2]}
        expected = {"rule": "Sheet rule", "thickness": 2, "k_factor": 0.4,
                    "bend_count": 2, "cutout_count": 1, "pocket_count": 0,
                    "roll_count": 1, "flat_size_mm": [30, 8.4, 2],
                    "rolls": [{"angle_deg": 90, "radius": 1.0, "length": 8.4}]}
        verify_sheet_flat_pattern(flat, expected)
        for key, value in (("rule", "Wrong"), ("thickness", 3), ("bend_count", 1),
                           ("cutout_count", 2), ("pocket_count", 1), ("roll_count", 2),
                           ("flat_size_mm", [31, 8.4, 2]), ("rolls", [{"radius": 3}])):
            with self.subTest(key=key), self.assertRaisesRegex(RuntimeError, "flat-pattern mismatch"):
                verify_sheet_flat_pattern(flat, {**expected, key: value})
        del flat["cutout_shapes"]
        with self.assertRaisesRegex(RuntimeError, "cutout_count"):
            verify_sheet_flat_pattern(flat, expected)

    def test_native_flat_geometry_is_order_independent_and_exact(self):
        circles = [{"circle": {"center": [10, 0], "radius": 2}},
                   {"circle": {"center": [20, 0], "radius": 1.6}}]
        pocket = {"depth_mm": 0.4, "z0_mm": 0, "z1_mm": 0.4,
                  "outline_shape": {"circle": {"center": [20, 0], "radius": 2}},
                  "cutout_shapes": [circles[1]]}
        flat = {"bends": [{"radius": 0.6, "angle_deg": -90},
                          {"radius": 0.6, "angle_deg": 90}],
                "cutout_shapes": list(reversed(circles)), "pockets": [pocket]}
        expected = {"bend_count": 2, "uniform_bends": {"radius": 0.6, "absolute_angle_deg": 90},
                    "cutout_shapes": circles, "pockets": [pocket]}
        verify_sheet_flat_pattern(flat, expected)
        for key, value in (
            ("cutout_shapes", [circles[0], circles[0]]),
            ("cutout_shapes", [{"circle": {"center": [10.01, 0], "radius": 2}}, circles[1]]),
            ("pockets", [{**pocket, "depth_mm": 0.5}]),
            ("pockets", [{**pocket, "cutout_shapes": []}]),
            ("uniform_bends", {"radius": 0.8, "absolute_angle_deg": 90}),
            ("uniform_bends", {"radius": 0.6, "absolute_angle_deg": 45}),
        ):
            with self.subTest(key=key), self.assertRaisesRegex(RuntimeError, "flat-pattern mismatch"):
                verify_sheet_flat_pattern(flat, {**expected, key: value})
        with self.assertRaisesRegex(RuntimeError, "cutout_shapes"):
            verify_sheet_flat_pattern({**flat, "cutout_shapes": None}, expected)

    def linked_fixture(self):
        fixture = AssemblyVerificationTests()
        fixture.setUp()
        fixture.multi_body_fixture()
        definition = fixture.tree["components"][1]
        definition["occurrences"] = [{"id": 2, "name": "Part:1"},
                                     {"id": 3, "name": "Part:2"}]
        for index, row in enumerate(fixture.mass["occurrences"]):
            suffix = "" if index == 0 else " (Part:2)"
            for body, local in zip(row["bodies"], ("seed", "detail"), strict=True):
                old = body["name"]
                body["name"] = local + suffix
                next(b for b in fixture.bodies if b["name"] == old)["name"] = body["name"]
            fixture.contract["placements"][index]["bodies"][1]["flat_pattern"] = {
                "rule": "Sheet rule", "bend_count": 2}
        return fixture

    def observe_linked(self, fixture):
        flat = {"rule": "Sheet rule", "bends": [{}, {}]}
        with patch("cad_model_build.assembly_verification.query",
                   side_effect=[fixture.tree, fixture.mass, fixture.interference, flat]) as rpc:
            report = observe_assembly(None, fixture.bodies, fixture.contract,
                                      tolerance_mm=0.0001, tolerance_mm3=0.05)
        return report, rpc

    def test_queries_definition_once_and_records_both_placed_bodies(self):
        report, rpc = self.observe_linked(self.linked_fixture())
        (flat,) = report["flat_patterns"]
        self.assertEqual(flat["body"], "detail")
        self.assertEqual(flat["component"], 1)
        self.assertEqual(flat["placements"], [
            {"body": "detail", "path": [2]},
            {"body": "detail (Part:2)", "path": [3]}])
        self.assertEqual(rpc.call_count, 4)
        self.assertEqual(rpc.call_args.args[2], {"body": "detail", "summary": True})

    def test_rejects_mismatched_occurrence_suffix(self):
        fixture = self.linked_fixture()
        fixture.mass["occurrences"][1]["bodies"][1]["name"] = "detail (Part:9)"
        next(b for b in fixture.bodies if b["name"] == "detail (Part:2)")["name"] = "detail (Part:9)"
        with self.assertRaisesRegex(RuntimeError, "unique sheet definition"):
            self.observe_linked(fixture)

    def test_rejects_wrong_contract_on_linked_placement(self):
        fixture = self.linked_fixture()
        fixture.contract["placements"][1]["bodies"][1]["flat_pattern"]["bend_count"] = 3
        with self.assertRaisesRegex(RuntimeError, "bend_count"):
            self.observe_linked(fixture)

