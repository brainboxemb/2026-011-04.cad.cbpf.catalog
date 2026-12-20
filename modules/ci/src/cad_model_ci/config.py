"""Load stable project config and optional branch-local work selection."""

from __future__ import annotations

from dataclasses import dataclass
import os
from pathlib import Path
import re
import subprocess
from typing import Any

import yaml

from cad_model_build.config import ProjectConfig, load_project


class ConfigError(ValueError):
    """Repository configuration is missing or invalid."""


_ID = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]*$")


@dataclass(frozen=True)
class BuildSelection:
    branch: str
    modules: tuple[str, ...] | None
    models: tuple[str, ...] | None
    tasks: tuple[str, ...]
    output_scope: str | None = None
    verification: str | None = None
    # Internal automatic impact seeds; None retains explicit selection semantics.
    propagate_models: tuple[str, ...] | None = None
    # Directly changed owners must run full tests in an impacted regression.
    full_models: tuple[str, ...] = ()
    targets: tuple[str, ...] | None = None
    # Identity of a previously accepted request on permanent DEV.
    request_source_sha: str | None = None
    request_branch: str | None = None
    review_pr: int | None = None
    reason: str | None = None
    baseline_sha: str | None = None


def full_selection(branch: str) -> BuildSelection:
    return BuildSelection(
        branch=branch,
        modules=None,
        models=None,
        tasks=("test", "build"),
    )


def _mapping(path: Path) -> dict[str, Any]:
    try:
        value = yaml.safe_load(path.read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        raise ConfigError(f"missing config: {path}") from exc
    except yaml.YAMLError as exc:
        raise ConfigError(f"invalid YAML: {path}: {exc}") from exc
    if not isinstance(value, dict):
        raise ConfigError(f"config must be a mapping: {path}")
    return value


def _ids(value: object, field: str, path: Path) -> tuple[str, ...] | None:
    if value == "all":
        return None
    if not isinstance(value, list):
        raise ConfigError(f"{field} must be 'all' or a list: {path}")
    if not all(isinstance(item, str) and _ID.fullmatch(item) for item in value):
        raise ConfigError(f"{field} contains an invalid id: {path}")
    if len(set(value)) != len(value):
        raise ConfigError(f"{field} contains duplicate ids: {path}")
    return tuple(value)


def load_build(repo: Path, branch: str) -> BuildSelection | None:
    path = repo / "build.yml"
    if not path.is_file():
        return None

    data = _mapping(path)
    if data.get("schema") != 1:
        raise ConfigError(f"unsupported schema: {path}")

    configured_branch = data.get("branch")
    if configured_branch != branch:
        return None

    tasks = data.get("tasks")
    if (
        not isinstance(tasks, list)
        or not tasks
        or not all(isinstance(task, str) for task in tasks)
    ):
        raise ConfigError(f"tasks must be a non-empty string list: {path}")
    if len(set(tasks)) != len(tasks):
        raise ConfigError(f"tasks contains duplicates: {path}")
    unsupported = sorted(set(tasks) - {"test", "build"})
    if unsupported:
        raise ConfigError(f"unsupported task(s): {', '.join(unsupported)}")

    output_scope = None
    output = data.get("output")
    if output is not None:
        if not isinstance(output, dict) or set(output) != {"scope"}:
            raise ConfigError(f"output may contain only scope: {path}")
        output_scope = output.get("scope")
        if output_scope != "test":
            raise ConfigError(f"output.scope must be 'test': {path}")
        if "build" not in tasks:
            raise ConfigError(f"output.scope test requires the build task: {path}")

    if "qualification" in data:
        raise ConfigError(f"qualification pin overrides are unsupported; pin CBPF in ci.yml: {path}")

    verification = data.get("verification")
    if verification not in (None, "baseline", "focused", "regression", "full"):
        raise ConfigError("verification must be baseline, focused, regression or full")
    if verification is not None and "build" not in tasks:
        raise ConfigError("verification requires the build task")

    models = _ids(data.get("models"), "models", path)
    targets = None
    if "targets" in data:
        targets = _ids(data["targets"], "targets", path)
        if not targets:
            raise ConfigError("targets must be a non-empty list")
        if models != ():
            raise ConfigError("targets require models: []")
        if "build" not in tasks:
            raise ConfigError("targets require the build task")

    return BuildSelection(
        branch=branch,
        modules=_ids(data.get("modules"), "modules", path),
        models=models,
        tasks=tuple(tasks),
        targets=targets,
        request_branch=branch,
        output_scope=output_scope,
        verification=verification,
    )


def current_branch(repo: Path) -> str:
    for key in ("GITHUB_HEAD_REF", "GITHUB_REF_NAME"):
        value = os.environ.get(key, "").strip()
        if value:
            return value

    result = subprocess.run(
        ["git", "-C", str(repo), "branch", "--show-current"],
        check=True,
        capture_output=True,
        text=True,
    )
    branch = result.stdout.strip()
    if not branch:
        raise ConfigError("cannot determine current branch")
    return branch
