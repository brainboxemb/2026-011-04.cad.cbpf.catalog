"""Independent retained MFT extension and measured GuideRail profile."""
from dataclasses import asdict

from models.components.guide_rail.verify.profile import guide_expectation

from models.components.simple_mft.verify.worktop_geometry import (
    historical_reference, verify_worktop_pair,
)
from cad_model_build.profile_verification import (
    matches_profile_bounds, observe_profile, prism_expectation,
)


def _line_loop(points):
    return {"start": points[0],
            "segments": [{"line": point} for point in points[1:] + points[:1]]}


def profiles():
    # Explicit default assembly datums, independent of CBPF model constants.
    guide = guide_expectation("festool", 800, x=321.9, z=18)
    extension = [(402.5, 0), (597.5, 0), (597.5, 18), (402.5, 18)]
    # Worktop is the declared shared SimpleMFT component at the identity pose.
    # Reuse its independently authored design contract, not the native output.
    (worktop,) = historical_reference()["profile_prisms"]
    if worktop["id"] != "simple-mft-worktop" or worktop["axis"] != "z" or worktop["extent"] != [0, 18]:
        raise RuntimeError("Unexpected independent shared worktop profile")
    expected = {p["id"]: prism_expectation(p) for p in (
        worktop,
        {"id": "right-extension", "axis": "y", "extent": [-277.5, 277.5],
         "loops": [_line_loop(extension)]},
    )}
    expected["festool-guide"] = guide
    return expected


def verify_known_profile(backend, candidate, reference, expected_profiles, used,
                         *, guide_lift_mm=0, guide_shift_mm=0):
    actual, original = asdict(candidate), asdict(reference)
    actual_profiles = dict(expected_profiles)
    if guide_lift_mm or guide_shift_mm:
        actual_profiles["festool-guide"] = guide_expectation(
            "festool", 800, x=321.9+guide_shift_mm, z=18+guide_lift_mm)
    matches = [name for name, expected in actual_profiles.items()
               if matches_profile_bounds(actual, expected)]
    if not matches:
        return None
    if len(matches) != 1 or matches[0] in used:
        raise RuntimeError("Ambiguous independent MFT profile")
    name = matches[0]
    expected = expected_profiles[name]
    if name == "simple-mft-worktop":
        evidence = verify_worktop_pair(backend, candidate, reference, expected)
    else:
        evidence = {"kind": "independent_profile", "profile": name,
                    "candidate": observe_profile(backend, actual, actual_profiles[name], volume_tolerance=0.05),
                    "reference": observe_profile(backend, original, expected, volume_tolerance=0.05)}
    used.add(name)
    return evidence
