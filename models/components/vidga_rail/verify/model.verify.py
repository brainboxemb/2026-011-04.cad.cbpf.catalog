"""Check both provisional channel interfaces at changed and restored lengths."""
from __future__ import annotations

from typing import TYPE_CHECKING

from cad_model_build.profile_verification import observe_profile, prism_expectation

if TYPE_CHECKING:
    from cad_model_build.model_probe import NativeModelProbe


def test_rail_length(model: NativeModelProbe) -> None:
    """Verify all section boundaries after cutting to 1000 mm and restoring."""
    nominal = model.contract["parameters"]["length_mm"]["value"]
    for length, state in zip(
        (1000, nominal), model.edit_sequence((("length_mm", 1000), ("length_mm", nominal))),
        strict=True,
    ):
        expected = _section_expectation(length)
        observed = observe_profile(
            model.backend, state.body, expected,
            volume_tolerance=model.contract["tolerance_mm3"],
        )
        state.observations.append({
            "kind": "provisional_section_boundary",
            "length_mm": length,
            **observed,
        })
        state.require_presentation(model.contract["presentation"])


def _section_expectation(length: float) -> dict:
    """Independent provisional end outline in the XZ plane, counter-clockwise."""
    points = [
        (-7.5, 0), (-3.25, 0), (-3.25, 1.2), (-6.3, 1.2),
        (-6.3, 8.3), (6.3, 8.3), (6.3, 1.2), (3.25, 1.2),
        (3.25, 0), (7.5, 0), (7.5, 22), (4, 22),
        (4, 20.8), (6.3, 20.8), (6.3, 9.8), (-6.3, 9.8),
        (-6.3, 20.8), (-4, 20.8), (-4, 22), (-7.5, 22),
    ]
    return prism_expectation({
        "id": "provisional-vidga-section",
        "axis": "y",
        "extent": [0, length],
        "loops": [{
            "start": points[0],
            "segments": [{"line": point} for point in points[1:] + points[:1]],
        }],
    })
