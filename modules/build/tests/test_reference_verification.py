from dataclasses import dataclass
from hashlib import sha1
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import Mock, patch

from cad_model_build.verification_paths import load_expectations
from cad_model_build.reference_verification import (
    _verify_historical_correction, _verify_multi_reference, match_reference_bodies,
    reference_bytes, reference_translation,
    verify_comparison, verify_saved_reference,
)


class ReferenceVerificationTests(unittest.TestCase):
    def test_reference_hash_and_local_path(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "ci.yml").touch()
            source = root / "cbpf" / "model.py"
            source.parent.mkdir()
            reference = root / "reference"
            reference.mkdir()
            data = b"ISO-10303-21;\n"
            (reference / "reference.step").write_bytes(data)
            contract = {"file": "reference/reference.step",
                        "git_blob": sha1(f"blob {len(data)}\0".encode() + data).hexdigest()}
            self.assertEqual(reference_bytes(source, contract), data)
            for override in ({"file": "../reference.step"}, {"file": "reference.step"}, {"git_blob": "bad"}):
                with self.assertRaises(RuntimeError):
                    reference_bytes(source, {**contract, **override})

    def test_owner_reference_paths_for_nested_sources_and_corrections(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp) / "owner"
            source = root / "cbpf" / "variants" / "model.py"
            source.parent.mkdir(parents=True)
            source.touch()
            (root / "ci.yml").touch()
            reference = root / "reference" / "variants"
            reference.mkdir(parents=True)
            data = b"ISO-10303-21;\n"
            (reference / "original.step").write_bytes(data)
            (reference / "correction.step").write_bytes(data)
            contract = {"git_blob": sha1(f"blob {len(data)}\0".encode() + data).hexdigest()}
            for file in ("original.step", "correction.step"):
                self.assertEqual(reference_bytes(source, {
                    **contract, "file": f"reference/variants/{file}"}), data)
            for path in ("../original.step", "reference/../../outside.step",
                         "cbpf/variants/original.step", "/tmp/reference.step",
                         "reference\\variants\\original.step"):
                with self.assertRaises(RuntimeError):
                    reference_bytes(source, {**contract, "file": path})
            outside = Path(tmp) / "outside.step"
            outside.write_bytes(data)
            (reference / "escape.step").symlink_to(outside)
            with self.assertRaisesRegex(RuntimeError, "escapes"):
                reference_bytes(source, {**contract, "file": "reference/variants/escape.step"})
            with self.assertRaisesRegex(RuntimeError, "blob mismatch"):
                reference_bytes(source, {"file": "reference/variants/original.step", "git_blob": "bad"})

    def test_catalog_reference_layout_and_pinned_bytes(self):
        models = Path(__file__).resolve().parents[3] / "models"
        for step in models.rglob("*"):
            if not step.is_file() or step.suffix.lower() not in (".step", ".stp"):
                continue
            with self.subTest(asset=step.relative_to(models)):
                owner = next(p for p in step.parents if (p / "ci.yml").is_file())
                self.assertTrue(step.is_relative_to(owner / "reference"))
                self.assertTrue((owner / "reference" / "README.md").is_file())
        for expectation in models.rglob("*.expected.yml"):
            contract = load_expectations(expectation).get("reference_step")
            if contract is None:
                continue
            source = expectation.with_name(expectation.name.removesuffix(".expected.yml") + ".py")
            for ref in (contract, contract.get("source_correction")):
                if ref is not None:
                    with self.subTest(contract=expectation.relative_to(models), file=ref["file"]):
                        self.assertTrue(reference_bytes(source, ref))

    def test_reference_translation_is_explicit_and_finite(self):
        self.assertEqual(reference_translation({}), (0, 0, 0))
        self.assertEqual(reference_translation({"translation_mm": [0, 0, 26.8]}),
                         (0, 0, 26.8))
        for value in (None, [1, 2], [0, 0, True], [0, 0, "1"],
                      [0, 0, float("nan")], [0, 0, float("inf")]):
            with self.assertRaises(RuntimeError):
                reference_translation({"translation_mm": value})

    def test_comparison_fails_closed(self):
        contract = {"tolerance_mm": 0.05, "volume_tolerance_mm3": 0.05}
        report = {"identical": True, "deviation": {"max_mm": 0.01},
                  "difference": {"volume_mm3": -0.02}}
        verify_comparison(report, contract)
        for override in ({"identical": False}, {"deviation": {"max_mm": 0.051}},
                         {"difference": {"volume_mm3": -0.051}},
                         {"deviation": {"max_mm": float("nan")}}):
            with self.assertRaises(RuntimeError):
                verify_comparison({**report, **override}, contract)

    def test_multi_body_matching_uses_world_pose_not_order_or_name(self):
        @dataclass(frozen=True)
        class Body:
            name: str
            minimum: tuple
            maximum: tuple
            volume_mm3: float = 1.0
            closed: bool = True

        a = Body("left", (-2, 0, 0), (-1, 1, 1))
        b = Body("right", (1, 0, 0), (2, 1, 1))
        ra = Body("import2", a.minimum, a.maximum)
        rb = Body("import1", b.minimum, b.maximum)
        contract = {"body_count": 2, "tolerance_mm": 0.05, "volume_tolerance_mm3": 0.05}
        self.assertEqual(match_reference_bodies([a, b], [rb, ra], contract),
                         [(a, ra), (b, rb)])
        for refs in ([ra], [ra, ra], [ra, Body("wrong", b.minimum, b.maximum, 1.1)],
                     [ra, Body("open", b.minimum, b.maximum, closed=False)],
                     [ra, Body("shifted", (1.2, 0, 0), (2.2, 1, 1))]):
            with self.assertRaises(RuntimeError):
                match_reference_bodies([a, b], refs, contract)
        for count in (True, 1, 3):
            with self.assertRaises(RuntimeError):
                match_reference_bodies([a, b], [ra, rb], {**contract, "body_count": count})


    def test_reference_mismatch_reports_other_pairs_but_still_fails_gate(self):
        @dataclass(frozen=True)
        class Body:
            name: str
            minimum: tuple
            maximum: tuple
            volume_mm3: float = 1.0
            closed: bool = True

        a = Body("a", (0, 0, 0), (1, 1, 1))
        b = Body("b", (2, 0, 0), (3, 1, 1))
        ra = Body("ra", a.minimum, a.maximum, 0.8)
        rb = Body("rb", b.minimum, b.maximum)

        class Engine:
            def measure(self):
                return [a, b, ra, rb]

        contract = {"body_count": 2, "tolerance_mm": 0.05,
                    "volume_tolerance_mm3": 0.05, "spacing_mm": 0.25}
        report = {"status": "failed"}

        def compare(backend, command, params):
            different = params["a"] == "a"
            return {"identical": not different,
                    "deviation": {"max_mm": 0.2 if different else 0},
                    "difference": {"volume_mm3": 0.2 if different else 0}}

        with patch("cad_model_build.reference_verification.query", side_effect=compare):
            with self.assertRaisesRegex(RuntimeError, "1/2 comparisons passed"):
                _verify_multi_reference(Engine(), None, [a, b], contract, report)
        self.assertEqual(report["status"], "failed")
        self.assertEqual(report["passed_pairs"], 1)
        self.assertIn("matching_error", report)
        self.assertEqual([row["status"] for row in report["pairs"]], ["failed", "passed"])


    def test_historical_correction_requires_exact_missing_cut_signature(self):
        from copy import deepcopy

        correction = {"minimum": [-1, 0, 0], "maximum": [1, 1, 2],
                      "historical_volume_mm3": 4, "corrected_volume_mm3": 3,
                      "historical_deviation_mm": 1, "missing_cut_regions": 2,
                      "historical_faces": 6, "corrected_faces": 18,
                      "provenance": "source revision and independently reconstructed STEP"}
        a = {"minimum": [-1, 0, 0], "maximum": [1, 1, 2],
             "closed": True, "volume_mm3": 3}
        row = {"candidate": a, "reference": {**a, "volume_mm3": 4},
               "comparison": {"identical": False, "deviation": {"max_mm": 1},
                              "difference": {"volume_mm3": 1},
                              "only_in_a": {"regions": 0}, "only_in_b": {"regions": 2},
                              "unlisted_regions": 0, "a": {"faces": 18}, "b": {"faces": 6}}}
        contract = {"tolerance_mm": 0.05, "volume_tolerance_mm3": 0.05}
        _verify_historical_correction(row, correction, contract)
        for key, value in (("only_in_a", {"regions": 1}), ("only_in_b", {"regions": 3}),
                           ("difference", {"volume_mm3": 0.9}),
                           ("deviation", {"max_mm": 1.1}), ("unlisted_regions", 1)):
            changed = deepcopy(row)
            changed["comparison"][key] = value
            with self.assertRaises(RuntimeError):
                _verify_historical_correction(changed, correction, contract)
        with self.assertRaises(RuntimeError):
            _verify_historical_correction(row, {**correction, "historical_volume_mm3": 4.1}, contract)

    def test_source_correction_is_not_implicit_single_body_override(self):
        with self.assertRaisesRegex(RuntimeError, "explicit multi-body reference"):
            verify_saved_reference(saved=None, source=None, batch=None,
                                   contract={"source_correction": {}}, evidence=None)

    def test_diagnostic_correction_never_accepts_open_reference(self):
        @dataclass(frozen=True)
        class Body:
            name: str
            minimum: tuple
            maximum: tuple
            volume_mm3: float = 1.0
            closed: bool = True

        a = Body("a", (0, 0, 0), (1, 1, 1))
        b = Body("b", (2, 0, 0), (3, 1, 1))
        ra = Body("ra", a.minimum, a.maximum, 0.8, closed=False)
        rb = Body("rb", b.minimum, b.maximum)

        class Engine:
            def measure(self):
                return [a, b, ra, rb]

        contract = {"body_count": 2, "tolerance_mm": 0.05,
                    "volume_tolerance_mm3": 0.05, "spacing_mm": 0.25,
                    "source_correction": {}}
        report = {"status": "failed"}
        with patch("cad_model_build.reference_verification.query") as compare:
            with self.assertRaisesRegex(RuntimeError, "Expected closed"):
                _verify_multi_reference(Engine(), None, [a, b], contract, report)
        compare.assert_not_called()
        self.assertEqual(report["status"], "failed")


