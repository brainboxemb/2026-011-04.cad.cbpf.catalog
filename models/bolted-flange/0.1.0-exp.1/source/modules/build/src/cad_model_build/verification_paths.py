"""Locate and read human-authored model verification expectations."""
from math import isfinite
from pathlib import Path

import yaml

from .measurements import assembly_body_expectations


class _ExpectationLoader(yaml.SafeLoader):
    """Reject duplicate keys rather than silently discarding an assertion."""


def _unique_mapping(loader, node):
    result = {}
    for key_node, value_node in node.value:
        key = loader.construct_object(key_node)
        if not isinstance(key, str):
            raise ValueError("Expectation mapping keys must be strings")
        if key in result:
            raise ValueError(f"Duplicate expectation key: {key}")
        result[key] = loader.construct_object(value_node)
    return result


_ExpectationLoader.add_constructor(
    yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, _unique_mapping
)

_REQUIRED = {"tolerance_mm", "tolerance_mm3"}
_OPTIONAL = {
    "bodies", "unordered_bodies", "assembly", "parameters", "forbidden_parameters",
    "model_checks", "reference_step", "edits", "edit", "edited_reopen",
    "holes", "native_commands", "cylindrical_walls", "conical_faces",
    "planar_faces", "presentation", "appearance", "joint_motion",
}


def load_expectations(path: Path) -> dict:
    """Load the documented YAML contract; fail on ambiguous or unknown fields."""
    try:
        contract = yaml.load(path.read_text(encoding="utf-8"), Loader=_ExpectationLoader)
        if not isinstance(contract, dict) or not _REQUIRED <= contract.keys():
            raise ValueError("Expected tolerance_mm and tolerance_mm3")
        unknown = set(contract) - _REQUIRED - _OPTIONAL
        if unknown:
            raise ValueError(f"Unknown expectation fields: {sorted(unknown)}")
        for field in ("tolerance_mm", "tolerance_mm3"):
            value = contract[field]
            if type(value) not in (int, float) or not isfinite(value) or value < 0:
                raise ValueError(f"{field} must be a finite nonnegative number")
        if "bodies" not in contract:
            assembly = contract.get("assembly")
            if contract.get("unordered_bodies") is not True or not isinstance(assembly, dict):
                raise ValueError("Expected bodies or complete unordered assembly")
            contract["bodies"] = assembly_body_expectations(assembly.get("placements"))
        if not isinstance(contract["bodies"], list) or not contract["bodies"]:
            raise ValueError("bodies must be a nonempty list")
        for field in ("unordered_bodies", "model_checks"):
            if field in contract and type(contract[field]) is not bool:
                raise ValueError(f"{field} must be a boolean")
        return contract
    except (OSError, ValueError, yaml.YAMLError) as exc:
        raise RuntimeError(f"Invalid verification contract {path}: {exc}") from exc


def verification_path(source: Path, suffix: str) -> Path:
    """Map a CBPF entrypoint to the corresponding owner-local test file."""
    if suffix not in (".expected.yml", ".verify.py"):
        raise ValueError(f"Unknown verification sidecar suffix: {suffix}")
    source = source.resolve()
    model_dir = next((parent for parent in source.parents
                      if parent.name == "cbpf" and (parent.parent / "ci.yml").is_file()), None)
    if model_dir is None:
        raise RuntimeError(f"CBPF source has no model owner: {source}")
    target = model_dir.parent / "verify" / source.relative_to(model_dir)
    for old in (source.with_suffix(".expected.json"), source.with_suffix(".expected.yml"),
                source.with_suffix(".verify.py"), target.with_suffix(".expected.json")):
        if old.exists():
            raise RuntimeError(f"Obsolete verification file: {old}; use verify/*.expected.yml or *.verify.py")
    return target.with_suffix(suffix)
