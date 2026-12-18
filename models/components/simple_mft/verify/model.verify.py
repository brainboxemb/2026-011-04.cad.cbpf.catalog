"""Verify the fixed worktop, all opening boundaries and the historical reference."""
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory

from cad_model_build.reference_verification import reference_bytes
from cad_model_build.snapshot_batch import query
from models.components.simple_mft.verify.worktop_geometry import (
    NOMINAL, check_board, historical_reference, verify_worktop_pair,
)


def test_nominal_worktop(model):
    """Check all nominal openings and the approved historical boundary delta."""
    body = model.nominal()
    check_board(body, NOMINAL)
    body.require_presentation({"material": "MDF", "density_g_cm3": 0.70,
                               "color": "#C8A46A"})
    (candidate,) = model.engine.measure()
    source = Path(__file__).resolve().parents[1] / "cbpf" / "model.py"
    data = reference_bytes(source, historical_reference())
    with TemporaryDirectory(prefix="mft-reference-", dir=model.saved.parent) as tmp:
        path = Path(tmp) / "production-reference.step"
        path.write_bytes(data)
        imported = query(model.backend, "file.insert_step", {
            "path": str(path.resolve()), "name": "OriginalMFT", "link": False,
        })
        assert imported["content_sha256"] == sha256(data).hexdigest()
        bodies = model.engine.measure()
        assert len(bodies) == 2
        (reference,) = [item for item in bodies if item.name != candidate.name]
        body.observations.append(verify_worktop_pair(model.backend, candidate, reference))
