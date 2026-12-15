"""Check model-owned native geometry expectations."""
from __future__ import annotations

from math import isclose, isfinite


def assembly_body_expectations(placements: list[dict], *, single_body=False) -> list[dict]:
    """Project complete independent placement geometry into the body inventory.

    Nominal unordered assemblies may contain multiple bodies per placement.
    Compact edits use the same projection but require unique labelled single
    bodies. No observed geometry enters either projection.
    """
    fields = ("closed", "minimum", "maximum", "volume_mm3")
    if (not isinstance(placements, list) or not placements
            or any(not isinstance(p, dict) for p in placements)):
        raise ValueError("Expected complete assembly placements")
    labels = [p["label"] for p in placements if "label" in p]
    if (any(not isinstance(label, str) or not label for label in labels)
            or len(set(labels)) != len(labels)
            or (single_body and len(labels) != len(placements))):
        raise ValueError("Expected unique placement labels")

    def finite_number(value):
        return type(value) in (int, float) and isfinite(value)

    bodies = []
    for index, p in enumerate(placements):
        label = p.get("label", index)
        if "bodies" in p:
            if single_body or set(fields) & p.keys():
                raise ValueError(f"Ambiguous or unsupported multi-body placement {label}")
            rows = p["bodies"]
        else:
            rows = [p]
        if (not isinstance(rows, list) or not rows
                or any(not isinstance(row, dict) or "bodies" in row
                       or not set(fields) <= row.keys() for row in rows)):
            raise ValueError(f"Expected complete body geometry for placement {label}")
        for row in rows:
            body = {key: row[key] for key in fields}
            if (type(body["closed"]) is not bool
                    or any(not isinstance(body[key], list) or len(body[key]) != 3
                           or not all(finite_number(v) for v in body[key])
                           for key in ("minimum", "maximum"))
                    or any(a > b for a, b in zip(body["minimum"], body["maximum"], strict=True))
                    or not finite_number(body["volume_mm3"]) or body["volume_mm3"] < 0):
                raise ValueError(f"Invalid body geometry for placement {label}")
            bodies.append(body)
    return bodies


def verify_measurements(measured: list[dict], expected: dict) -> None:
    """Compare ordered native bodies against explicit geometry expectations."""
    bodies = expected["bodies"]
    if len(measured) != len(bodies):
        raise RuntimeError(f"Expected {len(bodies)} bodies, got {len(measured)}")
    if expected.get("unordered_bodies", False):
        remaining = list(measured)
        for index, wanted in enumerate(bodies):
            matches = []
            for actual in remaining:
                try:
                    _verify_body(index, actual, wanted, expected)
                except RuntimeError:
                    continue
                matches.append(actual)
            if len(matches) != 1:
                nearest = sorted(
                    remaining,
                    key=lambda actual: sum(
                        abs(a - b) for key in ("minimum", "maximum")
                        for a, b in zip(actual[key], wanted[key])
                    ),
                )[:2]
                raise RuntimeError(
                    f"Body {index}: expected one geometric match, got {len(matches)}; "
                    f"wanted={wanted}; closest={nearest}"
                )
            remaining.remove(matches[0])
        return
    for index, (actual, wanted) in enumerate(zip(measured, bodies, strict=True)):
        _verify_body(index, actual, wanted, expected)


def _verify_body(index: int, actual: dict, wanted: dict, expected: dict) -> None:
    if actual["closed"] is not wanted["closed"]:
        raise RuntimeError(f"Body {index}: closure differs")
    for key in ("minimum", "maximum"):
        if len(actual[key]) != 3 or len(wanted[key]) != 3 or not all(
            isclose(a, e, rel_tol=0, abs_tol=expected["tolerance_mm"])
            for a, e in zip(actual[key], wanted[key], strict=True)
        ):
            raise RuntimeError(f"Body {index}: {key} {actual[key]} != {wanted[key]}")
    if not isclose(
        actual["volume_mm3"], wanted["volume_mm3"],
        rel_tol=0, abs_tol=expected["tolerance_mm3"],
    ):
        raise RuntimeError(f"Body {index}: volume {actual['volume_mm3']} != {wanted['volume_mm3']}")
