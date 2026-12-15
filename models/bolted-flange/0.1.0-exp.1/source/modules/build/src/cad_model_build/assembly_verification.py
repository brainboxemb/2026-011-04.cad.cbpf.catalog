"""Model-owned native assembly expectations; no product-specific CI hooks."""
from collections import Counter
from math import isclose, isfinite

from .snapshot_batch import query
from .cylindrical_verification import _verify_cylindrical_walls


def _near(a, b, tolerance):
    return isclose(a, b, rel_tol=0, abs_tol=tolerance)


def _frame_matches(actual, wanted, tolerance):
    return all(
        len(actual[key]) == len(wanted[key]) == 3
        and all(_near(a, b, tolerance if key == "origin" else 1e-8)
                for a, b in zip(actual[key], wanted[key], strict=True))
        for key in ("origin", "x", "y", "z")
    )


def verify_assembly(measured, tree, mass, interference, contract, *, tolerance_mm, tolerance_mm3):
    """Check independent world poses, body ownership, linked identity and contacts."""
    definitions = {c["id"]: c for c in tree["components"]}
    rows = [o for o in mass["occurrences"] if o["bodies"]]
    wanted = contract["placements"]
    if len(rows) != len(wanted):
        raise RuntimeError("Unexpected physical assembly placement count")
    if any(o.get("open_bodies_skipped", 0) or not all(b["closed"] for b in o["bodies"])
           for o in rows):
        raise RuntimeError("Expected closed bodies per physical placement")
    measured_by_name = {b["name"]: b for b in measured}
    if (len(measured_by_name) != len(measured)
            or Counter(b["name"] for b in measured) !=
            Counter(b["name"] for o in rows for b in o["bodies"])):
        raise RuntimeError("Measured bodies differ from assembly placement inventory")
    active = {o["component"] for o in rows}
    owned = {c["id"] for c in definitions.values() if c["bodies"]}
    if active != owned or any(len(definitions[o["component"]]["bodies"]) != len(o["bodies"])
                              for o in rows):
        raise RuntimeError("Unexpected direct body ownership in assembly")
    expected_names = {}
    for p in wanted:
        key = p.get("definition_key", p["definition"])
        if expected_names.setdefault(key, p["definition"]) != p["definition"]:
            raise RuntimeError("One definition key names different component types")
    if Counter(definitions[i]["name"] for i in active) != Counter(expected_names.values()):
        raise RuntimeError("Unexpected shared component definitions")
    remaining = list(rows)
    matched = []
    group_ids = {}
    labeled_paths = {}
    for p in wanted:
        matches = [o for o in remaining
                   if definitions[o["component"]]["name"] == p["definition"]
                   and ("parent_definition" not in p or definitions.get(
                       definitions[o["component"]].get("parent"), {}).get("name") == p["parent_definition"])
                   and _frame_matches(o["frame"], p["frame"], tolerance_mm)
                   and _match_bodies(o, p, measured_by_name, tolerance_mm, tolerance_mm3) is not None]
        if len(matches) != 1:
            raise RuntimeError(f"Expected one native placement for {p}, got {len(matches)}")
        row = matches[0]
        key = p.get("definition_key", p["definition"])
        if group_ids.setdefault(key, row["component"]) != row["component"]:
            raise RuntimeError(f"Expected linked placements for definition {key}")
        if "label" in p:
            if p["label"] in labeled_paths:
                raise RuntimeError("Duplicate expected placement label")
            labeled_paths[p["label"]] = tuple(row["path"])
        if p.get("no_children", False) and definitions[row["component"]].get("children"):
            raise RuntimeError("Unexpected child components in multi-body definition")
        pairs = _match_bodies(row, p, measured_by_name, tolerance_mm, tolerance_mm3)
        assert pairs is not None
        for expected, body in pairs:
            if "material" in expected:
                density = expected["density_g_cm3"]
                if (body["material"] != expected["material"]
                        or not _near(body["density_g_cm3"], density, 1e-9)
                        or not _near(body["mass_kg"], body["volume_mm3"] * density / 1e6, 1e-9)):
                    raise RuntimeError(f"Native assembly material mismatch: {body}")
            matched.append((expected, body))
        remaining.remove(row)
    if len(set(group_ids.values())) != len(group_ids):
        raise RuntimeError("Distinct expected definitions share one native component")
    if (interference["unchecked"] or interference["budget_exceeded"]
            or interference.get("truncated", False) or interference["checked"] != len(measured)):
        raise RuntimeError("Incomplete native interference check")
    contacts = list(interference["interferences"])
    for allowed in contract["contacts"]:
        if "placements" in allowed:
            pair = sorted(labeled_paths[label] for label in allowed["placements"])
            if len(pair) != 2 or pair[0] == pair[1]:
                raise RuntimeError("Contact requires two distinct physical placements")
            matches = [c for c in contacts if sorted(
                (tuple(c["a_part"]["path_ids"]), tuple(c["b_part"]["path_ids"]))) == pair
                and _near(c["volume_mm3"], allowed["volume_mm3"], tolerance_mm3)]
            count = 1
        else:
            pair = sorted(allowed["components"])
            matches = [c for c in contacts
                       if sorted((c["a_part"]["component"], c["b_part"]["component"])) == pair
                       and _near(c["volume_mm3"], allowed["volume_mm3"], tolerance_mm3)]
            count = allowed["count"]
        if len(matches) != count:
            raise RuntimeError(f"Unexpected contact count for {pair}: {len(matches)}")
        for contact in matches:
            contacts.remove(contact)
    if contacts:
        raise RuntimeError(f"Unexpected assembly interferences: {contacts}")
    identities = sorted((o["component"], o["occurrence"], tuple(o["path"])) for o in rows)
    if len(set(identities)) != len(identities):
        raise RuntimeError("Duplicate physical occurrence paths")
    return identities, matched


