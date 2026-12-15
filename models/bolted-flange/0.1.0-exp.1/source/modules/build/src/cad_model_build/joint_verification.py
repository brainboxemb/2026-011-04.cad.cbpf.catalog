"""Model-owned native revolute design and motion expectations."""
from __future__ import annotations

import json
import math
from dataclasses import asdict
from tempfile import TemporaryDirectory
from pathlib import Path

from .measurements import verify_measurements
from .snapshot_batch import query, reset_document


def _near(a, b, tol=1e-7):
    return (type(a) in (int, float) and type(b) in (int, float)
            and math.isfinite(a) and math.isfinite(b)
            and math.isclose(a, b, rel_tol=0, abs_tol=tol))


def _vector(actual, expected, tolerance=1e-7):
    return (isinstance(actual, (tuple, list)) and isinstance(expected, (tuple, list))
            and len(actual) == len(expected)
            and all(_near(a, b, tolerance) for a, b in zip(actual, expected, strict=True)))


def _matrix(actual, expected):
    return (len(actual) == len(expected) == 4
            and all(len(a) == len(b) == 4 and _vector(a, b)
                    for a, b in zip(actual, expected, strict=True)))


def _validate(motion):
    limits = motion["limits_deg"]
    states = motion["states"]
    initial = motion["initial"]
    index = motion["reopen_after"]
    if (motion["kind"] != "revolute" or not isinstance(motion["name"], str)
            or not motion["name"] or not isinstance(limits, list)
            or len(limits) != 2 or not all(_near(v, v) for v in limits)
            or limits[0] >= limits[1] or not isinstance(states, list)
            or type(index) is not int or not 0 <= index < len(states)-1):
        raise RuntimeError("Invalid native joint motion expectation")
    if (not _near(initial["requested_deg"], initial["value_deg"])
            or not limits[0] <= initial["value_deg"] <= limits[1]
            or not _near(states[-1]["value_deg"], initial["value_deg"])
            or _near(states[index]["value_deg"], initial["value_deg"])):
        raise RuntimeError("Joint motion must reopen a changed pose and restore initial pose")
    for state in [initial, *states]:
        requested, expected = state["requested_deg"], state["value_deg"]
        if (not _near(requested, requested)
                or not _near(expected, max(limits[0], min(limits[1], requested)))
                or len(state["bodies"]) != 2
                or not _matrix(state["fixed_transform"], initial["fixed_transform"])):
            raise RuntimeError("Invalid independent joint state expectation")
    if not _matrix(states[-1]["moving_transform"], initial["moving_transform"]):
        raise RuntimeError("Joint restore expectation must preserve the initial pose")


