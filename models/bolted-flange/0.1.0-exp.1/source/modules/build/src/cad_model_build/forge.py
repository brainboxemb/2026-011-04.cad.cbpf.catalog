"""Prepare the CBPF package from the catalog's exact source pin."""

from __future__ import annotations

from pathlib import Path
import subprocess
import sys
import re

from .config import BuildConfigError, ForgePin


def build_wheel(pin: ForgePin, wheel_dir: Path) -> Path:
    if (pin.repository != "brainboxemb/lib.py.cad.cbpf"
            or not re.fullmatch(r"[0-9a-f]{40}", pin.version)
            or not re.fullmatch(r"step[0-9]{4}", pin.snapshot or "")):
        raise BuildConfigError("CBPF requires an exact snapshot and commit SHA")
    wheel_dir.mkdir(parents=True, exist_ok=True)
    subprocess.run(
        [
            sys.executable, "-m", "pip", "wheel",
            "--disable-pip-version-check", "--no-deps",
            "--wheel-dir", str(wheel_dir),
            f"git+https://github.com/{pin.repository}.git@{pin.version}",
        ],
        check=True,
    )
    wheels = tuple(wheel_dir.glob("cbpf-*.whl"))
    if len(wheels) != 1:
        raise RuntimeError(f"expected one CBPF wheel, found {len(wheels)}")
    return wheels[0]
