"""Independent checks for the provisional editable clamp lettering."""
from __future__ import annotations

from dataclasses import asdict
from math import isclose
from pathlib import Path
from tempfile import TemporaryDirectory
from typing import TYPE_CHECKING

from cad_model_build.model_probe import single_body
from cad_model_build.snapshot_batch import query, reset_document

if TYPE_CHECKING:
    from cad_model_build.model_probe import Body, NativeModelProbe


def exercise(model: NativeModelProbe, side: str) -> None:
    nominal_area = {"left": 7.900672695915435, "right": 13.364237681059377}[side]
    blank_volume = {"left": 2649.531167693609, "right": 2645.0829968794224}[side]
    states = ((4, 0.6), (4, 0.8), (5, 0.8), (5, 0.6))
    changes = (("label_size_mm", 4), ("engraving_depth_mm", 0.8),
               ("label_size_mm", 5), ("engraving_depth_mm", 0.6))
    for (size, depth), body in zip(states, model.edit_sequence(changes), strict=True):
        _check(model, body, side, size, depth, blank_volume, nominal_area)
        if (size, depth) == (4, 0.8):
            with TemporaryDirectory(prefix="busprint-letter-", dir=model.saved.parent) as tmp:
                path = Path(tmp) / "edited.sc"
                model.engine.save(path)
                reset_document(model.engine, model.backend)
                query(model.backend, "doc.open", {"path": str(path.resolve())})
                reopened = single_body(
                    [asdict(b) for b in model.engine.measure()],
                    model.backend, body.tolerance,
                )
                _check(model, reopened, side, size, depth, blank_volume, nominal_area)
                model.edits[-1]["checks"].append({
                    "kind": "edited_reopen", "label_size_mm": size,
                    "engraving_depth_mm": depth, "checks": reopened.observations,
                })


def _check(model: NativeModelProbe, body: Body, side: str, size: float,
           depth: float, blank_volume: float, nominal_area: float) -> None:
    area = nominal_area * (size / 5)**2
    assert isclose(body.volume, blank_volume - area * depth,
                   rel_tol=0, abs_tol=model.contract["tolerance_mm3"])
    for actual, expected in ((body.minimum, (-9, -15.5, 0)),
                             (body.maximum, (9, 15.5, 11))):
        assert all(isclose(a, e, rel_tol=0, abs_tol=body.tolerance)
                   for a, e in zip(actual, expected, strict=True))
    body.require_cylindrical_walls(model.contract["cylindrical_walls"],
                                   holes=model.contract["holes"])

    # The independent outline has a vertical stem between x=0.6016 and
    # 1.8336 mm from its baseline at nominal size. Sample the center of
    # that stem and an unaffected nearby top-surface point.
    center_x = -4.5 if side == "left" else 4.5
    baseline = center_x - size * (0.4176078667 if side == "left" else 0.5046495064)
    x = baseline + 1.2 * size / 5
    y = -0.466874 * size + 2.4 * size / 5
    rays = [{"origin": [x, y, 20], "dir": [0, 0, -1]},
            {"origin": [center_x, 3.5, 20], "dir": [0, 0, -1]}]
    hits = query(model.backend, "view.pick", {
        "rays": rays, "bodies": [body.body["name"]], "clouds": False,
    })["hits"]
    assert all(isclose(hit["point"][2], z, rel_tol=0, abs_tol=body.tolerance)
               for hit, z in zip(hits, (11 - depth, 11), strict=True))
    body.observations.append({"kind": "engraving", "letter": side[0].upper(),
                              "size_mm": size, "depth_mm": depth, "hits": hits})
