from copy import deepcopy
import unittest

from cad_model_build.native_weights import refresh_weights


class NativeWeightsTests(unittest.TestCase):
    def profiles(self):
        full = {"schema": 1, "status": "passed", "verification": "full",
                "source_sha": "a" * 40, "forge": {"version": "pin"},
                "solidcraft": {"version": "0.57.0", "allowed_paths": ["/usr/share/fonts"]},
                "models": [{"id": "z", "status": "passed", "elapsed_seconds": 3.1253},
                           {"id": "a-qualification", "status": "passed", "elapsed_seconds": 0.0001}]}
        baseline = {**deepcopy(full), "verification": "baseline"}
        return full, baseline

    def refresh(self, full, baseline):
        return refresh_weights(full, baseline, source_run=10, baseline_source_run=11)

    def test_exact_profiles_keep_every_case_and_provenance(self):
        full, baseline = self.profiles()
        baseline["models"].reverse()
        baseline["models"][1]["elapsed_seconds"] = 0.5
        result = self.refresh(full, baseline)
        self.assertEqual(list(result["variant_seconds"]), ["a-qualification", "z"])
        self.assertEqual(result["variant_seconds"], {"a-qualification": 0.001, "z": 3.125})
        self.assertEqual(result["baseline_variant_seconds"]["z"], 0.5)
        self.assertEqual(result["source_sha"], full["source_sha"])
        self.assertEqual(result["solidcraft"], full["solidcraft"])

    def test_partial_or_mismatched_profiles_rejected(self):
        full, baseline = self.profiles()
        for bad in ({**baseline, "source_sha": "b" * 40},
                    {**baseline, "verification": "full"},
                    {**baseline, "status": "failed"},
                    {**baseline, "solidcraft": {"version": "0.57.0"}},
                    {**baseline, "models": baseline["models"][:1]},
                    {**baseline, "models": [baseline["models"][0]] * 2}):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                self.refresh(full, bad)

    def test_failed_or_invalid_variant_never_becomes_a_weight(self):
        for elapsed in (True, 0, -1, float("nan"), float("inf")):
            full, baseline = self.profiles()
            full["models"][0]["elapsed_seconds"] = elapsed
            with self.assertRaises(ValueError):
                self.refresh(full, baseline)
        full, baseline = self.profiles()
        full["models"][0]["status"] = "failed"
        with self.assertRaises(ValueError):
            self.refresh(full, baseline)