def observe_joint(backend, measured, contract, state, *, identity=None):
    """Check actual native motion, ownership, independent transforms and bodies."""
    motion = contract["joint_motion"]
    joints = query(backend, "joint.inspect", {})["joints"]
    if len(joints) != 1:
        raise RuntimeError("Expected one native joint")
    joint = joints[0]
    if (joint["name"] != motion["name"] or joint["type"] != motion["kind"]
            or joint["flip"] or joint.get("suppressed", False)
            or joint["errors"] or joint["conflicts"] or joint["dofs"] != ["angle"]
            or len(joint["values"]) != 1):
        raise RuntimeError("Native revolute joint contract mismatch")
    value = joint["values"][0]
    if (value["unit"] != "deg" or not _near(value["value"], state["value_deg"])
            or not _vector(value["limits"], motion["limits_deg"])):
        raise RuntimeError("Native joint angle or limits mismatch")
    a, b = joint["a"], joint["b"]
    if (not a["resolves"] or not b["resolves"] or a["occurrence"] == b["occurrence"]
            or a["component"] == b["component"]):
        raise RuntimeError("Native joint requires two independent resolved components")
    for side in (a, b):
        snap = side["snap"]
        # SolidCraft 0.57 joint.create with an explicit world point and axes
        # saves a local Snap::Point, not the CBPF AnchorFrame's IR spelling.
        if (snap["type"] != "point"
                or not _vector(snap.get("point"), motion["local_frame"]["origin"])
                or any(not _vector(snap.get(k), motion["local_frame"][k])
                       for k in ("z", "x"))):
            raise RuntimeError(f"Native joint source snap mismatch: {snap}")
    if not _vector(a["frame"]["origin"], b["frame"]["origin"]):
        raise RuntimeError("Native joint axis origins do not coincide")
    if not _vector(a["frame"]["z"], [-v for v in b["frame"]["z"]]):
        raise RuntimeError("Native joint axes do not mate")
    tree = query(backend, "component.list", {})
    occurrences = {}
    for component in tree["components"]:
        if component["id"] == 0:
            if component["bodies"]:
                raise RuntimeError("Unexpected root joint body")
            continue
        if len(component["bodies"]) != 1:
            raise RuntimeError("Expected one solid per joint component")
        for occurrence in component.get("occurrences", []):
            if occurrence["id"] in occurrences:
                raise RuntimeError("Duplicate native joint occurrence")
            occurrences[occurrence["id"]] = (component["id"], occurrence)
    if set(occurrences) != {a["occurrence"], b["occurrence"]}:
        raise RuntimeError("Unexpected joint occurrence inventory")
    fixed_component, fixed = occurrences[a["occurrence"]]
    moving_component, moving = occurrences[b["occurrence"]]
    if (fixed_component != a["component"] or moving_component != b["component"]
            or not fixed["grounded"] or moving["grounded"]
            or not _matrix(fixed["transform"], state["fixed_transform"])
            or not _matrix(moving["transform"], state["moving_transform"])):
        raise RuntimeError("Native joint pose, ownership or grounding mismatch")
    current_identity = [joint["id"], a["occurrence"], b["occurrence"],
                        fixed_component, moving_component]
    if identity is not None and current_identity != identity:
        raise RuntimeError("Native joint identity changed")
    verify_measurements(measured, {**contract, "bodies": state["bodies"]})
    return {"identity": current_identity, "joint": joint,
            "fixed": fixed, "moving": moving, "geometry": measured}


def verify_current_joint(backend, measured, contract):
    _validate(contract["joint_motion"])
    return observe_joint(backend, measured, contract, contract["joint_motion"]["initial"])


def drive_joint(backend, joint_id, state):
    response = query(backend, "joint.drive", {"joint": joint_id,
                                             "value": state["requested_deg"]})
    if (response["joint"] != joint_id or response["errors"] or response["conflicts"]
            or response["stopped_by_contact"] is not None or response["stopped_by_loop"] is not None
            or len(response["values"]) != 1
            or not _near(response["values"][0]["value"], state["value_deg"])):
        raise RuntimeError("Native joint drive failed")
    if not _near(state["requested_deg"], state["value_deg"]):
        held = response["held"]
        if (len(held) != 1 or not response["warnings"]
                or not _near(held[0]["requested"], state["requested_deg"])
                or not _near(held[0]["value"], state["value_deg"])):
            raise RuntimeError("Native joint limit was not explicitly held")
    return response


def verify_saved_joint(*, saved, batch, contract, baseline, evidence):
    """Drive only the model-owned design states in an isolated saved document."""
    motion = contract["joint_motion"]
    _validate(motion)
    engine, backend = batch.session("verify")
    identity = baseline["identity"]
    report = {"status": "failed", "identity": identity, "states": []}

    def open_saved(path):
        reset_document(engine, backend)
        query(backend, "doc.open", {"path": str(path.resolve())})

    def observe(state):
        return observe_joint(backend, [asdict(b) for b in engine.measure()],
                             contract, state, identity=identity)

    try:
        open_saved(saved)
        report["initial_reopened"] = observe(motion["initial"])
        with TemporaryDirectory(prefix="joint-motion-", dir=batch.workspace) as tmp:
            for index, state in enumerate(motion["states"]):
                row = {"requested_deg": state["requested_deg"],
                       "value_deg": state["value_deg"], "status": "failed"}
                report["states"].append(row)
                row["drive"] = drive_joint(backend, identity[0], state)
                row["observation"] = observe(state)
                if index == motion["reopen_after"]:
                    target = Path(tmp) / "joint-motion.sc"
                    engine.save(target)
                    open_saved(target)
                    row["reopened"] = observe(state)
                row["status"] = "passed"
        report["status"] = "passed"
    finally:
        evidence.write_text(json.dumps(report, indent=2, default=str) + "\n", encoding="utf-8")
