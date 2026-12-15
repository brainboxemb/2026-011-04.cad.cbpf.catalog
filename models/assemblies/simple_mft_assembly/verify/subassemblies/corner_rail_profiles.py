"""Independent finished geometry of both physical corner rail occurrences."""
from dataclasses import asdict
from math import isclose, pi
from pathlib import Path
from runpy import run_path
from cad_model_build.profile_verification import matches_profile_bounds

_shared = run_path(str(Path(__file__).resolve().parents[3] / "components" /
                       "mounting_rail_m8" / "verify" / "folded_rail_profile.py"))
expectation = _shared["expectation"]
observe_rail = _shared["observe_rail"]
length_stations = _shared["length_stations"]
repeat_stations = _shared["repeat_stations"]
RAIL_PLACEMENTS = {
    "x": ((0,0,-13.5), (0,0,-1), (1,0,0), (0,-1,0)),
    "y": ((0,0,-13.5), (0,0,1), (0,1,0), (-1,0,0)),
}


def verify_corner_rail(backend, candidate, reference, used_rails, *, length_driven):
    current = length_stations(150) if length_driven else repeat_stations(1)
    previous = repeat_stations(1)
    matches = [k for k,p in RAIL_PLACEMENTS.items() if matches_profile_bounds(
        asdict(candidate), expectation(150, p, current))]
    if not matches:
        return None
    (position,) = matches
    assert position not in used_rails
    used_rails.add(position)
    placement = RAIL_PLACEMENTS[position]
    report = {
        "kind": "independent_folded_rail", "position": position,
        "candidate": observe_rail(backend, candidate, length=150,
                                  placement=placement, stations=current),
        "reference": observe_rail(backend, reference, length=150,
                                  placement=placement, stations=previous),
    }
    if length_driven:
        assert all(set(old) <= set(new) for new,old in zip(current,previous,strict=True))
        assert [set(new)-set(old) for new,old in zip(current,previous,strict=True)] == [
            {112.5}, {137.5}, set()]
        delta = (pi*6.25**2 + 3.6*6.4 + pi*3.2**2)*1.25
        assert isclose(reference.volume_mm3-candidate.volume_mm3, delta,
                       rel_tol=0, abs_tol=0.05)
        report["kind"] = "two_complete_additional_rail_openings"
        report["historical_missing_openings"] = 2
        report["volume_delta_mm3"] = delta
    return report