def observe_assembly(backend, measured, contract, *, tolerance_mm, tolerance_mm3,
                     face_observations=None, reuse_linked_bores=False):
    tree = query(backend, "component.list", {})
    mass = query(backend, "assembly.mass_properties", {"every_placement": True})
    interference = query(backend, "inspect.interference", {"budget_s": 120})
    identities, matched = verify_assembly(
        measured, tree, mass, interference, contract,
        tolerance_mm=tolerance_mm, tolerance_mm3=tolerance_mm3,
    )
    appearances = []
    cylinder_axes = []
    cylindrical_walls = []
    flat_patterns = observe_sheet_definitions(backend, tree, mass, matched)
    linked = _linked_bore_groups(contract, mass, matched)
    representatives = {}
    for expected, body in matched:
        faces = None
        if "local_cylinder_axes" in expected:
            name = body["name"]
            group = linked.get(name)
            representative = representatives.get(group[0]) if group is not None else None
            derived = None
            if representative is not None:
                source_name, source_frame, source_faces = representative
                derived = _place_cylinder_faces(source_faces, source_frame, group[1])
            evidence = {}
            if reuse_linked_bores and derived is not None and "cylindrical_walls" not in expected:
                faces = derived
                evidence = {"verification": "linked-definition",
                            "representative_body": source_name}
            else:
                faces = query(backend, "model.faces", {"body": name})["faces"]
                if face_observations is not None:
                    face_observations[name] = faces
                if derived is not None:
                    # Baseline and persisted checkpoints still observe every physical
                    # body. Cross-check the linked proof against actual native lines.
                    if not _same_cylinder_lines(native_cylinder_lines(faces, tolerance_mm),
                                                native_cylinder_lines(derived, tolerance_mm),
                                                tolerance_mm):
                        raise RuntimeError(f"Linked native cylinder lines disagree: {name}")
                    evidence = {"verification": "direct-linked-audit",
                                "representative_body": source_name}
                elif group is not None:
                    representatives[group[0]] = (name, group[1], faces)
            axes = verify_local_cylinder_axes(faces, expected["frame"],
                                              expected["local_cylinder_axes"], tolerance_mm)
            cylinder_axes.append({"body": name, "axes": axes,
                                  "native_lines": native_cylinder_lines(faces, tolerance_mm),
                                  **evidence})
        if "cylindrical_walls" in expected:
            # Each selected physical body has independently matched geometry
            # and ownership. Wall area, axial centroid and floor/clearance
            # rays require a direct observation of this exact native state.
            name = body["name"]
            if faces is None:
                faces = query(backend, "model.faces", {"body": name})["faces"]
                if face_observations is not None:
                    face_observations[name] = faces
            walls = _verify_cylindrical_walls(
                backend, [body], expected["cylindrical_walls"], tolerance_mm, faces=faces)
            cylindrical_walls.append({"body": name, "walls": walls})
        if "color" not in expected:
            continue
        look = query(backend, "appearance.list", {"body": body["name"]})["body"]["appearance"]
        if str(look.get("color")).upper() != expected["color"].upper():
            raise RuntimeError(f"Native assembly appearance mismatch: {body['name']}")
        appearances.append({"body": body["name"], "appearance": look})
    if linked:
        audited = sum(row.get("verification") == "direct-linked-audit" for row in cylinder_axes)
        reused = sum(row.get("verification") == "linked-definition" for row in cylinder_axes)
        print(f"Linked bore proof: {audited} direct audits, {reused} reused placements", flush=True)
    by_body = {b["name"]: {"path": row["path"], "component": row["component"]}
               for row in mass["occurrences"] for b in row["bodies"]}
    labels = {p["label"]: by_body[body["name"]] for p, body in matched if "label" in p}
    return {"identities": identities, "components": tree, "mass": mass,
            **({"flat_patterns": flat_patterns} if flat_patterns else {}),
            "placement_labels": labels,
            "interference": interference, "appearances": appearances,
            "cylinder_axes": cylinder_axes,
            **({"cylindrical_walls": cylindrical_walls} if cylindrical_walls else {}),
            "body_geometry": measured}


