from copy import deepcopy
import unittest
from unittest.mock import patch

from cad_model_build.profile_correction import (
    correction_expectations, verify_historical_profile_pair, verify_corrected_profile,
)
from test_profile_boundary import ROUNDED, observations
from cad_model_build.profile_verification import prism_expectation


HISTORICAL = {"id": "stock", "xz": [[-434,0],[434,0],[434,12],[-434,12]], "y": [0,100]}
CONTRACT = {"tolerance_mm": .05, "volume_tolerance_mm3": .05}
CORRECTION = {"minimum": [-434,0,0], "maximum": [434,100,12],
              "historical_volume_mm3": 1041600, "corrected_volume_mm3": 1040913.274122872,
              "historical_faces": 6, "corrected_faces": 8,
              "profiles": {"corrected": ROUNDED, "historical": HISTORICAL,
                           "migration_evidence": "https://github.com/example/repo/actions/runs/1"}}


class ProfileCorrectionTests(unittest.TestCase):
    def test_exact_profiles_must_agree_with_recorded_defect(self):
        expected = correction_expectations(CORRECTION, CONTRACT)
        self.assertAlmostEqual(expected["historical"]["volume_mm3"]-expected["corrected"]["volume_mm3"],
                               686.725877128, places=6)
        for change in ("historical_volume_mm3", "corrected_volume_mm3", "historical_faces", "corrected_faces", "minimum", "maximum"):
            with self.subTest(change=change):
                wrong = deepcopy(CORRECTION)
                wrong[change] = [1,2,3] if change in ("minimum", "maximum") else wrong[change]+1
                with self.assertRaises(RuntimeError):
                    correction_expectations(wrong, CONTRACT)
        wrong = deepcopy(CORRECTION)
        wrong["profiles"].pop("migration_evidence")
        with self.assertRaises(RuntimeError):
            correction_expectations(wrong, CONTRACT)

    def test_three_bodies_verified_without_sample_calls(self):
        corrected = observations(prism_expectation(ROUNDED))
        historical = observations(prism_expectation(HISTORICAL))
        candidate = {**corrected[0], "name": "candidate"}
        old = {**historical[0], "name": "historical"}
        fixed = {**corrected[0], "name": "corrected-step"}
        bodies = {"candidate": corrected, "historical": historical, "corrected-step": corrected}
        def native(_, command, args):
            self.assertIn(command, ("model.faces", "model.edges"))
            body = bodies[args["body"]]
            return {"faces": body[1]} if command == "model.faces" else {"edges": body[2]}
        with patch("cad_model_build.profile_verification.query", side_effect=native) as q:
            proof = verify_historical_profile_pair(None, {"candidate": candidate, "reference": old}, CORRECTION, CONTRACT)
            self.assertEqual(proof["status"], "passed")
            verify_corrected_profile(None, fixed, CORRECTION, CONTRACT)
        self.assertEqual(q.call_count, 6)

    def test_unexpected_corrected_or_historical_shape_fails(self):
        corrected = observations(prism_expectation(ROUNDED))
        historical = observations(prism_expectation(HISTORICAL))
        candidate = {**corrected[0], "name": "candidate"}
        old = {**historical[0], "name": "historical"}
        fixed = {**corrected[0], "name": "corrected-step"}
        def native(_, command, args):
            body = corrected if args["body"] != "candidate" else historical
            return {"faces": body[1]} if command == "model.faces" else {"edges": body[2]}
        with patch("cad_model_build.profile_verification.query", side_effect=native):
            with self.assertRaises(RuntimeError):
                verify_historical_profile_pair(None, {"candidate": candidate, "reference": old}, CORRECTION, CONTRACT)
        with patch("cad_model_build.profile_verification.query", side_effect=lambda _,c,a: {"faces": historical[1]} if c=="model.faces" else {"edges":historical[2]}):
            with self.assertRaises(RuntimeError):
                verify_corrected_profile(None, fixed, CORRECTION, CONTRACT)
