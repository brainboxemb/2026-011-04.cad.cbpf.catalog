"""Diagnostic only: test whether linked STEP occurrences admit definition reuse.

The audit itself does not authorize reuse; the caller must explicitly opt in,
check the comparison result and retain independently matched world bodies.
"""
from collections import defaultdict
from math import isfinite, isclose

AXES = ("x", "y", "z")
ROT_TOL = 1e-8
POS_TOL_MM = 1e-7


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def _rigid(frame):
    vectors = [frame[k] for k in ("origin", *AXES)]
    if any(len(v) != 3 or not all(isfinite(x) for x in v) for v in vectors):
        return False
    x, y, z = vectors[1:]
    cross = [x[1] * y[2] - x[2] * y[1],
             x[2] * y[0] - x[0] * y[2],
             x[0] * y[1] - x[1] * y[0]]
    return (all(isclose(dot(a, b), int(i == j), rel_tol=0, abs_tol=ROT_TOL)
                for i, a in enumerate((x, y, z))
                for j, b in enumerate((x, y, z)))
            and all(isclose(a, b, rel_tol=0, abs_tol=ROT_TOL)
                    for a, b in zip(cross, z, strict=True)))


def relative_frame(candidate, reference):
    """Express the candidate definition frame in reference-local coordinates."""
    if not _rigid(candidate) or not _rigid(reference):
        raise ValueError("Both observed frames must be proper rigid transforms")
    delta = [c - r for c, r in zip(candidate["origin"], reference["origin"], strict=True)]
    return {"origin": [dot(reference[a], delta) for a in AXES],
            "rotation": [[dot(reference[a], candidate[b]) for b in AXES] for a in AXES]}


def audit_occurrences(pairs, tree, mass):
    """Prove linked identity and constant relative transforms; retain all pairs."""
    definitions = {d["id"]: d for d in tree["components"]}
    rows = [o for o in mass["occurrences"] if o["bodies"]]
    if len({tuple(o["path"]) for o in rows}) != len(rows):
        raise ValueError("Duplicate physical occurrence paths")
    by_body = {}
    for row in rows:
        definition = definitions[row["component"]]
        if (len(row["bodies"]) != 1 or len(definition["bodies"]) != 1
                or row.get("open_bodies_skipped", 0) or not row["bodies"][0]["closed"]):
            raise ValueError("Diagnostic requires one directly owned closed body per occurrence")
        name = row["bodies"][0]["name"]
        if name in by_body:
            raise ValueError("Ambiguous native body identity")
        by_body[name] = row
    names = [name for pair in pairs for name in pair]
    if len(set(names)) != len(names) or set(names) != set(by_body):
        raise ValueError("Native occurrence inventory differs from matched world bodies")
    groups = defaultdict(list)
    candidate_to_ref, ref_to_candidate = defaultdict(set), defaultdict(set)
    for candidate_name, reference_name in pairs:
        candidate, reference = by_body[candidate_name], by_body[reference_name]
        c, r = candidate["component"], reference["component"]
        candidate_to_ref[c].add(r)
        ref_to_candidate[r].add(c)
        groups[c, r].append({
            "candidate": candidate_name, "reference": reference_name,
            "candidate_path": candidate["path"], "reference_path": reference["path"],
            "candidate_frame": candidate["frame"], "reference_frame": reference["frame"],
            "relative": relative_frame(candidate["frame"], reference["frame"]),
        })
    result = []
    for (c, r), members in groups.items():
        first = members[0]["relative"]
        position_error = max(abs(a - b) for m in members
                             for a, b in zip(m["relative"]["origin"], first["origin"], strict=True))
        rotation_error = max(abs(a - b) for m in members
                             for u, v in zip(m["relative"]["rotation"], first["rotation"], strict=True)
                             for a, b in zip(u, v, strict=True))
        one_to_one = len(candidate_to_ref[c]) == len(ref_to_candidate[r]) == 1
        result.append({"candidate_definition": c, "reference_definition": r,
                       "candidate_name": definitions[c]["name"],
                       "reference_name": definitions[r]["name"],
                       "member_count": len(members), "members": members,
                       "max_position_delta_mm": position_error,
                       "max_rotation_delta": rotation_error,
                       "one_to_one": one_to_one,
                       "constant_relative_frame": position_error <= POS_TOL_MM
                                                  and rotation_error <= ROT_TOL,
                       "eligible_for_review": one_to_one and position_error <= POS_TOL_MM
                                              and rotation_error <= ROT_TOL})
    return {"status": "observed", "physical_pairs": len(pairs),
            "candidate_definitions": len(candidate_to_ref),
            "reference_definitions": len(ref_to_candidate),
            "definition_pairs": len(result),
            "groups": result,
            "all_groups_eligible_for_review": all(g["eligible_for_review"] for g in result)}
