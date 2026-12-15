from copy import deepcopy
import math
from pathlib import Path
import runpy
import unittest
from unittest.mock import patch

from cad_model_build.profile_verification import (
    prism_expectation, verify_prism_geometry, verify_profile_pairs,
)


PROFILE = {"id": "mitred-strip", "xz": [[-422, 12], [422, 12], [410, 24], [-410, 24]],
           "y": [0, 12]}


def observed(profile=PROFILE):
    expected = prism_expectation(profile)
    body = {"name": "candidate", "closed": True, "minimum": expected["minimum"],
            "maximum": expected["maximum"], "volume_mm3": expected["volume_mm3"]}
    # Independent explicit native observation for the mitred example.
    faces = [
        {"surface_type": "plane", "plane_normal": [0,-1,0], "centroid": [0,0,18], "area": 9984},
        {"surface_type": "plane", "plane_normal": [0,1,0], "centroid": [0,12,18], "area": 9984},
        {"surface_type": "plane", "plane_normal": [0,0,-1], "centroid": [0,6,12], "area": 10128},
        {"surface_type": "plane", "plane_normal": [0,0,1], "centroid": [0,6,24], "area": 9840},
        {"surface_type": "plane", "plane_normal": [math.sqrt(0.5),0,math.sqrt(0.5)],
         "centroid": [416,6,18], "area": 144*math.sqrt(2)},
        {"surface_type": "plane", "plane_normal": [-math.sqrt(0.5),0,math.sqrt(0.5)],
         "centroid": [-416,6,18], "area": 144*math.sqrt(2)},
    ]
    edges = []
    for a, b in expected["edges"]:
        edges.append({"start": b, "end": a, "length": math.dist(a,b),
                      "mid": [(x+y)/2 for x,y in zip(a,b)]})
    return expected, body, faces, edges


class ProfileVerificationTests(unittest.TestCase):
    def test_actual_mft_assembly_reference_contract_loads_without_cad(self):
        # Catch broken shared model expectations before starting native CI.
        repo = Path(__file__).resolve().parents[3]
        helper = repo / "models/assemblies/simple_mft_assembly/verify/mft_profiles.py"
        profiles = runpy.run_path(str(helper))["profiles"]()
        self.assertEqual(set(profiles), {"simple-mft-worktop", "right-extension", "festool-guide"})
        self.assertAlmostEqual(profiles["simple-mft-worktop"]["volume_mm3"],
                               7397527.729135619, delta=0.05)
        self.assertEqual(tuple(profiles["simple-mft-worktop"]["minimum"]), (-402.5, -277.5, 0))

    def test_independent_mitre_volume_and_boundary(self):
        expected, body, faces, edges = observed()
        self.assertEqual(expected["volume_mm3"], 119808)
        verify_prism_geometry(body, list(reversed(faces)), edges, expected, 0.05)

    def test_wrong_shapes_with_same_bounds_and_volume_fail(self):
        expected, body, faces, edges = observed()
        for change in ("missing_edge", "duplicate_face", "curved_face", "wrong_mitre",
                       "wrong_plane", "wrong_edge_mid", "wrong_length", "open", "volume"):
            with self.subTest(change=change):
                b, f, e = deepcopy((body, faces, edges))
                if change == "missing_edge":
                    e.pop()
                elif change == "duplicate_face":
                    f[0] = f[1]
                elif change == "curved_face":
                    f[0]["surface_type"] = "cylinder"
                elif change == "wrong_mitre":
                    e[1]["end"] = [420,0,12]
                elif change == "wrong_plane":
                    f[0]["centroid"][1] = 0.1
                elif change == "wrong_edge_mid":
                    e[0]["mid"][2] += 0.01
                elif change == "wrong_length":
                    e[0]["length"] += 0.01
                elif change == "open":
                    b["closed"] = False
                elif change == "volume":
                    b["volume_mm3"] += 0.1
                with self.assertRaises(RuntimeError):
                    verify_prism_geometry(b, f, e, expected, 0.05)

    def test_invalid_profiles_are_rejected(self):
        for p in (
            {**PROFILE, "xz": [[0,0],[1,1],[0,1],[1,0]]},
            {**PROFILE, "xz": [[0,0],[1,0],[0.2,0.2],[0,1]]},
            {**PROFILE, "y": [12,0]},
            {**PROFILE, "y": [0,float("nan")]},
        ):
            with self.subTest(p=p), self.assertRaises(RuntimeError):
                prism_expectation(p)

    def test_both_bodies_proved_without_sampling(self):
        expected, candidate, faces, edges = observed()
        reference = {**candidate, "name": "reference"}
        rows = {("candidate", "reference"): {"candidate": candidate, "reference": reference}}
        with patch("cad_model_build.profile_verification.query",
                   side_effect=lambda _, command, args: {"faces": faces} if command == "model.faces"
                   else {"edges": edges}) as native:
            result = verify_profile_pairs(None, rows, [PROFILE], volume_tolerance=0.05)
        self.assertEqual(result, set(rows))
        self.assertEqual(rows[("candidate", "reference")]["verification"], "independent-profile")
        self.assertEqual([call.args[1] for call in native.call_args_list],
                         ["model.faces", "model.edges", "model.faces", "model.edges"])

    def test_reference_mismatch_and_unmatched_profile_fail(self):
        expected, candidate, faces, edges = observed()
        reference = {**candidate, "name": "reference"}
        rows = {("candidate", "reference"): {"candidate": candidate, "reference": reference}}
        with patch("cad_model_build.profile_verification.query",
                   side_effect=lambda _, cmd, args: {"faces": faces} if cmd == "model.faces"
                   else {"edges": edges[:-1] if args["body"] == "reference" else edges}):
            with self.assertRaises(RuntimeError):
                verify_profile_pairs(None, rows, [PROFILE], volume_tolerance=0.05)
        self.assertNotEqual(rows[("candidate", "reference")].get("status"), "passed")
        with self.assertRaises(RuntimeError):
            verify_profile_pairs(None, {}, [PROFILE], volume_tolerance=0.05)
