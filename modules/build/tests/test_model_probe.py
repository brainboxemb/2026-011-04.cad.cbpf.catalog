import unittest
import json
import runpy
from pathlib import Path
import tempfile
from unittest.mock import Mock, patch

from cad_model_build.performance import ModelProfile
from cad_model_build.model_probe import (
    AssemblyState, NativeModelProbe, SharedAssemblyEditChecks, single_body, verify_model_checks,
    select_model_tests,
)


class ModelProbeTests(unittest.TestCase):
    def setUp(self):
        self.measured = [{"name": "B", "closed": True, "minimum": [0, 0, 0],
                          "maximum": [2, 3, 4], "volume_mm3": 24}]
        self.mass = {"occurrences": [{"path": [1], "component": 2,
                     "frame": {"origin": [0, 0, 0], "x": [1, 0, 0],
                               "y": [0, 1, 0], "z": [0, 0, 1]},
                     "bodies": [{"name": "B"}]}]}
        self.labels = {"Board": {"path": [1], "component": 2}}

    def test_explicit_groups_and_unconfigured_full_coverage(self):
        def regular(model):
            pass

        def combined(model):
            pass

        namespace = {"test_individual": regular, "test_combined": combined}
        groups = {"model": ["test_individual", "test_combined"],
                  "regression": ["test_combined"]}
        self.assertEqual(select_model_tests(namespace, model_tests=groups),
                         list(namespace.items()))
        self.assertEqual(select_model_tests(namespace, regression=True, model_tests=groups),
                         [("test_combined", combined)])
        self.assertEqual(select_model_tests(namespace, regression=True),
                         sorted(namespace.items()))
        self.assertEqual(select_model_tests({"test_regression_name": combined,
                                             "test_individual": regular}, regression=True),
                         [("test_individual", regular), ("test_regression_name", combined)])
        with self.assertRaises(RuntimeError):
            select_model_tests({}, regression=True)
        for invalid in (
            {"model": ["test_individual"], "regression": ["test_individual"]},
            {"model": groups["model"], "regression": ["test_missing"]},
            {"model": groups["model"], "regression": ["test_combined", "test_combined"]},
            {"model": groups["model"], "regression": []},
        ):
            with self.subTest(invalid=invalid), self.assertRaises(RuntimeError):
                select_model_tests(namespace, regression=True, model_tests=invalid)

    @patch("cad_model_build.model_probe.NativeModelProbe")
    def test_regression_runner_records_only_selected_test(self, probe_class):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / "cbpf/model.py"
            (root / "ci.yml").touch()
            source.parent.mkdir()
            (root / "verify").mkdir()
            (root / "verify/model.verify.py").write_text(
                "def test_individual(model): raise AssertionError('not selected')\n"
                "def test_combined(model): model.edits.append({'changes': {'a': 3}})\n")
            probe_class.return_value.edits = []
            probe_class.return_value.nominal_observations = []
            batch = Mock()
            batch.session.return_value = (Mock(), Mock())
            evidence = root / "model-checks.json"
            tests = select_model_tests(runpy.run_path(str(root / "verify/model.verify.py")),
                                       regression=True,
                                       model_tests={"model": ["test_individual", "test_combined"],
                                                    "regression": ["test_combined"]})
            verify_model_checks(saved=root / "model.sc", tests=tests, test_selection="regression",
                                batch=batch, contract={"parameters": {}, "bodies": [{}]},
                                assembly_before=None, evidence=evidence, verification="regression")
            report = json.loads(evidence.read_text())
            self.assertEqual(report["profile"], "regression")
            self.assertEqual(report["test_selection"], "regression")
            self.assertEqual(report["status"], "passed")
            self.assertEqual(report["selected_tests"], ["test_combined"])
            self.assertEqual([row["name"] for row in report["tests"]],
                             ["test_combined"])
            self.assertEqual(len(report["tests"][0]["edits"]), 1)

    @patch("cad_model_build.model_probe.NativeModelProbe")
    def test_assembly_regression_keeps_all_tests(self, probe_class):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / "cbpf/model.py"
            (root / "ci.yml").touch()
            source.parent.mkdir()
            (root / "verify").mkdir()
            (root / "verify/model.verify.py").write_text(
                "def test_individual(model): model.edits.append({'a': 1})\n"
                "def test_regression_combined(model): model.edits.append({'a': 2})\n")
            probe_class.return_value.edits = []
            probe_class.return_value.nominal_observations = []
            batch = Mock()
            batch.session.return_value = (Mock(), Mock())
            evidence = root / "model-checks.json"
            tests = select_model_tests(runpy.run_path(str(root / "verify/model.verify.py")),
                                       regression=True)
            verify_model_checks(saved=root / "model.sc", tests=tests, test_selection="all",
                                batch=batch, contract={"parameters": {}, "assembly": {}},
                                assembly_before={"placement_labels": self.labels},
                                evidence=evidence, verification="regression")
            report = json.loads(evidence.read_text())
            self.assertEqual(report["test_selection"], "all")
            self.assertEqual([row["name"] for row in report["tests"]],
                             ["test_individual", "test_regression_combined"])

    def state(self):
        return AssemblyState(self.measured, self.mass, self.labels, object(), 1e-4)

    def shared(self, test, *, mapping=None, edits=None):
        namespace = {"test_board": test, "REUSE_ASSEMBLY_EDITS":
                     {"test_board": ("width", 2)} if mapping is None else mapping}
        contract = {"tolerance_mm": 1e-4, "edits":
                    [{"name": "width", "value": 2}] if edits is None else edits}
        return SharedAssemblyEditChecks(select_model_tests(namespace),
                                        namespace["REUSE_ASSEMBLY_EDITS"], contract, self.labels, Mock(),
                                        verification="full")

    def observe_shared(self, checks):
        checks.observe({"width": 2}, {"errors": []}, {}, self.measured,
                       {"mass": self.mass}, object(), 0)

    def test_shared_assembly_edit_consumes_actual_state_without_native_mutation(self):
        def test_board(model):
            self.assertEqual(model.edit("width", 2).part("Board").size, (2, 3, 4))
        checks = self.shared(test_board)
        self.observe_shared(checks)
        checks.finish()
        checks.write()
        self.assertEqual(checks.report["status"], "passed")
        self.assertEqual(checks.report["tests"][0]["edits"][0]["edit_index"], 0)
        self.assertEqual(checks.report["tests"][0]["edits"][0]["geometry"], self.measured)

    @patch("cad_model_build.model_probe.query")
    def test_shared_bore_observation_uses_exact_current_body_and_rechecks_expectation(self, query):
        expected = [{"axis": "z", "point_mm": [1, 2, 0], "radius_mm": 0.5}]
        def test_board(model):
            model.edit("width", 2).part("Board").require_bores(expected)
        faces = [{"cylinder": {"axis": [0, 0, 1], "origin": [1, 2, 0], "radius": 0.5}}]
        def observe(checks, observations):
            checks.observe({"width": 2}, {"errors": []}, {}, self.measured,
                           {"mass": self.mass}, object(), 0, face_observations=observations)
        checks = self.shared(test_board)
        observe(checks, {"B": faces})
        checks.finish()
        query.assert_not_called()
        self.assertEqual(checks.report["tests"][0]["edits"][0]["checks"][0]["kind"],
                         "local_cylinder_axes")
        # A fresh edit with equal bounds/volume but a shifted bore must fail.
        shifted = [{"cylinder": {"axis": [0, 0, 1], "origin": [1.5, 2, 0], "radius": 0.5}}]
        with self.assertRaisesRegex(RuntimeError, "Expected local cylinder axis"):
            observe(self.shared(test_board), {"B": shifted})
        query.assert_not_called()
        # A different body's observation cannot satisfy this check.
        query.return_value = {"faces": faces}
        observe(self.shared(test_board), {"Other": shifted})
        self.assertEqual(query.call_args.args[1:], ("model.faces", {"body": "B"}))

    def test_shared_assertions_reject_actual_geometry_regression(self):
        def test_board(model):
            self.assertEqual(model.edit("width", 2).part("Board").size[0], 2)
        checks = self.shared(test_board)
        self.measured[0]["maximum"][0] = 9
        with self.assertRaises(AssertionError):
            self.observe_shared(checks)
        self.assertEqual(checks.report["tests"][0]["status"], "failed")

    def test_shared_mapping_must_cover_every_test_and_unique_legacy_edit(self):
        for mapping, edits in (({}, None),
                               (None, []),
                               (None, [{"name": "width", "value": 2}] * 2)):
            with self.subTest(mapping=mapping, edits=edits):
                with self.assertRaises(RuntimeError):
                    self.shared(lambda model: None, mapping=mapping, edits=edits)

    def test_shared_checks_cannot_consume_wrong_or_missing_edit(self):
        for test in (lambda model: model.edit("width", 3), lambda model: None):
            checks = self.shared(test)
            with self.assertRaisesRegex(RuntimeError, "declared edit"):
                self.observe_shared(checks)
        with self.assertRaisesRegex(RuntimeError, "Not every"):
            self.shared(lambda model: None).finish()

    def test_part_reads_observed_geometry(self):
        part = self.state().part("Board")
        self.assertEqual(part.size, (2, 3, 4))
        self.assertEqual(part.volume, 24)
        self.measured[0]["maximum"][0] = 9
        self.assertEqual(self.state().part("Board").size[0], 9)

    def _multi_body_state(self):
        self.measured.append({"name": "Detail", "closed": True,
                              "minimum": [1, 0, 0], "maximum": [2, 1, 1],
                              "volume_mm3": 1})
        self.mass["occurrences"][0]["bodies"].append({"name": "Detail"})
        self.labels["Board"]["body_count"] = 2

    def test_multi_body_placement_exposes_actual_individual_bodies(self):
        self._multi_body_state()
        state = self.state()
        self.assertEqual(list(state.placements), ["Board"])
        bodies = state.bodies("Board")
        self.assertEqual([body.body["name"] for body in bodies], ["B", "Detail"])
        self.assertEqual([body.volume for body in bodies], [24, 1])
        self.assertEqual([body.placement["path"] for body in bodies], [[1], [1]])
        self.assertEqual(state.parts, {})
        with self.assertRaisesRegex(RuntimeError, "has 2 bodies"):
            state.part("Board")
        observations = []
        state.set_observations(observations)
        self.assertTrue(all(body.observations is observations for body in bodies))

    def test_multi_body_placement_rejects_bad_native_inventory(self):
        from copy import deepcopy

        self._multi_body_state()
        original = deepcopy((self.measured, self.mass, self.labels))
        for defect in ("count", "component", "open", "duplicate", "missing", "extra"):
            measured, mass, labels = deepcopy(original)
            if defect == "count":
                labels["Board"]["body_count"] = 1
            elif defect == "component":
                mass["occurrences"][0]["component"] = 99
            elif defect == "open":
                measured[1]["closed"] = False
            elif defect == "duplicate":
                mass["occurrences"][0]["bodies"][1]["name"] = "B"
            elif defect == "missing":
                measured.pop()
            else:
                measured.append({**measured[0], "name": "unowned"})
            with self.subTest(defect=defect), self.assertRaises(RuntimeError):
                AssemblyState(measured, mass, labels, object(), 1e-4)

    def test_shared_multi_body_check_records_every_body_without_an_extra_edit(self):
        self._multi_body_state()

        def test_board(model):
            state = model.edit("width", 2)
            for body in state.bodies("Board"):
                body._record("observed_volume", body.volume)

        checks = self.shared(test_board)
        self.observe_shared(checks)
        checks.finish()
        evidence = checks.report["tests"][0]["edits"]
        self.assertEqual(len(evidence), 1)
        self.assertEqual([item["body"] for item in evidence[0]["checks"]],
                         ["B", "Detail"])

    def test_wrong_ownership_or_open_geometry_rejected(self):
        self.mass["occurrences"][0]["component"] = 9
        with self.assertRaisesRegex(RuntimeError, "ownership"):
            self.state()
        self.mass["occurrences"][0]["component"] = 2
        self.measured[0]["closed"] = False
        with self.assertRaisesRegex(RuntimeError, "body invalid"):
            self.state()

    @patch("cad_model_build.model_probe.query")
    def test_local_bore_check_rejects_moved_bore_with_unchanged_volume(self, query):
        expected = [{"axis": "z", "point_mm": [1, 2, 0], "radius_mm": 0.5}]
        query.return_value = {"faces": [{"cylinder": {"axis": [0, 0, 1],
                              "origin": [1, 2, 0], "radius": 0.5}}]}
        self.state().part("Board").require_bores(expected)
        query.return_value["faces"][0]["cylinder"]["origin"][0] = 1.5
        with self.assertRaisesRegex(RuntimeError, "Expected local cylinder axis"):
            self.state().part("Board").require_bores(expected)

    def test_single_body_rejects_missing_extra_or_open_geometry(self):
        self.assertEqual(single_body(self.measured, object(), 1e-4).size, (2, 3, 4))
        for measured in ([], self.measured * 2, [{**self.measured[0], "closed": False}]):
            with self.assertRaisesRegex(RuntimeError, "exactly one closed body"):
                single_body(measured, object(), 1e-4)

    @patch("cad_model_build.model_probe.query")
    def test_single_body_checks_actual_planar_coordinates(self, query):
        body = single_body(self.measured, object(), 1e-4)
        expected = [{"axis": "x", "interval_mm": [-1, 3], "coordinates_mm": [1]}]
        query.return_value = {"faces": [{"plane_normal": [1, 0, 0], "point": [1, 0, 0]}]}
        body.require_planar_faces(expected)
        query.return_value["faces"][0]["point"][0] = 1.5
        with self.assertRaisesRegex(RuntimeError, "Expected internal x face coordinates"):
            body.require_planar_faces(expected)

    @patch("cad_model_build.model_probe._verify_cylindrical_walls")
    def test_single_body_cylinder_contract_uses_observed_body(self, verify):
        backend = object()
        body = single_body(self.measured, backend, 1e-4)
        walls = [{"center_mm": [1, 2], "radius_mm": 0.5,
                  "z_interval_mm": [0, 4], "through": True}]
        body.require_cylindrical_walls(walls)
        verify.assert_called_once_with(backend, self.measured, walls, 1e-4)
        verify.side_effect = RuntimeError("blocked through bore")
        with self.assertRaisesRegex(RuntimeError, "blocked through bore"):
            body.require_cylindrical_walls(walls)

    @patch("cad_model_build.model_probe._parameter_table")
    @patch("cad_model_build.model_probe.query")
    @patch("cad_model_build.model_probe.reset_document")
    def test_fixed_nominal_observation_records_saved_geometry(self, reset, query, table):
        table.return_value = {"user": {}, "all": {}}
        engine = Mock()
        engine.measure.return_value = self.measured
        probe = NativeModelProbe(Path("model.sc"), engine, object(),
                                 {"parameters": {}, "tolerance_mm": 1e-4}, None)
        with patch("cad_model_build.model_probe.asdict", side_effect=lambda row: row):
            state = probe.nominal()
        reset.assert_called_once()
        self.assertEqual([call.args[1] for call in query.call_args_list], ["doc.open"])
        self.assertEqual(state.size, (2, 3, 4))
        self.assertEqual(probe.edits, [])
        self.assertEqual(probe.nominal_observations[0]["geometry"], self.measured)
        self.assertIs(state.observations, probe.nominal_observations[0]["checks"])

    @patch("cad_model_build.model_probe._parameter_table")
    @patch("cad_model_build.model_probe.query")
    @patch("cad_model_build.model_probe.reset_document")
    def test_fixed_nominal_assembly_and_unexpected_parameter(self, reset, query, table):
        table.return_value = {"user": {}, "all": {}}
        query.side_effect = [{}, self.mass, {}]
        engine = Mock()
        engine.measure.return_value = self.measured
        probe = NativeModelProbe(Path("model.sc"), engine, object(),
                                 {"parameters": {}, "tolerance_mm": 1e-4}, self.labels)
        with patch("cad_model_build.model_probe.asdict", side_effect=lambda row: row):
            state = probe.nominal()
        self.assertEqual(state.part("Board").size, (2, 3, 4))
        self.assertEqual(probe.edits, [])
        table.return_value = {"user": {"width": {"value": 2}}, "all": {}}
        with self.assertRaisesRegex(RuntimeError, "Expected user parameters"):
            probe.nominal()
        probe.contract["parameters"] = {"width": {"value": 2}}
        with self.assertRaisesRegex(RuntimeError, "fixed parameter contract"):
            probe.nominal()

    @patch("cad_model_build.model_probe.NativeModelProbe")
    def test_fixed_nominal_runner_retains_named_test_evidence(self, probe_class):
        probe = probe_class.return_value
        probe.edits = []
        probe.nominal_observations = []
        def check(model):
            model.nominal_observations.append({"geometry": self.measured})
        with tempfile.TemporaryDirectory() as tmp:
            evidence = Path(tmp) / "model-checks.json"
            batch = Mock()
            batch.session.return_value = (Mock(), Mock())
            verify_model_checks(saved=Path(tmp) / "model.sc", batch=batch,
                                contract={"parameters": {}, "bodies": [{}]},
                                assembly_before=None, evidence=evidence,
                                tests=[("test_nominal", check)], test_selection="all",
                                verification="full")
            report = json.loads(evidence.read_text())
            self.assertEqual(report["status"], "passed")
            self.assertEqual(report["tests"][0]["edits"], [])
            self.assertEqual(report["tests"][0]["nominal"][0]["geometry"], self.measured)

    @patch("cad_model_build.model_probe._parameter_table")
    @patch("cad_model_build.model_probe.query")
    @patch("cad_model_build.model_probe.reset_document")
    def test_single_body_edit_rejects_missing_native_recompute_or_restore(self, reset, query, table):
        baseline = {"size_mm": {"value": 50, "unit": "mm"}}
        table.return_value = {"user": baseline, "all": baseline}
        query.side_effect = [{}, {"errors": [], "recomputed": 0, "restored": 0}]
        engine = Mock()
        probe = NativeModelProbe(Path("model.sc"), engine, object(),
                                 {"parameters": baseline}, None)
        with self.assertRaisesRegex(RuntimeError, "Native parameter edit failed"):
            probe.edit("size_mm", 60)
        engine.measure.assert_not_called()

    @patch("cad_model_build.model_probe._parameter_table")
    @patch("cad_model_build.model_probe.query")
    @patch("cad_model_build.model_probe.reset_document")
    def test_cumulative_sequence_opens_once_and_retains_changes(self, reset, query, table):
        def rows(a, b):
            values = {"a": {"value": a, "unit": "mm"},
                      "b": {"value": b, "unit": "mm"}}
            return {"user": values, "all": values}
        table.side_effect = [rows(1, 2), rows(3, 2), rows(3, 4)]
        response = {"errors": [], "recomputed": 1, "restored": 0}
        query.side_effect = [{}, response, response]
        engine = Mock()
        engine.measure.return_value = self.measured
        probe = NativeModelProbe(Path("model.sc"), engine, object(),
                                 {"parameters": rows(1, 2)["user"], "tolerance_mm": 1e-4},
                                 None)
        profile = ModelProfile()
        with (profile.activate(),
              patch("cad_model_build.model_probe.asdict", side_effect=lambda row: row),
              patch("cad_model_build.model_probe.perf_counter", side_effect=[10, 10.25, 20, 20.5])):
            states = list(probe.edit_sequence((("a", 3), ("b", 4))))
        phases = profile.report()["phases"]
        self.assertEqual(phases["verify_document_reset_open"]["count"], 1)
        self.assertEqual(phases["parameter_edit"]["count"], 2)
        self.assertEqual(phases["parameter_edit"]["failures"], 0)
        self.assertEqual(len(states), 2)
        reset.assert_called_once()
        self.assertEqual([c.args[1] for c in query.call_args_list],
                         ["doc.open", "parameters.change", "parameters.change"])
        self.assertEqual(probe.edits[1]["parameters"]["user"], rows(3, 4)["user"])
        self.assertEqual(probe.edits[0]["geometry"], self.measured)
        self.assertIs(states[1].observations, probe.edits[1]["checks"])
        self.assertEqual([row["change_elapsed_seconds"] for row in probe.edits], [0.25, 0.5])

    @patch("cad_model_build.model_probe._parameter_table")
    @patch("cad_model_build.model_probe.query")
    @patch("cad_model_build.model_probe.reset_document")
    def test_failed_edit_rpc_is_recorded_in_same_phase(self, reset, query, table):
        baseline = {"size_mm": {"value": 50, "unit": "mm"}}
        table.return_value = {"user": baseline, "all": baseline}
        query.side_effect = [{}, RuntimeError("native connection failed")]
        probe = NativeModelProbe(Path("model.sc"), Mock(), object(),
                                 {"parameters": baseline}, None)
        profile = ModelProfile()
        with profile.activate(), self.assertRaisesRegex(RuntimeError, "native connection failed"):
            probe.edit("size_mm", 60)
        phases = profile.report()["phases"]
        self.assertEqual(phases["verify_document_reset_open"]["count"], 1)
        self.assertEqual(phases["parameter_edit"]["count"], 1)
        self.assertEqual(phases["parameter_edit"]["failures"], 1)

    @patch("cad_model_build.model_probe._verify_presentation")
    @patch("cad_model_build.model_probe._verify_cylindrical_walls")
    def test_native_checks_retain_observed_evidence(self, walls, presentation):
        body = single_body(self.measured, object(), 1e-4)
        walls.return_value = [{"radius_mm": 2}]
        presentation.return_value = {"body": {"material": "MDF"}}
        body.require_cylindrical_walls([])
        body.require_presentation({"material": "MDF"})
        self.assertEqual(body.observations, [
            {"kind": "cylindrical_walls", "body": "B", "observed": [{"radius_mm": 2}]},
            {"kind": "presentation", "body": "B",
             "observed": {"body": {"material": "MDF"}}},
        ])

    def test_model_test_without_native_edit_fails_closed(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / "cbpf" / "model.py"
            (root / "ci.yml").touch()
            source.parent.mkdir()
            (root / "verify").mkdir()
            (root / "verify" / "model.verify.py").write_text("def test_empty(model): pass\n")
            batch = Mock()
            batch.session.return_value = (Mock(), Mock())
            evidence = root / "model-checks.json"
            with self.assertRaisesRegex(RuntimeError, "at least one native edit"):
                verify_model_checks(saved=root / "model.sc",
                                    tests=select_model_tests(runpy.run_path(str(root / "verify/model.verify.py"))),
                                    test_selection="all", verification="full", batch=batch,
                                    contract={"parameters": {}, "bodies": [{}]},
                                    assembly_before=None, evidence=evidence)
            report = json.loads(evidence.read_text())
            self.assertEqual(report["status"], "failed")
            self.assertEqual(report["tests"][0]["error"]["type"], "RuntimeError")
            self.assertIn("at least one native edit", report["tests"][0]["error"]["message"])

    @patch("cad_model_build.model_probe._verify_cylindrical_walls")
    @patch("cad_model_build.model_probe.query")
    def test_exact_hole_inventory_shares_face_query_and_rejects_extra_hole(self, query, verify):
        body = single_body(self.measured, object(), 1e-4)
        faces = [{"cylinder": {"radius": 1, "origin": [1, 2, 0]}}]
        query.return_value = {"faces": faces}
        verify.return_value = []
        holes = {"radius_mm": 1, "centers": [[1, 2]]}
        body.require_cylindrical_walls([], holes=holes)
        query.assert_called_once_with(body.backend, "model.faces", {"body": "B"})
        verify.assert_called_once_with(body.backend, self.measured, [], 1e-4, faces=faces)
        self.assertEqual(body.observations[0]["observed"], [[1, 2]])
        faces.append({"cylinder": {"radius": 1, "origin": [2, 2, 0]}})
        with self.assertRaisesRegex(RuntimeError, "Expected bore centers"):
            body.require_cylindrical_walls([], holes=holes)

    @patch("cad_model_build.model_probe._verify_cylindrical_walls")
    @patch("cad_model_build.model_probe.query")
    def test_countersinks_share_native_faces_and_reject_wrong_signed_axis(self, query, verify):
        body = single_body(self.measured, object(), 1e-4)
        faces = [{"cone": {"apex": [1, 2, 0], "axis": [0, 0, 1],
                          "half_angle_deg": 45}, "area": 10}]
        query.return_value = {"faces": faces}
        verify.return_value = []
        cones = [{"apex_mm": [1, 2, 0], "axis": [0, 0, 1],
                  "half_angle_deg": 45, "area_mm2": 10}]
        body.require_cylindrical_walls([], cones=cones)
        query.assert_called_once_with(body.backend, "model.faces", {"body": "B"})
        verify.assert_called_once_with(body.backend, self.measured, [], 1e-4, faces=faces)
        self.assertEqual(body.observations[0]["kind"], "conical_faces")
        faces[0]["cone"]["axis"] = [0, 0, -1]
        with self.assertRaisesRegex(RuntimeError, "Expected conical surface"):
            body.require_cylindrical_walls([], cones=cones)

    @patch("cad_model_build.model_probe._verify_appearance")
    def test_appearance_only_records_actual_color_and_propagates_mismatch(self, verify):
        body = single_body(self.measured, object(), 1e-4)
        verify.return_value = {"color": "#FFD21A"}
        expected = {"color": "#FFD21A"}
        body.require_appearance(expected)
        verify.assert_called_once_with(body.backend, self.measured, expected)
        self.assertEqual(body.observations[0]["observed"], expected)
        verify.side_effect = RuntimeError("Native appearance mismatch")
        with self.assertRaisesRegex(RuntimeError, "Native appearance mismatch"):
            body.require_appearance(expected)

    @patch("cad_model_build.model_probe._parameter_table")
    @patch("cad_model_build.model_probe.query")
    @patch("cad_model_build.model_probe.reset_document")
    def test_atomic_edit_and_restore_are_single_transactions(self, reset, query, table):
        def rows(a, b):
            values = {"a": {"value": a, "unit": "mm"},
                      "b": {"value": b, "unit": "mm"}}
            return {"user": values, "all": values}
        table.side_effect = [rows(1, 2), rows(3, 4), rows(1, 2)]
        query.side_effect = [{}, {"errors": [], "recomputed": 2, "restored": 0},
                             {"errors": [], "recomputed": 0, "restored": 2}]
        engine = Mock()
        engine.measure.return_value = self.measured
        probe = NativeModelProbe(Path("model.sc"), engine, object(),
                                 {"parameters": rows(1, 2)["user"], "tolerance_mm": 1e-4},
                                 None)
        with patch("cad_model_build.model_probe.asdict", side_effect=lambda row: row):
            states = list(probe.edit_sequence(({"a": 3, "b": 4}, {"a": 1, "b": 2})))
        self.assertEqual(len(states), 2)
        reset.assert_called_once()
        self.assertEqual([c.args[2] for c in query.call_args_list[1:]],
                         [{"changes": {"a": 3, "b": 4}}, {"changes": {"a": 1, "b": 2}}])
        self.assertEqual(probe.edits[1]["changes"], {"a": 1, "b": 2})
        self.assertEqual(probe.edits[1]["parameters"]["user"], rows(1, 2)["user"])

    @patch("cad_model_build.model_probe._parameter_table")
    @patch("cad_model_build.model_probe.query")
    @patch("cad_model_build.model_probe.reset_document")
    def test_atomic_edit_rejects_empty_unknown_and_noop_maps(self, reset, query, table):
        baseline = {"a": {"value": 1, "unit": "mm"}}
        table.return_value = {"user": baseline, "all": baseline}
        for change in ({}, {"missing": 2}, {"a": 1}):
            query.reset_mock()
            probe = NativeModelProbe(Path("model.sc"), Mock(), object(),
                                     {"parameters": baseline}, None)
            with self.assertRaises(RuntimeError):
                list(probe.edit_sequence((change,)))
            self.assertEqual([c.args[1] for c in query.call_args_list], ["doc.open"])