def _linked_bore_groups(contract, mass, matched):
    """Use only explicit single-body rigid linked definitions, never display names."""
    keys = contract.get("linked_bore_definitions", [])
    if (not isinstance(keys, list) or any(not isinstance(key, str) or not key for key in keys)
            or len(keys) != len(set(keys))):
        raise RuntimeError("linked_bore_definitions requires unique definition keys")
    if not keys:
        return {}
    result = {}
    for key in keys:
        placements = [p for p in contract["placements"] if p.get("definition_key") == key]
        if (len(placements) < 2 or any("bodies" in p or not p.get("no_children")
                                      or not p.get("local_cylinder_axes") for p in placements)
                or any(p["local_cylinder_axes"] != placements[0]["local_cylinder_axes"]
                       for p in placements)):
            raise RuntimeError(f"Linked bore proof needs one shared single-body contract: {key}")
        component_ids = set()
        for placement in placements:
            # verify_assembly has independently checked native identity, geometry,
            # frames and complete interference before this proof is considered.
            names = [b["name"] for expected, b in matched if expected is placement]
            rows = [r for r in mass["occurrences"] if len(r["bodies"]) == 1
                    and r["bodies"][0]["name"] in names]
            if len(rows) != 1:
                raise RuntimeError(f"Linked bore proof needs one unique physical frame: {key}")
            row = rows[0]
            actual = row["frame"]
            if not _cardinal_frame(actual):
                raise RuntimeError(f"Linked bore proof requires a rigid cardinal frame: {key}")
            component_ids.add(row["component"])
            name = row["bodies"][0]["name"]
            if name in result:
                raise RuntimeError(f"Linked bore proof repeats a physical body: {name}")
            result[name] = (key, actual)
        if len(component_ids) != 1:
            raise RuntimeError(f"Linked bore proof requires one native definition: {key}")
    return result


def _cardinal_frame(frame):
    axes = [frame[key] for key in ("x", "y", "z")]
    if (not all(isfinite(v) for v in frame["origin"])
            or any(sum(isclose(abs(v), 1, abs_tol=1e-8, rel_tol=0) for v in axis) != 1
                   or any(not (isclose(v, 0, abs_tol=1e-8, rel_tol=0)
                               or isclose(abs(v), 1, abs_tol=1e-8, rel_tol=0))
                          for v in axis) for axis in axes)):
        return False
    a, b, c = axes
    cross = (a[1]*b[2] - a[2]*b[1], a[2]*b[0] - a[0]*b[2], a[0]*b[1] - a[1]*b[0])
    return isclose(_dot(cross, c), 1, abs_tol=1e-8, rel_tol=0)


