"""Independent design checks for a documented historical STEP discrepancy."""
from __future__ import annotations

import math

from .profile_verification import observe_profile, prism_expectation


def correction_expectations(correction, contract):
    """Keep the old migration discrepancy as evidence, not a recurring sample test."""
    profiles = correction["profiles"]
    if (not isinstance(profiles, dict)
            or set(profiles) != {"corrected", "historical", "migration_evidence"}
            or not isinstance(profiles["migration_evidence"], str)
            or not profiles["migration_evidence"].startswith("https://github.com/")):
        raise RuntimeError("Historical profile correction requires both profiles and migration evidence")
    expected = {}
    for key in ("corrected", "historical"):
        shape = prism_expectation(profiles[key])
        if (not math.isclose(shape["volume_mm3"], correction[f"{key}_volume_mm3"],
                            rel_tol=0, abs_tol=contract["volume_tolerance_mm3"])
                or len(shape["faces"])+len(shape.get("cylinders", [])) != correction[f"{key}_faces"]
                or any(math.dist(shape[limit], correction[limit]) > contract["tolerance_mm"]
                       for limit in ("minimum", "maximum"))):
            raise RuntimeError("Independent profile does not match the recorded correction signature")
        expected[key] = shape
    if expected["historical"]["volume_mm3"] <= expected["corrected"]["volume_mm3"]:
        raise RuntimeError("Historical missing-cut correction requires removed material")
    return expected


def verify_historical_profile_pair(backend, row, correction, contract):
    """Prove the two different exact shapes against independently declared profiles."""
    expected = correction_expectations(correction, contract)
    evidence = {"status": "failed", "expectations": correction["profiles"],
                "expected_removed_volume_mm3": expected["historical"]["volume_mm3"]
                                                - expected["corrected"]["volume_mm3"]}
    for role, key in (("candidate", "corrected"), ("reference", "historical")):
        evidence[role] = observe_profile(backend, row[role], expected[key],
                                         volume_tolerance=contract["volume_tolerance_mm3"])
    evidence["status"] = "passed"
    return evidence


def verify_corrected_profile(backend, reference, correction, contract):
    """Prove the separate immutable corrected STEP against the same design profile."""
    expected = correction_expectations(correction, contract)
    return observe_profile(backend, reference, expected["corrected"],
                           volume_tolerance=contract["volume_tolerance_mm3"])
