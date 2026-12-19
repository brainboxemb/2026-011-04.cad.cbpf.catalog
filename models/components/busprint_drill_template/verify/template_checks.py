"""Independent drilling diameter and alignment-mark checks."""
from __future__ import annotations

from dataclasses import asdict
from math import isclose, pi, sqrt
from pathlib import Path
from tempfile import TemporaryDirectory
from typing import TYPE_CHECKING

from cad_model_build.model_probe import single_body
from cad_model_build.snapshot_batch import query, reset_document

if TYPE_CHECKING:
    from cad_model_build.model_probe import Body, NativeModelProbe


def exercise(model: NativeModelProbe) -> None:
    """Verify the wood bore and counterbore edit, saved state and restore."""
    for diameter, body in zip((2.5, 2.3), model.edit_sequence((
        ("drill_bit_mm", 2.5), ("drill_bit_mm", 2.3),
    )), strict=True):
        _check(model, body, diameter)
        if diameter == 2.5:
            with TemporaryDirectory(prefix="busprint-tool-", dir=model.saved.parent) as tmp:
                path = Path(tmp) / "edited.sc"
                model.engine.save(path)
                reset_document(model.engine, model.backend)
                query(model.backend, "doc.open", {"path": str(path.resolve())})
                reopened = single_body(
                    [asdict(b) for b in model.engine.measure()],
                    model.backend, body.tolerance,
                )
                assert reopened.body["name"] == body.body["name"]
                _check(model, reopened, diameter)
                model.edits[-1]["checks"].append({
                    "kind": "edited_reopen", "drill_bit_mm": diameter,
                    "volume_mm3": reopened.volume, "checks": reopened.observations,
                })


def _check(model: NativeModelProbe, body: Body, diameter: float) -> None:
    nominal = model.contract["bodies"][0]
    minimum, maximum = nominal["minimum"], nominal["maximum"]
    sides = []
    if minimum[0] == -41:
        sides.append(-1)
    if maximum[0] == 41:
        sides.append(1)
    for actual, expected in ((body.minimum, minimum), (body.maximum, maximum)):
        assert all(isclose(a, e, rel_tol=0, abs_tol=body.tolerance)
                   for a, e in zip(actual, expected, strict=True))
    # Two wood bores per end, each with a 9.5 mm narrow section and
    # a 0.5 mm counterbore 1.5 mm wider. The PCB bores do not change.
    removed = pi / 4 * (
        9.5 * (diameter**2 - 2.3**2)
        + 0.5 * ((diameter + 1.5)**2 - 3.8**2)
    )
    volume = nominal["volume_mm3"] - 2 * len(sides) * removed
    assert isclose(body.volume, volume, rel_tol=0,
                   abs_tol=model.contract["tolerance_mm3"])
    walls = []
    for wall in model.contract["cylindrical_walls"]:
        x, _ = wall["center_mm"]
        if abs(x) == 35.5:
            radius = diameter / 2 if wall["z_interval_mm"][0] == 0.5 else (diameter + 1.5) / 2
            wall = {**wall, "radius_mm": radius}
        walls.append(wall)
    body.require_cylindrical_walls(walls)
    _check_marks(body, 64, sides)


def _check_marks(body: Body, length: float, sides: list[int]) -> None:
    # Each edge mark is open at its center. The shallow underside
    # diamond and spherical cuts must have the original floor heights.
    rays, expected = [], []
    for sign_x in sides:
        for sign_y in (-1, 1):
            diamond = sign_x * (length / 2 + 9 - 12)
            circle = sign_x * (length / 2 + 9 - 6)
            for x, inward, height in (
                (diamond, 0.5, None), (diamond, 1.2, 0.4),
                (circle, 0.5, None), (circle, 0.85, sqrt(1 - 0.85**2) - 0.1),
            ):
                rays.append({"origin": [x, sign_y * (12.5 - inward), -2],
                             "dir": [0, 0, 1]})
                expected.append(height)
    result = query(body.backend, "view.pick", {
        "rays": rays, "bodies": [body.body["name"]], "clouds": False,
    })
    assert result["frame"] == "rays" and not result.get("warnings")
    for hit, height in zip(result["hits"], expected, strict=True):
        if height is None:
            assert hit is None
        else:
            assert hit is not None
            assert isclose(hit["point"][2], height, rel_tol=0, abs_tol=body.tolerance)
    body.observations.append({"kind": "alignment_marks", "rays": rays,
                              "expected_floor_mm": expected, "hits": result["hits"]})