def _place_cylinder_faces(faces, source, target):
    """Map actual cylinder lines between independently observed rigid frames."""
    axes = ("x", "y", "z")

    def rotate(vector):
        local = [_dot(vector, source[key]) for key in axes]
        return [sum(local[j] * target[key][i] for j, key in enumerate(axes))
                for i in range(3)]

    result = []
    for face in faces:
        cylinder = face.get("cylinder")
        if not cylinder:
            continue
        relative = [p - o for p, o in zip(cylinder["origin"], source["origin"], strict=True)]
        origin = [p + o for p, o in zip(rotate(relative), target["origin"], strict=True)]
        result.append({"cylinder": {"origin": origin, "axis": rotate(cylinder["axis"]),
                                    "radius": cylinder["radius"]}})
    return result


def observe_sheet_definitions(backend, tree, mass, matched):
    """Sheet development belongs to the definition, not the placed proxy.

    Resolve the native occurrence-qualified body name against the reported
    owner and exact occurrence path. Query each shared body once per document
    observation and retain the evidence for every independently matched pose.
    """
    if not any("flat_pattern" in expected for expected, _ in matched):
        return []
    definitions = {c["id"]: c for c in tree["components"]}
    occurrence_names = {o["id"]: o["name"] for c in definitions.values()
                        for o in c.get("occurrences", [])}
    rows = {b["name"]: o for o in mass["occurrences"] for b in o["bodies"]}
    owned_names = Counter(name for c in definitions.values() for name in c["bodies"])
    reports = {}
    covered = set()
    for expected, body in matched:
        if "flat_pattern" not in expected:
            continue
        name = body["name"]
        row = rows[name]
        component = row["component"]
        path = tuple(row["path"])
        owned = definitions[component]["bodies"]
        # The primary placement has an unqualified definition name. A linked
        # placement uses the exact native path suffix, not an arbitrary prefix.
        suffix = (" (" + "/".join(occurrence_names[i] for i in path) + ")"
                  if all(i in occurrence_names for i in path) else None)
        candidates = [local for local in owned
                      if name == local or (suffix is not None and name == local + suffix)]
        if len(candidates) != 1 or owned_names[candidates[0]] != 1:
            raise RuntimeError(f"Cannot resolve unique sheet definition body: {name}")
        local = candidates[0]
        key = (component, local)
        if (key, path) in covered:
            raise RuntimeError("Duplicate sheet definition placement")
        covered.add((key, path))
        if key not in reports:
            flat = query(backend, "sheet.flat_pattern", {"body": local, "summary": True})
            reports[key] = {"component": component, "body": local,
                            "observed": flat, "placements": []}
        report = reports[key]
        verify_sheet_flat_pattern(report["observed"], expected["flat_pattern"])
        report["placements"].append({"body": name, "path": list(path)})
    return list(reports.values())


def _sheet_geometry_matches(actual, wanted, *, tolerance=1e-7):
    """Match explicitly specified native geometry fields, not incidental metadata."""
    if isinstance(wanted, dict):
        return isinstance(actual, dict) and bool(wanted) and all(
            key in actual and _sheet_geometry_matches(
                actual[key], value, tolerance=1e-6 if key == "center" else tolerance)
            for key, value in wanted.items())
    if isinstance(wanted, list):
        return isinstance(actual, list) and len(actual) == len(wanted) and all(
            _sheet_geometry_matches(a, b, tolerance=tolerance)
            for a, b in zip(actual, wanted, strict=True))
    if type(wanted) in (int, float):
        return type(actual) in (int, float) and _near(actual, wanted, tolerance)
    return type(actual) is type(wanted) and actual == wanted


def _sheet_rows_match(actual, wanted):
    """Compare complete unordered rows one-to-one, allowing native metadata."""
    if not isinstance(actual, list) or not isinstance(wanted, list) or len(actual) != len(wanted):
        return False
    # Match each expected row to a distinct observation, including coincident
    # or overlapping expectations. Counts alone cannot prove geometric parity.
    assigned = {}
    def match(index, seen):
        for i, row in enumerate(actual):
            if i in seen or not _sheet_geometry_matches(row, wanted[index]):
                continue
            seen.add(i)
            if i not in assigned or match(assigned[i], seen):
                assigned[i] = index
                return True
        return False
    return all(match(index, set()) for index in range(len(wanted)))


