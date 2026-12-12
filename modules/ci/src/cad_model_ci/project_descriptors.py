"""Check catalog project descriptors against the existing CI inventory.

This checks the catalog convention, not Remote's execution or import resolver.
"""
from pathlib import Path
import os

import yaml

from .config import ConfigError


class _UniqueLoader(yaml.SafeLoader):
    def construct_mapping(self, node, deep=False):
        result = super().construct_mapping(node, deep=deep)
        if len(result) != len(node.value):
            raise ConfigError("duplicate project descriptor key")
        return result


def _public_entries(model):
    return [variant.source for variant in model.variants
            if not variant.qualification_only
            and variant.source.parts[0] == "cbpf"]


def _import_paths(model, owners):
    """Use local files and declared transitive model dependencies in CI order."""
    base = model.root / "cbpf"
    dependencies = set()

    def visit(owner):
        for dependency in owner.dependencies:
            if dependency not in dependencies:
                dependencies.add(dependency)
                visit(owners[dependency])

    visit(model)
    paths = {owners[identity].root / "cbpf" for identity in dependencies}
    if dependencies or len(list(base.glob("*.py"))) > 1:
        paths.add(base)
    return [Path(os.path.relpath(path, base)).as_posix()
            for path in sorted(paths, key=lambda p: p.as_posix())]


def validate_project_descriptors(repo, models):
    """Require one descriptor for every CBPF owner, including parked owners."""
    owners = {model.id: model for model in models}
    root = repo.resolve()
    for model in models:
        sources = _public_entries(model)
        if not sources:
            continue
        base = model.root / "cbpf"
        path = base / "proj.yml"
        try:
            if not path.is_file() or path.is_symlink() or path.resolve() != path.absolute():
                raise ConfigError("expected regular proj.yml")
            if path.stat().st_size > 64 * 1024:
                raise ConfigError("descriptor exceeds 64 KiB")
            data = yaml.load(path.read_text(encoding="utf-8"), Loader=_UniqueLoader)
            if not isinstance(data, dict):
                raise ConfigError("expected descriptor mapping")
            expected = [source.relative_to("cbpf").as_posix() for source in sources]
            schema = 1 if len(expected) == 1 else 2
            fields = {"schema", "import_paths", "entry" if schema == 1 else "targets"}
            if set(data) != fields or type(data["schema"]) is not int or data["schema"] != schema:
                raise ConfigError("invalid catalog project schema")
            if schema == 1:
                entries = [data["entry"]]
            else:
                targets = data["targets"]
                if not isinstance(targets, list) or not 1 <= len(targets) <= 128:
                    raise ConfigError("invalid named targets")
                names, entries = [], []
                for target in targets:
                    if not isinstance(target, dict) or set(target) != {"name", "entry"}:
                        raise ConfigError("invalid target")
                    name = target["name"]
                    if (not isinstance(name, str) or not name or name.strip() != name
                            or len(name.encode("utf-8")) > 128
                            or any(ord(char) < 32 or ord(char) == 127 for char in name)):
                        raise ConfigError("invalid target name")
                    names.append(name.casefold())
                    entries.append(target["entry"])
                if len(names) != len(set(names)):
                    raise ConfigError("duplicate target names")
            if entries != expected or len(set(expected)) != len(expected):
                raise ConfigError("targets must match public CI entries in order")
            for entry in expected:
                target = base / entry
                if (not target.is_file() or target.resolve() != target.absolute()
                        or target.suffix != ".py" or not target.resolve().is_relative_to(root)):
                    raise ConfigError("invalid target file")
            imports = _import_paths(model, owners)
            if data["import_paths"] != imports:
                raise ConfigError("imports must match local and declared dependency directories")
            for entry in imports:
                folder = (base / entry).resolve()
                if not folder.is_dir() or not folder.is_relative_to(root):
                    raise ConfigError("invalid import directory")
        except (OSError, UnicodeError, yaml.YAMLError, ConfigError) as exc:
            raise ConfigError(f"{path}: {exc}") from exc
