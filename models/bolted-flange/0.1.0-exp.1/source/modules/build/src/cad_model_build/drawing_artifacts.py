"""Materialize authored native drawing intent in the already-open design session."""
from __future__ import annotations

import json
from pathlib import Path
import re


MANIFEST = "drawing-artifacts.json"
_FORMATS = {"path": (".pdf", b"%PDF-"), "preview": (".png", b"\x89PNG\r\n\x1a\n"),
            "inspect": (".json", None)}


def _verify_artifacts(root: Path, row: dict) -> None:
    stem = None
    for field, (suffix, magic) in _FORMATS.items():
        relative = Path(row[field])
        if (len(relative.parts) != 2 or relative.parts[0] != "drawings"
                or relative.suffix != suffix
                or not re.fullmatch(r"[A-Za-z0-9._-]+", relative.stem)
                or relative.stem in {".", ".."}):
            raise RuntimeError("Invalid native drawing artifact path")
        if stem is not None and stem != relative.stem:
            raise RuntimeError("Inconsistent native drawing artifact names")
        stem = relative.stem
        path = root / relative
        if not path.is_file() or path.stat().st_size == 0:
            raise RuntimeError(f"Missing native drawing artifact: {path}")
        if magic is not None:
            with path.open("rb") as stream:
                if stream.read(len(magic)) != magic:
                    raise RuntimeError(f"Invalid native drawing format: {path}")
        else:
            inspection = json.loads(path.read_text(encoding="utf-8"))
            if not isinstance(inspection, dict) or not inspection.get("sheets"):
                raise RuntimeError("Native drawing inspection contains no sheets")


def export_declared_drawings(engine, model, root: Path) -> None:
    """Create, inspect and export final drawings before saving the native model."""
    declarations = model.drawings
    if not declarations:
        return
    stems = [drawing.artifact_stem for drawing in declarations]
    if any(not isinstance(stem, str) or not re.fullmatch(r"[A-Za-z0-9._-]+", stem)
           or stem in {".", ".."} for stem in stems):
        raise RuntimeError("Invalid native drawing artifact name")
    if len(set(stems)) != len(stems):
        raise RuntimeError("Duplicate native drawing artifact name")
    (root / "drawings").mkdir(parents=True, exist_ok=True)
    records = []
    for declaration in declarations:
        drawing = engine.create_drawing(model, name=declaration.name)
        stem = declaration.artifact_stem
        inspection = engine.inspect_drawing(drawing)
        row = {"name": declaration.name, "origin": "cbpf-native",
               "path": f"drawings/{stem}.pdf",
               "preview": f"drawings/{stem}.png",
               "inspect": f"drawings/{stem}.json"}
        for field in ("path", "preview"):
            engine.export(drawing, root / row[field])
        (root / row["inspect"]).write_text(json.dumps(inspection, indent=2) + "\n",
                                         encoding="utf-8")
        _verify_artifacts(root, row)
        records.append(row)
    (root / MANIFEST).write_text(json.dumps(records, indent=2) + "\n", encoding="utf-8")


def attach_drawing_artifacts(output_root: Path, plan: dict) -> None:
    """Attach verified per-variant manifests after all isolated workers finish."""
    for row in plan["models"]:
        relative_root = Path(row["commands"]).parent
        root = output_root / relative_root
        manifest = root / MANIFEST
        if not manifest.is_file():
            continue
        records = json.loads(manifest.read_text(encoding="utf-8"))
        if not isinstance(records, list) or not records:
            raise RuntimeError("Invalid native drawing manifest")
        names = set()
        paths = set()
        for drawing in records:
            if drawing["name"] in names:
                raise RuntimeError("Duplicate native drawing manifest name")
            names.add(drawing["name"])
            _verify_artifacts(root, drawing)
            for field in _FORMATS:
                relative = (relative_root / drawing[field]).as_posix()
                if relative in paths:
                    raise RuntimeError("Duplicate native drawing output path")
                paths.add(relative)
                drawing[field] = relative
        row["drawings"] = records