def verify_sheet_flat_pattern(flat, expected):
    """Check a native sheet development against independent body expectations."""
    counts = {"bend_count": "bends", "cutout_count": "cutout_shapes",
              "pocket_count": "pockets", "roll_count": "roll_table"}
    for key, wanted in expected.items():
        if key in counts:
            rows = flat.get(counts[key])
            valid = isinstance(rows, list) and type(wanted) is int and len(rows) == wanted
        elif key == "rule":
            valid = isinstance(wanted, str) and flat.get(key) == wanted
        elif key in ("thickness", "k_factor"):
            value = flat.get(key)
            valid = type(value) in (int, float) and _near(value, wanted, 1e-7)
        elif key == "flat_size_mm":
            size = flat.get(key)
            valid = isinstance(size, list) and len(size) == len(wanted) == 3 and all(
                _near(a, b, 1e-6) for a, b in zip(size, wanted, strict=True))
        elif key in ("cutout_shapes", "pockets"):
            valid = _sheet_rows_match(flat.get(key), wanted)
        elif key == "uniform_bends":
            rows = flat.get("bends")
            valid = (isinstance(rows, list) and bool(rows)
                     and isinstance(wanted, dict)
                     and set(wanted) == {"radius", "absolute_angle_deg"}
                     and all(isinstance(row, dict)
                             and type(row.get("radius")) in (int, float)
                             and type(row.get("angle_deg")) in (int, float)
                             and _near(row["radius"], wanted["radius"], 1e-7)
                             and _near(abs(row["angle_deg"]), wanted["absolute_angle_deg"], 1e-7)
                             for row in rows))
        elif key == "rolls":
            rows = flat.get("roll_table")
            valid = isinstance(rows, list) and len(rows) == len(wanted) and all(
                all(_near(row[field], value, 1e-7) for field, value in item.items())
                for row, item in zip(rows, wanted, strict=True))
        else:
            raise RuntimeError(f"Unknown sheet flat-pattern expectation: {key}")
        if not valid:
            raise RuntimeError(f"Native sheet flat-pattern mismatch: {key} expected {wanted!r}")


def physical_assembly_change(before, after, *, tolerance_mm, tolerance_mm3):
    """Prove a changed native pose or solid volume, not merely a parameter value.

    Both reports must already have passed independent model-owned expectations.
    Identity changes are not physical edit evidence.
    """
    if before["identities"] != after["identities"]:
        return False

    def placements(report):
        return {(o["component"], o["occurrence"], tuple(o["path"])): o
                for o in report["mass"]["occurrences"] if o["bodies"]}

    previous, current = placements(before), placements(after)
    if previous.keys() != current.keys():
        return False
    changed = False
    for key, old in previous.items():
        new = current[key]
        old_bodies = {body["name"]: body for body in old["bodies"]}
        new_bodies = {body["name"]: body for body in new["bodies"]}
        if old_bodies.keys() != new_bodies.keys():
            return False
        changed |= not _frame_matches(new["frame"], old["frame"], tolerance_mm)
        changed |= any(not _near(new_bodies[name]["volume_mm3"], body["volume_mm3"], tolerance_mm3)
                       for name, body in old_bodies.items())
    # A directly owned detail can move without moving the entire occurrence.
    if "body_geometry" in before and "body_geometry" in after:
        old_geometry = {b["name"]: b for b in before["body_geometry"]}
        new_geometry = {b["name"]: b for b in after["body_geometry"]}
        if old_geometry.keys() != new_geometry.keys():
            return False
        changed |= any(
            not _near(a, b, tolerance_mm)
            for name, old in old_geometry.items()
            for limit in ("minimum", "maximum")
            for a, b in zip(old[limit], new_geometry[name][limit], strict=True)
        )
    # A local bore can move without changing any occurrence pose, bounds or
    # volume. Only compare independently queried native face evidence, not
    # the expected axis list (the latter might select a different subset).
    def lines(report):
        return {row["body"]: row["native_lines"]
                for row in report.get("cylinder_axes", []) if "native_lines" in row}

    old_lines, new_lines = lines(before), lines(after)
    if old_lines and old_lines.keys() == new_lines.keys():
        changed |= any(not _same_cylinder_lines(old_lines[name], new_lines[name], tolerance_mm)
                       for name in old_lines)
    return changed


