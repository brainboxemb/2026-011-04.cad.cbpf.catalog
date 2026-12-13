"""Independent drill-template length and alignment-mark checks."""
from __future__ import annotations

from dataclasses import asdict
from math import copysign, isclose, sqrt
from pathlib import Path
from tempfile import TemporaryDirectory
from typing import TYPE_CHECKING

from cad_model_build.model_probe import single_body
from cad_model_build.snapshot_batch import query, reset_document

if TYPE_CHECKING:
    from cad_model_build.model_probe import Body, NativeModelProbe


def exercise(model: NativeModelProbe) -> None:
    """Check length edits, underside reliefs, saved edited state and restoration."""
    for length, body in zip((68, 64), model.edit_sequence((
        ("pcb_length_mm", 68), ("pcb_length_mm", 64),
    )), strict=True):
        _check(model, body, length)
        if length == 68:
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
                _check(model, reopened, length)
                model.edits[-1]["checks"].append({
                    "kind": "edited_reopen", "pcb_length_mm": length,
                    "volume_mm3": reopened.volume, "checks": reopened.observations,
                })


def _check(model: NativeModelProbe, body: Body, length: float) -> None:
    nominal = model.contract["bodies"][0]
    delta = (length - 64) / 2
    minimum, maximum = list(nominal["minimum"]), list(nominal["maximum"])
    sides = []
    if minimum[0] == -41:
        minimum[0] -= delta
        sides.append(-1)
    if maximum[0] == 41:
        maximum[0] += delta
        sides.append(1)
    for actual, expected in ((body.minimum, minimum), (body.maximum, maximum)):
        assert all(isclose(a, e, rel_tol=0, abs_tol=body.tolerance)
                   for a, e in zip(actual, expected, strict=True))
    # Only the length of the plate changes: 25 mm wide and 2 mm thick.
    volume = nominal["volume_mm3"] + len(sides) * delta * 25 * 2
    assert isclose(body.volume, volume, rel_tol=0,
                   abs_tol=model.contract["tolerance_mm3"])
    walls = []
    for wall in model.contract["cylindrical_walls"]:
        x, y = wall["center_mm"]
        walls.append({**wall, "center_mm": [x + copysign(delta, x), y]})
    body.require_cylindrical_walls(walls)
    _check_marks(body, length, sides)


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
