"""Native observation adapter for explicit model-owned development tests."""
from dataclasses import asdict, dataclass, field
import json
from pathlib import Path
from time import perf_counter

from .assembly_verification import verify_local_cylinder_axes
from .parameter_verification import (
    _edit_request,
    _parameter_table,
    _verify_cylindrical_walls,
    _verify_edit_result,
    _verify_presentation,
    _verify_appearance,
    verify_conical_faces,
    verify_hole_centers,
    verify_planar_faces,
    verify_table,
)
from .performance import phase
from .snapshot_batch import query, reset_document


@dataclass
class Body:
    body: dict
    backend: object
    tolerance: float
    observations: list = field(default_factory=list, kw_only=True)

    @property
    def minimum(self):
        return self.body["minimum"]

    @property
    def maximum(self):
        return self.body["maximum"]

    @property
    def size(self):
        return tuple(b - a for a, b in zip(self.minimum, self.maximum, strict=True))

    @property
    def volume(self):
        return self.body["volume_mm3"]

    def require_planar_faces(self, expected):
        faces = query(self.backend, "model.faces", {"body": self.body["name"]})["faces"]
        observed = verify_planar_faces(faces, expected, self.tolerance)
        self._record("planar_faces", observed)

    def require_cylindrical_walls(self, expected, *, holes=None, cones=None):
        """Check cylindrical walls, clear bore axes and optional countersinks."""
        if holes is None and cones is None:
            observed = _verify_cylindrical_walls(
                self.backend, [self.body], expected, self.tolerance)
        else:
            faces = query(self.backend, "model.faces", {"body": self.body["name"]})["faces"]
            if holes is not None:
                self._record("hole_centers", verify_hole_centers(faces, holes, self.tolerance))
            observed = _verify_cylindrical_walls(
                self.backend, [self.body], expected, self.tolerance, faces=faces)
            if cones is not None:
                self._record("conical_faces", verify_conical_faces(faces, cones, self.tolerance))
        self._record("cylindrical_walls", observed)

    def require_presentation(self, expected):
        observed = _verify_presentation(self.backend, [self.body], expected)
        self._record("presentation", observed)

    def require_appearance(self, expected):
        observed = _verify_appearance(self.backend, [self.body], expected)
        self._record("appearance", observed)

    def _record(self, kind, observed):
        self.observations.append({"kind": kind, "body": self.body["name"],
                                  "observed": observed})


@dataclass
class Part(Body):
    placement: dict
    _observed_faces: list | None = field(default=None, kw_only=True, repr=False)

    @property
    def origin(self):
        return self.placement["frame"]["origin"]

    @property
    def component(self):
        return self.placement["component"]

    def require_bores(self, expected):
        # Shared edit checks can consume the raw observation of this exact physical body.
        faces = self._observed_faces
        if faces is None:
            faces = query(self.backend, "model.faces", {"body": self.body["name"]})["faces"]
        observed = verify_local_cylinder_axes(
            faces, self.placement["frame"], expected, self.tolerance)
        self._record("local_cylinder_axes", observed)


def single_body(measured, backend, tolerance):
    if len(measured) != 1 or not measured[0]["closed"]:
        raise RuntimeError("Focused single-body geometry must contain exactly one closed body")
    return Body(measured[0], backend, tolerance)


class AssemblyState:
    """Resolve labels from the independently checked baseline to native paths."""

    def __init__(self, measured, mass, labels, backend, tolerance, *, face_observations=None):
        by_name = {b["name"]: b for b in measured}
        rows = [r for r in mass["occurrences"] if r["bodies"]]
        by_path = {tuple(r["path"]): r for r in rows}
        if (len(by_name) != len(measured) or len(by_path) != len(rows)
                or len(labels) != len(rows)
                or set(by_path) != {tuple(v["path"]) for v in labels.values()}):
            raise RuntimeError("Focused native placement inventory changed")
        self.placements = {}
        used = set()
        for label, identity in labels.items():
            row = by_path[tuple(identity["path"])]
            if (row["component"] != identity["component"]
                    or len(row["bodies"]) != identity.get("body_count", 1)):
                raise RuntimeError(f"Focused native ownership changed: {label}")
            bodies = []
            for item in row["bodies"]:
                name = item["name"]
                if name in used or name not in by_name or not by_name[name]["closed"]:
                    raise RuntimeError(f"Focused native body invalid: {label}")
                used.add(name)
                bodies.append(Part(by_name[name], backend, tolerance, row,
                                  _observed_faces=(face_observations or {}).get(name)))
            self.placements[label] = tuple(bodies)
        if used != set(by_name):
            raise RuntimeError("Focused native placement inventory changed")
        # Preserve the existing single-body convenience without fabricating a
        # combined solid for a placement that owns several distinct bodies.
        self.parts = {label: bodies[0] for label, bodies in self.placements.items()
                      if len(bodies) == 1}

    def part(self, label):
        bodies = self.placements[label]
        if len(bodies) != 1:
            raise RuntimeError(f"Placement {label} has {len(bodies)} bodies; use bodies(label)")
        return bodies[0]

    def bodies(self, label):
        """Actual physical bodies of a labelled occurrence, in native order."""
        return self.placements[label]

    def set_observations(self, observations):
        for bodies in self.placements.values():
            for body in bodies:
                body.observations = observations


