"""BusPrint base: edited mounting stations and saved geometry."""
from __future__ import annotations

from dataclasses import asdict
from math import isclose, pi
from pathlib import Path
from tempfile import TemporaryDirectory
from typing import TYPE_CHECKING

from cad_model_build.model_probe import single_body
from cad_model_build.snapshot_batch import query, reset_document

if TYPE_CHECKING:
    from cad_model_build.model_probe import Body, NativeModelProbe


def test_pcb_length(model: NativeModelProbe) -> None:
    """Change PCB length in CAD, reopen the longer base, then restore it."""
    for length, body in zip((68, 64), model.edit_sequence((
        ("pcb_length_mm", 68), ("pcb_length_mm", 64),
    )), strict=True):
        _check_base(body, length, model.contract["tolerance_mm3"])
        if length == 68:
            with TemporaryDirectory(prefix="busprint-edit-", dir=model.saved.parent) as tmp:
                path = Path(tmp) / "edited.sc"
                model.engine.save(path)
                reset_document(model.engine, model.backend)
                query(model.backend, "doc.open", {"path": str(path.resolve())})
                reopened = single_body(
                    [asdict(b) for b in model.engine.measure()],
                    model.backend, body.tolerance,
                )
                assert reopened.body["name"] == body.body["name"]
                _check_base(reopened, length, model.contract["tolerance_mm3"])
                model.edits[-1]["checks"].append({
                    "kind": "edited_reopen", "pcb_length_mm": length,
                    "volume_mm3": reopened.volume, "checks": reopened.observations,
                })


def _check_base(body: Body, length: float, volume_tolerance: float) -> None:
    # Independent reference: only the PCB length changes. The connector
    # cutouts, notch, six bore diameters and spacer heights stay fixed.
    half_length = length / 2 + 9
    for actual, expected in ((body.minimum, (-half_length, -12.5, 0)),
                             (body.maximum, (half_length, 12.5, 4))):
        assert all(isclose(a, e, rel_tol=0, abs_tol=body.tolerance)
                   for a, e in zip(actual, expected, strict=True))
    volume = (2 * ((length + 18) * 25 - 2 * 18 * 14 - 20 * 14 + 2 * 5 * 9)
              + 2 * pi * (2 * 4**2 + 4 * 3.5**2) - 6 * 4 * pi * 1.7**2)
    assert isclose(body.volume, volume, rel_tol=0, abs_tol=volume_tolerance)
    centers = [[x, -0.5] for x in (4 - length / 2, length / 2 - 4)]
    centers += [[x, y] for x in (-length / 2 - 3.5, length / 2 + 3.5)
                for y in (-6, 6)]
    body.require_cylindrical_walls([
        {"center_mm": center, "radius_mm": 1.7,
         "z_interval_mm": [0, 4], "through": True}
        for center in centers
    ], holes={"radius_mm": 1.7, "centers": centers})
