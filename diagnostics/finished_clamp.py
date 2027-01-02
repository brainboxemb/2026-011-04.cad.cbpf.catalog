"""Investigate finished clamp without changing its acceptance limits."""
from dataclasses import asdict
import importlib.util
import json
from pathlib import Path
import yaml

from cad_model_build.model_probe import NativeModelProbe, single_body
from cad_model_build.parameter_verification import verify_table, _parameter_table
from cad_model_build.snapshot_batch import SnapshotBatch, query, reset_document

root = Path("/workspace/models/basic/split_clamp_block/verify")
contract = yaml.safe_load((root / "model.expected.yml").read_text())
spec = importlib.util.spec_from_file_location("checks", root / "model.verify.py")
checks = importlib.util.module_from_spec(spec)
spec.loader.exec_module(checks)
saved = Path("/output/candidate/models/split-clamp-block/model.sc")
cases = [
    ("pad_height_mm", 3, 1252387.0405490699),
    ("rib_diameter_mm", 6, 1252600.4372193487),
    ("split_width_mm", 10, 1246693.3719407585),
    ("front_hole_diameter_mm", 14, 1250683.0146464189),
    ("front_hole_depth_mm", 4, 1250769.1999349585),
    ("rib_pitch_mm", 12, 1251673.9786194393),
    ("front_hole_pitch_mm", 96, 1251673.9786191923),
    ("groove_span_mm", 60, 1251660.261804499),
    ("groove_depth_mm", 4, 1250998.592960225),
]
rows = []
with SnapshotBatch(Path("/output"), allowed_paths=("/usr/share/fonts",)) as batch:
    engine, backend = batch.session("diagnostic")
    probe = NativeModelProbe(saved, engine, backend, contract, None)
    for name, value, target in [("nominal", None, contract["bodies"][0]["volume_mm3"]), *cases]:
        row = {"case": name, "value": value, "expected_volume_mm3": target}
        try:
            if value is None:
                reset_document(engine, backend)
                query(backend, "doc.open", {"path": str(saved)})
                verify_table(_parameter_table(backend), contract["parameters"], [])
                body = single_body([asdict(b) for b in engine.measure()], backend, 0.01)
            else:
                body = probe.edit(name, value)
            row.update(volume_mm3=body.volume, volume_error_mm3=body.volume-target,
                       bounds=[body.minimum, body.maximum],
                       volume_pass=abs(body.volume-target)<=contract["tolerance_mm3"])
            rib_r = 3 if name == "rib_diameter_mm" else 2
            rib_pitch = 12 if name == "rib_pitch_mm" else 10
            hole_r = 7 if name == "front_hole_diameter_mm" else 6
            hole_pitch = 96 if name == "front_hole_pitch_mm" else 100
            hole_depth = 4 if name == "front_hole_depth_mm" else 3
            body.require_cylindrical_walls(checks._rib_walls(radius=rib_r,pitch=rib_pitch))
            body.require_cylindrical_walls(checks._hole_walls(radius=hole_r,pitch=hole_pitch,depth=hole_depth))
            row["local_wall_checks"]="passed"
            query(backend, "file.export", {"path": f"/output/{name}.step", "format":"step"})
        except Exception as exc:
            row["error"] = f"{type(exc).__name__}: {exc}"
        rows.append(row)
        print(json.dumps(row), flush=True)
Path("/output/diagnostic-results.json").write_text(json.dumps(rows, indent=2))
# Preserve failed comparisons as failures, not an accepted model.
if any(not r.get("volume_pass") or r.get("error") for r in rows):
    raise SystemExit(1)
