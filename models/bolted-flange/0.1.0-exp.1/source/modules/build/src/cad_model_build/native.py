"""Launch the released SolidCraft runtime once for a complete batch."""

from __future__ import annotations

import json
from pathlib import Path
import os
import re
import subprocess

from .performance import phase


def pull_runtime(repo: Path, image: str) -> dict:
    """Acquire the configured runtime and resolve the local immutable image ID."""
    with phase("docker_pull"):
        subprocess.run(["docker", "pull", image], cwd=repo, check=True)
    with phase("docker_inspect"):
        result = subprocess.run(
            ["docker", "image", "inspect", "--format",
             '{"id":{{json .Id}},"repo_digests":{{json .RepoDigests}}}', image],
            cwd=repo, check=True, capture_output=True, text=True)
        identity = json.loads(result.stdout)
        if not isinstance(identity, dict) or set(identity) != {"id", "repo_digests"}:
            raise RuntimeError("Invalid Docker image inspection")
        image_id = identity["id"]
        digests = identity["repo_digests"]
        if (not isinstance(image_id, str)
                or not re.fullmatch(r"sha256:[0-9a-f]{64}", image_id)
                or (digests is not None and
                    (not isinstance(digests, list) or not all(
                        isinstance(digest, str)
                        and re.fullmatch(r".+@sha256:[0-9a-f]{64}", digest)
                        for digest in digests)))):
            raise RuntimeError("Invalid Docker image identity")
        return {"id": image_id, "repo_digests": sorted(digests or [])}


def run_native_batch(
    *,
    repo: Path,
    output_root: Path,
    plan_path: Path,
    forge_wheel: Path,
    image_id: str,
    solidcraft_version: str,
    allowed_paths: tuple[str, ...] = (),
) -> None:
    if allowed_paths not in ((), ("/usr/share/fonts",)):
        raise ValueError("unapproved SolidCraft allowed_paths")
    if not isinstance(image_id, str) or not re.fullmatch(r"sha256:[0-9a-f]{64}", image_id):
        raise ValueError("Docker run requires an immutable local image ID")
    container_plan = "/output/" + plan_path.relative_to(output_root).as_posix()
    pythonpath = (
        f"/forge/{forge_wheel.name}:"
        "/workspace/modules/build/src"
    )
    # Bind-mounted output must remain writable by the invoking host user.
    identity = (
        ["--user", f"{os.getuid()}:{os.getgid()}", "-e", "HOME=/tmp"]
        if os.name == "posix" else []
    )
    command = [
        "docker",
        "run",
        "--rm",
        "--pull=never",
        *identity,
        "-e",
        f"PYTHONPATH={pythonpath}",
        "-e",
        f"EXPECTED_SOLIDCRAFT_VERSION={solidcraft_version}",
        "-e",
        "SOLIDCRAFT_GPU=cpu",
        "-e",
        "CBPF_SOLIDCRAFT_ALLOWED_PATHS=" + ":".join(allowed_paths),
        "-v",
        f"{repo.resolve()}:/workspace:ro",
        "-v",
        f"{output_root.resolve()}:/output",
        "-v",
        f"{forge_wheel.parent.resolve()}:/forge:ro",
        "-w",
        "/workspace",
        image_id,
        "python",
        "-m",
        "cad_model_build.runtime",
        "--plan",
        container_plan,
    ]
    with phase("docker_run"):
        subprocess.run(command, cwd=repo, check=True)