def _match_bodies(row, placement, measured, tolerance_mm, tolerance_mm3):
    """Match one occurrence's directly owned bodies against independent world geometry.

    The legacy single-body placement form stays strict. Multi-body expectations
    must specify each body's world bounds and volume; no reliance on generated
    body names or authoring order is needed to identify a specific detail.
    """
    if "bodies" in placement:
        expected = placement["bodies"]
        if not expected or any(not {"minimum", "maximum", "volume_mm3"} <= p.keys() for p in expected):
            raise RuntimeError("Multi-body placement requires complete body geometry")
    else:
        expected = [placement]
    remaining = list(row["bodies"])
    if len(remaining) != len(expected):
        return None
    matched = []
    for p in expected:
        candidates = [
            body for body in remaining
            if _near(body["volume_mm3"], p["volume_mm3"], tolerance_mm3)
            and all(
                len(measured[body["name"]][limit]) == len(p[limit]) == 3
                and all(_near(a, b, tolerance_mm) for a, b in zip(
                    measured[body["name"]][limit], p[limit], strict=True))
                for limit in ("minimum", "maximum") if limit in p
            )
        ]
        if len(candidates) != 1:
            return None
        body = candidates[0]
        matched.append((p, body))
        remaining.remove(body)
    return matched


def verify_local_cylinder_axes(faces, frame, expected, tolerance):
    """Match full cylinder lines in world space, using the expected local pose.

    Axial origins may differ along the same line and split faces are allowed.
    Radius and transverse center must agree; volume cannot detect moved bores.
    """
    observed = []
    for wall in expected:
        direction = frame[wall["axis"]]
        point = tuple(frame["origin"][i] + sum(
            wall["point_mm"][j] * frame[axis][i]
            for j, axis in enumerate(("x", "y", "z"))
        ) for i in range(3))
        center = _perpendicular(point, direction)
        matches = [cylinder for face in faces if (cylinder := face.get("cylinder"))
                   and _near(cylinder["radius"], wall["radius_mm"], tolerance)
                   and _near(abs(_dot(cylinder["axis"], direction)), 1, 1e-8)
                   and all(_near(a, b, tolerance) for a, b in zip(
                       _perpendicular(cylinder["origin"], direction), center, strict=True))]
        if not matches:
            raise RuntimeError(f"Expected local cylinder axis {wall} at world {point}")
        observed.append({"axis": direction, "point_mm": point,
                         "radius_mm": wall["radius_mm"]})
    return observed


def _dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def _perpendicular(point, direction):
    along = _dot(point, direction)
    return tuple(p - along * d for p, d in zip(point, direction, strict=True))


def _same_cylinder_line(a, b, tolerance):
    return (_near(a["radius_mm"], b["radius_mm"], tolerance)
            and all(_near(x, y, 1e-8) for x, y in zip(a["axis"], b["axis"], strict=True))
            and all(_near(x, y, tolerance) for x, y in zip(
                a["center_mm"], b["center_mm"], strict=True)))


def _same_cylinder_lines(a, b, tolerance):
    remaining = list(b)
    for line in a:
        matches = [i for i, candidate in enumerate(remaining)
                   if _same_cylinder_line(line, candidate, tolerance)]
        if len(matches) != 1:
            return False
        remaining.pop(matches[0])
    return not remaining


def native_cylinder_lines(faces, tolerance):
    """Observe all distinct cylinder lines; ignore axial origin and face splits."""
    result = []
    for face in faces:
        cylinder = face.get("cylinder")
        if not cylinder:
            continue
        direction = tuple(cylinder["axis"])
        if next(v for v in direction if abs(v) > 1e-8) < 0:
            direction = tuple(-v for v in direction)
        line = {"axis": direction,
                "center_mm": _perpendicular(cylinder["origin"], direction),
                "radius_mm": cylinder["radius"]}
        if not any(_same_cylinder_line(line, previous, tolerance) for previous in result):
            result.append(line)
    return result