class NativeModelProbe:
    def __init__(self, saved, engine, backend, contract, labels):
        self.saved, self.engine, self.backend = saved, engine, backend
        self.contract, self.labels = contract, labels
        self.edits = []
        self.nominal_observations = []

    def nominal(self):
        """Observe the reopened saved geometry of an explicitly fixed product."""
        if self.contract.get("parameters") != {}:
            raise RuntimeError("Nominal model checks require a fixed parameter contract")
        with phase("verify_document_reset_open"):
            reset_document(self.engine, self.backend)
            query(self.backend, "doc.open", {"path": str(self.saved.resolve())})
        table = _parameter_table(self.backend)
        verify_table(table, {}, self.contract.get("forbidden_parameters", []))
        measured = [asdict(body) for body in self.engine.measure()]
        observation = {"parameters": table, "geometry": measured,
                       "body_count": len(measured), "checks": []}
        if self.labels is None:
            state = single_body(measured, self.backend, self.contract["tolerance_mm"])
            state.observations = observation["checks"]
        else:
            mass = query(self.backend, "assembly.mass_properties", {"every_placement": True})
            state = AssemblyState(measured, mass, self.labels, self.backend,
                                  self.contract["tolerance_mm"])
            state.set_observations(observation["checks"])
        self.nominal_observations.append(observation)
        return state

    def edit(self, name, value):
        """One independent native edit, starting from the saved baseline."""
        return next(self.edit_sequence(((name, value),)))

    def edit_sequence(self, changes):
        """Yield cumulative states after one native transaction per tuple or change map."""
        expected = {name: dict(row) for name, row in self.contract["parameters"].items()}
        forbidden = self.contract.get("forbidden_parameters", [])
        with phase("verify_document_reset_open"):
            reset_document(self.engine, self.backend)
            query(self.backend, "doc.open", {"path": str(self.saved.resolve())})
        verify_table(_parameter_table(self.backend), expected, forbidden)
        for change in changes:
            if isinstance(change, dict):
                authored = {"changes": dict(change)}
                identity = authored
            else:
                name, value = change
                authored = {"name": name, "value": value}
                identity = {"parameter": name, "value": value}
            request, values = _edit_request(authored, expected)
            if not any(expected[name]["value"] != value for name, value in values.items()):
                raise RuntimeError(f"Focused test requires a changed native parameter: {values}")
            started = perf_counter()
            with phase("parameter_edit"):
                response = query(self.backend, "parameters.change", request)
            edit = {**identity, "native_response": response, "checks": [],
                    "change_elapsed_seconds": perf_counter() - started}
            self.edits.append(edit)
            if self.labels is None:
                _verify_edit_result(response, values, expected)
            elif response["errors"]:
                raise RuntimeError(f"Focused native edit failed: {response}")
            for name, value in values.items():
                expected[name]["value"] = value
            table = _parameter_table(self.backend)
            edit["parameters"] = table
            verify_table(table, expected, forbidden)
            measured = [asdict(b) for b in self.engine.measure()]
            edit["geometry"] = measured
            edit["body_count"] = len(measured)
            if self.labels is None:
                state = single_body(measured, self.backend, self.contract["tolerance_mm"])
                state.observations = edit["checks"]
            else:
                mass = query(self.backend, "assembly.mass_properties", {"every_placement": True})
                state = AssemblyState(measured, mass, self.labels, self.backend,
                                      self.contract["tolerance_mm"])
                state.set_observations(edit["checks"])
            yield state


def select_model_tests(namespace: dict, *, regression: bool = False,
                       model_tests: dict | None = None) -> list:
    """Select the configured tests; without configuration run every test."""
    tests = {name: fn for name, fn in sorted(namespace.items())
             if name.startswith("test_") and callable(fn)}
    if not tests:
        raise RuntimeError("No focused model tests")
    if model_tests is None:
        return list(tests.items())
    if set(model_tests) != {"model", "regression"}:
        raise RuntimeError("Model test groups require model and regression")
    for group, names in model_tests.items():
        if (not isinstance(names, (list, tuple)) or not names
                or not all(isinstance(name, str) for name in names)
                or len(set(names)) != len(names)):
            raise RuntimeError(f"Invalid or duplicate test names in {group}")
        unknown = set(names) - set(tests)
        if unknown:
            raise RuntimeError(f"Unknown tests in {group}: {sorted(unknown)}")
    missing = set(tests) - set(model_tests["model"])
    if missing:
        raise RuntimeError(f"Model test group is missing tests: {sorted(missing)}")
    if not set(model_tests["regression"]) <= set(model_tests["model"]):
        raise RuntimeError("Regression tests must belong to the model test group")
    group = "regression" if regression else "model"
    return [(name, tests[name]) for name in model_tests[group]]