class LinkedComparisonTests(unittest.TestCase):
    @dataclass(frozen=True)
    class Body:
        name: str
        minimum: tuple
        maximum: tuple
        volume_mm3: float = 1.0
        closed: bool = True

    def execute(self, *, reuse=True, wrong_pose=False, near_limit=False, audit_only=False, correction=False, failed=False):
        body = self.Body
        candidates = [body("c1", (0, 0, 0), (1, 1, 1)),
                      body("c2", (10, 0, 0), (11, 1, 1))]
        references = [body("r1", (0, 0, 0), (1, 1, 1)),
                      body("r2", (10, 0, 0), (11, 1, 1))]
        tree = {"components": [
            {"id": 1, "name": "candidate", "bodies": ["C"]},
            {"id": 2, "name": "reference", "bodies": ["R"]},
        ]}
        def row(name, comp, path, origin):
            return {"component": comp, "path": [path],
                    "frame": {"origin": origin, "x": [1, 0, 0],
                              "y": [0, 1, 0], "z": [0, 0, 1]},
                    "bodies": [{"name": name, "closed": True}]}
        mass = {"occurrences": [
            row("c1", 1, 1, [0, 0, 0]), row("r1", 2, 2, [0, 0, 0]),
            row("c2", 1, 3, [10, 0, 0]),
            row("r2", 2, 4, [10.01 if wrong_pose else 10, 0, 0]),
        ]}
        engine = Mock()
        engine.measure.return_value = candidates + references
        contract = {"body_count": 2, "tolerance_mm": 0.05, "volume_tolerance_mm3": 0.05,
                    "spacing_mm": 0.25, "reuse_linked_definitions": reuse,
                    "audit_linked_definitions": audit_only}
        if correction:
            contract["source_correction"] = {}
        report = {}
        def native(backend, method, args):
            if method == "component.list":
                return tree
            if method == "assembly.mass_properties":
                return mass
            self.assertEqual(method, "inspect.compare")
            self.assertEqual(args["spacing"], 0.25)
            self.assertEqual(args["tolerance"], 0.05)
            return {"identical": not failed, "deviation": {"max_mm": 0.05 if near_limit else 0.01},
                    "difference": {"volume_mm3": 0}}
        with patch("cad_model_build.reference_verification.query", side_effect=native) as query:
            _verify_multi_reference(engine, object(), candidates, contract, report)
        return report, [call.args[1] for call in query.call_args_list]

    def test_one_definition_and_two_physical_occurrences(self):
        report, calls = self.execute()
        self.assertEqual(report["direct_comparisons"], 1)
        self.assertEqual(report["linked_occurrences"], 1)
        self.assertEqual(calls.count("inspect.compare"), 1)
        self.assertEqual(report["pairs"][1]["verification"], "linked-definition")
        self.assertNotIn("comparison", report["pairs"][1])
        self.assertEqual(report["pairs"][1]["comparison_reused_from"]["candidate"], "c1")

    def test_failed_pose_proof_and_near_threshold_compare_all(self):
        for kwargs in ({"wrong_pose": True}, {"near_limit": True}):
            report, calls = self.execute(**kwargs)
            self.assertEqual(report["direct_comparisons"], 2)
            self.assertEqual(calls.count("inspect.compare"), 2)
            self.assertEqual(report["linked_occurrences"], 0)

    def test_default_no_extra_probes_and_all_direct(self):
        report, calls = self.execute(reuse=False)
        self.assertEqual(calls, ["inspect.compare", "inspect.compare"])
        self.assertEqual(report["direct_comparisons"], 2)

    def test_invalid_opt_in_fails_closed(self):
        with self.assertRaises(RuntimeError):
            self.execute(reuse="yes")

    def test_audit_only_never_skips_comparison(self):
        report, calls = self.execute(reuse=False, audit_only=True)
        self.assertTrue(report["occurrence_audit"]["all_groups_eligible_for_review"])
        self.assertEqual(calls.count("inspect.compare"), 2)
        self.assertEqual(report["linked_occurrences"], 0)

    def test_invalid_historical_correction_cannot_pass_linked_pairs(self):
        with self.assertRaisesRegex(RuntimeError, "Expected exactly one documented"):
            self.execute(correction=True)

    def test_failed_representative_cannot_pass_linked_pairs(self):
        with self.assertRaisesRegex(RuntimeError, "0/2"):
            self.execute(failed=True)

    def mixed_profile_case(self, *, coverage=2, ambiguous=False, fail_profile=False,
                           correction=False, near_limit=False):
        body = self.Body
        candidates = [body(f"c{i}", (10*i, 0, 0), (10*i+1, 1, 1))
                      for i in range(4)]
        references = [body(f"r{i}", c.minimum, c.maximum)
                      for i, c in enumerate(candidates)]
        if correction:
            candidates.append(body("c4", (40, 0, 0), (41, 1, 1), 0.8))
            references.append(body("r4", (40, 0, 0), (41, 1, 1)))
        tree = {"components": [
            {"id": i, "name": f"definition{i}", "bodies": [f"body{i}"]}
            for i in range(1, 8)]}
        mass = {"occurrences": []}
        for i in range(len(candidates)):
            cdef, rdef = ((1, 2) if i < 2 else (3, 4) if i < 4 else (6, 7))
            if ambiguous and i == 3:
                rdef = 5
            for name, definition, path, shift in (
                    (f"c{i}", cdef, 2*i+1, 0),
                    (f"r{i}", rdef, 2*i+2, 0.01 if i == 3 else 0)):
                mass["occurrences"].append({
                    "component": definition, "path": [path],
                    "frame": {"origin": [10*i+shift, 0, 0], "x": [1, 0, 0],
                              "y": [0, 1, 0], "z": [0, 0, 1]},
                    "bodies": [{"name": name, "closed": True}]})
        engine = Mock()
        engine.measure.return_value = candidates + references
        contract = {"body_count": len(candidates), "tolerance_mm": 0.05,
                    "volume_tolerance_mm3": 0.05, "spacing_mm": 0.25,
                    "reuse_linked_definitions": True}
        if correction:
            contract["source_correction"] = {
                "corrected_volume_mm3": 0.8, "historical_volume_mm3": 1,
                "minimum": [40, 0, 0], "maximum": [41, 1, 1]}
        report = {"status": "failed"}
        def profiles(backend, rows, specs, **kwargs):
            if fail_profile:
                raise RuntimeError("Independent profile failed")
            keys = {(f"c{i}", f"r{i}") for i in range(2, 2+coverage)}
            for key in keys:
                rows[key].update(status="passed", verification="independent-profile")
            return keys

        calls = []
        def native(backend, method, args):
            if method == "component.list":
                return tree
            if method == "assembly.mass_properties":
                return mass
            self.assertEqual(method, "inspect.compare")
            self.assertEqual(args["spacing"], 0.25)
            self.assertEqual(args["tolerance"], 0.05)
            calls.append(args["a"])
            failed = args["a"] == "c4"
            return {"identical": not failed,
                    "deviation": {"max_mm": 0.2 if failed else 0.05 if near_limit else 0.01},
                    "difference": {"volume_mm3": 0.2 if failed else 0}}
        with patch("cad_model_build.reference_verification.query", side_effect=native), \
             patch("cad_model_build.reference_verification.verify_profile_pairs", side_effect=profiles), \
             patch("cad_model_build.reference_verification._compare_source_correction",
                   return_value={"status": "passed"}) as correct:
            if fail_profile:
                with self.assertRaisesRegex(RuntimeError, "Independent profile failed"):
                    _verify_multi_reference(engine, object(), candidates, contract, report)
                self.assertEqual(calls, [])
                correct.assert_not_called()
            else:
                _verify_multi_reference(engine, object(), candidates, contract, report,
                                        source=Path("model.py"), correction_target=Path("reference.step"))
                if correction:
                    correct.assert_called_once()
                    self.assertEqual(correct.call_args.args[4]["candidate"]["name"], "c4")
                else:
                    correct.assert_not_called()
        return report, calls

    def test_complete_profile_group_does_not_block_linked_brackets(self):
        report, calls = self.mixed_profile_case()
        self.assertFalse(report["occurrence_audit"]["all_groups_eligible_for_review"])
        self.assertEqual(calls, ["c0"])
        self.assertEqual(report["profile_comparisons"], 2)
        self.assertEqual(report["linked_occurrences"], 1)
        self.assertEqual(report["passed_pairs"], 4)

    def test_partial_profile_or_ambiguous_definition_keeps_direct_fallback(self):
        for kwargs, expected in (({"coverage": 1}, ["c0", "c1", "c3"]),
                                 ({"ambiguous": True}, ["c0", "c1"]),
                                 ({"near_limit": True}, ["c0", "c1"])):
            report, calls = self.mixed_profile_case(**kwargs)
            self.assertEqual(calls, expected)
            self.assertEqual(report["linked_occurrences"], 0)
            self.assertEqual(report["passed_pairs"], 4)

    def test_profile_failure_cannot_enable_reuse(self):
        report, calls = self.mixed_profile_case(fail_profile=True)
        self.assertEqual(report["status"], "failed")
        self.assertEqual(calls, [])

    def test_profile_group_with_unique_historical_correction(self):
        report, calls = self.mixed_profile_case(correction=True)
        self.assertEqual(calls, ["c0", "c4"])
        self.assertEqual(report["linked_occurrences"], 1)
        self.assertEqual(report["correction_reuse_guard"]["status"], "proved")
        self.assertEqual(report["accepted_pairs"], 5)

    def correction_case(self, *, extra_mismatch=False, shared_defect=False):
        body = self.Body
        candidates = [body("c1", (0, 0, 0), (1, 1, 1)),
                      body("c2", (10, 0, 0), (11, 1, 1)),
                      body("c3", (20, 0, 0), (21, 1, 1), 0.8)]
        references = [body("r1", (0, 0, 0), (1, 1, 1)),
                      body("r2", (10, 0, 0), (11, 1, 1), 0.9 if extra_mismatch else 1),
                      body("r3", (20, 0, 0), (21, 1, 1))]
        tree = {"components": [
            {"id": 1, "name": "candidate", "bodies": ["C"]},
            {"id": 2, "name": "reference", "bodies": ["R"]},
            {"id": 3, "name": "candidate correction", "bodies": ["C3"]},
            {"id": 4, "name": "reference correction", "bodies": ["R3"]},
        ]}
        def row(name, comp, path, origin):
            return {"component": comp, "path": [path],
                    "frame": {"origin": origin, "x": [1, 0, 0],
                              "y": [0, 1, 0], "z": [0, 0, 1]},
                    "bodies": [{"name": name, "closed": True}]}
        mass = {"occurrences": [
            row("c1", 1, 1, [0, 0, 0]), row("r1", 2, 2, [0, 0, 0]),
            row("c2", 1, 3, [10, 0, 0]), row("r2", 2, 4, [10, 0, 0]),
            row("c3", 1 if shared_defect else 3, 5, [20, 0, 0]),
            row("r3", 2 if shared_defect else 4, 6, [20, 0, 0]),
        ]}
        engine = Mock()
        engine.measure.return_value = candidates + references
        contract = {"body_count": 3, "tolerance_mm": 0.05, "volume_tolerance_mm3": 0.05,
                    "spacing_mm": 0.25, "reuse_linked_definitions": True,
                    "source_correction": {"corrected_volume_mm3": 0.8,
                        "historical_volume_mm3": 1, "minimum": [20, 0, 0],
                        "maximum": [21, 1, 1]}}
        report = {"status": "failed"}
        def native(backend, method, args):
            if method == "component.list":
                return tree
            if method == "assembly.mass_properties":
                return mass
            self.assertEqual(method, "inspect.compare")
            failed = args["a"] == "c3" or (extra_mismatch and args["a"] == "c2")
            return {"identical": not failed, "deviation": {"max_mm": 0.2 if failed else 0},
                    "difference": {"volume_mm3": 0.2 if failed else 0}}
        with patch("cad_model_build.reference_verification.query", side_effect=native) as query, \
             patch("cad_model_build.reference_verification._compare_source_correction",
                   return_value={"status": "passed"}) as correct:
            if extra_mismatch:
                with self.assertRaisesRegex(RuntimeError, "Expected exactly one documented"):
                    _verify_multi_reference(engine, object(), candidates, contract, report,
                                            source=Path("model.py"), correction_target=Path("reference.step"))
                correct.assert_not_called()
            else:
                _verify_multi_reference(engine, object(), candidates, contract, report,
                                        source=Path("model.py"), correction_target=Path("reference.step"))
                correct.assert_called_once()
                self.assertEqual(correct.call_args.args[4]["candidate"]["name"], "c3")
        return report, [call.args[2]["a"] for call in query.call_args_list
                        if call.args[1] == "inspect.compare"]

    def test_correction_stays_direct_while_strict_other_pairs_can_share(self):
        report, calls = self.correction_case()
        self.assertEqual(calls, ["c1", "c3"])
        self.assertEqual(report["correction_reuse_guard"]["status"], "proved")
        self.assertEqual(report["linked_occurrences"], 1)
        self.assertEqual(report["passed_pairs"], 2)
        self.assertEqual(report["accepted_pairs"], 3)
        self.assertEqual(report["source_correction"]["status"], "passed")
        self.assertEqual(report["pairs"][2]["verification"], "direct")

    def test_second_discrepancy_forces_direct_and_fails_original_gate(self):
        report, calls = self.correction_case(extra_mismatch=True)
        self.assertEqual(calls, ["c1", "c2", "c3"])
        self.assertEqual(report["linked_occurrences"], 0)
        self.assertEqual(report["correction_reuse_guard"]["status"], "fallback")

    def test_correction_sharing_definition_forces_all_direct(self):
        report, calls = self.correction_case(shared_defect=True)
        self.assertEqual(calls, ["c1", "c2", "c3"])
        self.assertEqual(report["linked_occurrences"], 0)
        self.assertEqual(report["correction_reuse_guard"]["status"], "fallback-non-singleton")
