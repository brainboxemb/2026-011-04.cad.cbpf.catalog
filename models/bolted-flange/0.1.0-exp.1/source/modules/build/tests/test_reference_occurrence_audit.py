import unittest

from cad_model_build.reference_occurrence_audit import audit_occurrences, relative_frame


def frame(origin, x=(1, 0, 0), y=(0, 1, 0), z=(0, 0, 1)):
    return dict(origin=origin, x=x, y=y, z=z)


class OccurrenceAuditTests(unittest.TestCase):
    def evidence(self):
        tree = {"components": [
            {"id": 1, "name": "candidate", "bodies": ["C"]},
            {"id": 2, "name": "reference", "bodies": ["R"]},
        ]}
        def row(name, component, path, pose):
            return {"component": component, "path": [path], "frame": pose,
                    "bodies": [{"name": name, "closed": True}]}
        rows = [
            row("c1", 1, 1, frame((2, 0, 0))),
            row("r1", 2, 2, frame((0, 0, 0))),
            row("c2", 1, 3, frame((10, 2, 0), (0, 1, 0), (-1, 0, 0))),
            row("r2", 2, 4, frame((10, 0, 0), (0, 1, 0), (-1, 0, 0))),
        ]
        return [("c1", "r1"), ("c2", "r2")], tree, {"occurrences": rows}

    def test_constant_local_offset_survives_world_rotation(self):
        result = audit_occurrences(*self.evidence())
        self.assertTrue(result["all_groups_eligible_for_review"])
        self.assertEqual(result["physical_pairs"], 2)
        self.assertEqual(result["definition_pairs"], 1)
        self.assertEqual(result["groups"][0]["max_position_delta_mm"], 0)

    def test_wrong_placement_not_eligible_even_with_shared_definition(self):
        pairs, tree, mass = self.evidence()
        mass["occurrences"][2]["frame"]["origin"] = (10, 3, 0)
        result = audit_occurrences(pairs, tree, mass)
        self.assertFalse(result["all_groups_eligible_for_review"])

    def test_reference_definition_not_actually_shared_is_not_eligible(self):
        pairs, tree, mass = self.evidence()
        tree["components"].append({"id": 3, "name": "other", "bodies": ["R2"]})
        mass["occurrences"][3]["component"] = 3
        self.assertFalse(audit_occurrences(pairs, tree, mass)["all_groups_eligible_for_review"])

    def test_reflection_and_scaling_rejected(self):
        for other in (frame((0, 0, 0), z=(0, 0, -1)),
                      frame((0, 0, 0), x=(2, 0, 0))):
            with self.assertRaises(ValueError):
                relative_frame(other, frame((0, 0, 0)))

    def test_missing_inventory_and_multiple_owned_bodies_rejected(self):
        pairs, tree, mass = self.evidence()
        with self.assertRaises(ValueError):
            audit_occurrences(pairs[:1], tree, mass)
        tree["components"][0]["bodies"].append("other")
        with self.assertRaises(ValueError):
            audit_occurrences(pairs, tree, mass)


if __name__ == "__main__":
    unittest.main()