def verify_model_checks(*, saved: Path, batch, contract: dict,
                        assembly_before: dict | None, evidence: Path,
                        tests: list, test_selection: str, verification: str):
    """Run the already selected tests against the saved native model."""
    if not tests or "parameters" not in contract:
        raise RuntimeError("Model verification needs selected tests and native parameters")
    labels = None
    if "assembly" in contract:
        if not assembly_before or not assembly_before.get("placement_labels"):
            raise RuntimeError("Focused assembly verification needs labelled placements")
        labels = assembly_before["placement_labels"]
    elif len(contract["bodies"]) != 1:
        raise RuntimeError("Focused non-assembly verification needs one body")
    engine, backend = batch.session("verify")
    probe = NativeModelProbe(saved, engine, backend, contract,
                             labels)
    report = {"profile": verification, "model_checks_execution": "independent",
              "status": "failed", "tests": []}
    report["test_selection"] = test_selection
    report["selected_tests"] = [name for name, _ in tests]
    try:
        for name, test in tests:
            start = len(probe.edits)
            nominal_start = len(probe.nominal_observations)
            row = {"name": name, "status": "failed"}
            report["tests"].append(row)
            try:
                test(probe)
                if (len(probe.edits) == start
                        and len(probe.nominal_observations) == nominal_start):
                    raise RuntimeError("Each focused test must make at least one native edit or nominal observation")
                row["status"] = "passed"
            except Exception as exc:
                row["error"] = {"type": type(exc).__name__, "message": str(exc)}
                raise
            finally:
                row["edits"] = probe.edits[start:]
                if len(probe.nominal_observations) > nominal_start:
                    row["nominal"] = probe.nominal_observations[nominal_start:]
        report["status"] = "passed"
    finally:
        evidence.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
        for row in report["tests"]:
            print(f"  {row['name']}: {row['status']} ({len(row['edits'])} edits, "
                  f"{len(row.get('nominal', []))} nominal observations)", flush=True)
            if "error" in row:
                print(f"    {row['error']['type']}: {row['error']['message']}", flush=True)
        print(f"Model verification: {report['status']} (details: {evidence.name})", flush=True)


class _ObservedEditProbe:
    """The same model assertion, using the current independently verified edit."""
    def __init__(self, key, state):
        self.key, self.state, self.used = key, state, False

    def edit(self, name, value):
        if self.used or (name, value) != self.key:
            raise RuntimeError("Shared assembly check must consume its declared edit exactly once")
        self.used = True
        return self.state


class SharedAssemblyEditChecks:
    """Run named model assertions on existing native assembly edit states."""
    def __init__(self, tests, mapping, contract, labels, evidence, *, verification):
        self.labels, self.evidence = labels, evidence
        self.tolerance = contract["tolerance_mm"]
        tests = dict(tests)
        if not isinstance(mapping, dict) or not tests or set(mapping) != set(tests):
            raise RuntimeError("Shared assembly edits must identify every model test")
        legacy = contract.get("edits", [contract["edit"]] if "edit" in contract else [])
        self.by_edit = {}
        for name, pair in mapping.items():
            if (not isinstance(pair, (tuple, list)) or len(pair) != 2
                    or not isinstance(pair[0], str) or type(pair[1]) not in (int, float)):
                raise RuntimeError("Shared assembly check requires an exact single parameter edit")
            key = tuple(pair)
            matches = [e for e in legacy if "changes" not in e
                       and (e.get("name"), e.get("value")) == key]
            if len(matches) != 1 or key in self.by_edit:
                raise RuntimeError("Shared assembly check must match one unique legacy edit")
            self.by_edit[key] = (name, tests[name])
        self.seen = set()
        self.report = {"profile": verification, "model_checks_execution": "shared-assembly-edits",
                       "status": "failed", "tests": [],
                       "test_selection": "all", "selected_tests": list(tests)}

    def observe(self, values, response, table, measured, assembly, backend, index,
                *, face_observations=None):
        if len(values) != 1:
            return
        key = next(iter(values.items()))
        if key not in self.by_edit:
            return
        if key in self.seen:
            raise RuntimeError("Shared assembly edit was observed twice")
        name, test = self.by_edit[key]
        edit = {"parameter": key[0], "value": key[1], "native_response": response,
                "parameters": table, "geometry": measured, "body_count": len(measured),
                "checks": [], "parameter_evidence": "parameter-verification.json",
                "edit_index": index}
        row = {"name": name, "status": "failed", "edits": [edit]}
        self.report["tests"].append(row)
        try:
            state = AssemblyState(measured, assembly["mass"], self.labels, backend, self.tolerance,
                                  face_observations=face_observations)
            state.set_observations(edit["checks"])
            probe = _ObservedEditProbe(key, state)
            test(probe)
            if not probe.used:
                raise RuntimeError("Shared assembly check did not consume its declared edit")
            self.seen.add(key)
            row["status"] = "passed"
        except Exception as exc:
            row["error"] = {"type": type(exc).__name__, "message": str(exc)}
            raise

    def finish(self):
        if self.seen != set(self.by_edit):
            raise RuntimeError("Not every shared assembly check was executed")
        self.report["status"] = "passed"

    def write(self):
        self.evidence.write_text(json.dumps(self.report, indent=2) + "\n", encoding="utf-8")
