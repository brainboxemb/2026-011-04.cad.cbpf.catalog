"""Execute selected internal module tests and the CAD model batch."""

from __future__ import annotations

import os
from pathlib import Path
import subprocess
import sys

from cad_model_build.config import ModelConfig, ProjectConfig
from cad_model_build.pipeline import execute as execute_build

from .config import BuildSelection

from .items import PythonModule


def _run(command: list[str], *, env: dict[str, str] | None = None) -> None:
    subprocess.run(command, check=True, env=env)


def _source_env(module_root: Path) -> dict[str, str]:
    env = dict(os.environ)
    source = str((module_root / "src").resolve())
    previous = env.get("PYTHONPATH", "")
    env["PYTHONPATH"] = source + (os.pathsep + previous if previous else "")
    return env


def test_module(module: PythonModule, *, pattern: str | None = None) -> None:
    command = [
        sys.executable, "-m", "unittest", "discover",
        "-s", str(module.root / "tests"), "-v",
    ]
    if pattern is not None:
        command.extend(["-p", pattern])
    _run(command, env=_source_env(module.root))


def execute(
    *,
    repo: Path,
    project: ProjectConfig,
    selection: BuildSelection,
    namespace: str,
    modules: tuple[PythonModule, ...],
    models: tuple[ModelConfig, ...],
    qualification: bool = False,
) -> None:
    if "test" in selection.tasks:
        for module in modules:
            if selection.reason == "report-only" and module.id == "ci":
                test_module(module, pattern="test_documentation_layout.py")
            else:
                test_module(module)

    if "build" in selection.tasks and models:
        source_base_ref = None
        if os.environ.get("GITHUB_EVENT_NAME") == "pull_request":
            source_base_ref = os.environ.get("GITHUB_BASE_REF") or None
        plan = execute_build(
            repo=repo,
            project=project,
            models=models,
            selected_ids=tuple(model.id for model in models),
            namespace=namespace,
            source_ref=selection.branch,
            source_base_ref=source_base_ref,
            verification=selection.verification or "full",
            qualification=qualification,
            full_models=selection.full_models,
            selected_targets=selection.targets,
        )
        print(f"CAD build plan: {plan}", flush=True)
