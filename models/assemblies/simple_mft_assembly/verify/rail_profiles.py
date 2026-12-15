"""Independent Simple MFT rail placements and approved historical delta."""
from dataclasses import asdict
from math import isclose
from cad_model_build.profile_verification import matches_profile_bounds
from runpy import run_path
from pathlib import Path
_shared = run_path(str(Path(__file__).resolve().parents[3] / "components" /
                       "mounting_rail_m8" / "verify" / "folded_rail_profile.py"))
expectation = _shared["expectation"]
observe_rail = _shared["observe_rail"]
length_stations = _shared["length_stations"]
repeat_stations = _shared["repeat_stations"]

PLACEMENTS = {
    "upper": ((-384.5, 259.5, -13.5), (0,0,1), (1,0,0), (0,1,0)),
    "lower": ((-384.5, -259.5, -13.5), (0,0,-1), (1,0,0), (0,-1,0)),
    "left": ((-384.5, -259.5, -13.5), (0,0,1), (0,1,0), (-1,0,0)),
}
LENGTHS = {"upper": 1000, "lower": 1000, "left": 519}


def verify_rail_pair(backend, candidate, reference):
    actual, original = asdict(candidate), asdict(reference)
    matches = [p for p in PLACEMENTS
               if matches_profile_bounds(actual, expectation(LENGTHS[p], PLACEMENTS[p]))]
    if not matches:
        return None
    (position,) = matches
    length, placement = LENGTHS[position], PLACEMENTS[position]
    current = length_stations(length)
    previous = repeat_stations(1) if position == "left" else current
    report = {"kind": "independent_folded_rail", "position": position}
    report["candidate"] = observe_rail(backend, actual, length=length, placement=placement,
                                       stations=current, mutation_check=position=="upper")
    report["reference"] = observe_rail(backend, original, length=length, placement=placement,
                                       stations=previous)
    if position == "upper":
        report["equal_volume_shift_rejected"] = report["candidate"]["equal_volume_shift_rejected"]
    if position == "left":
        assert all(set(old) <= set(new) for new,old in zip(current,previous,strict=True))
        assert sum(len(set(new)-set(old)) for new,old in zip(current,previous,strict=True)) == 17
        delta = (expectation(length, placement, previous)["volume_mm3"] -
                 expectation(length, placement, current)["volume_mm3"])
        assert isclose(original["volume_mm3"]-actual["volume_mm3"], delta,
                       rel_tol=0, abs_tol=0.05)
        report["historical_missing_openings"] = 17
        report["volume_delta_mm3"] = delta
    return report

def verify_historical_left(backend, reference):
    """Preserve the original one-piece rail observation after the split."""
    placement = PLACEMENTS["left"]
    actual = asdict(reference)
    previous = repeat_stations(1)
    assert matches_profile_bounds(actual, expectation(519, placement, previous))
    return {"kind": "historical_one_piece_left_rail",
            "reference": observe_rail(backend, actual, length=519,
                                      placement=placement, stations=previous),
            "replacement": "Two linked standard-pattern 259.5 mm sections"}
