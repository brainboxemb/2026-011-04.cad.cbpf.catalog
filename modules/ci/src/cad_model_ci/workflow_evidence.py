"""Declare retained CI evidence paths; Actions handles artifact transport."""
from __future__ import annotations

import argparse
from pathlib import Path
import re
import subprocess


_MODEL_REPORTS = (
    "build/*/models/*/*verification*.json",
    "build/*/models/*/measurements.json",
    "build/*/models/*/parameter-baseline.json",
    "build/*/models/*/model-checks.json",
    "build/*/models/*/reference-comparison.json",
    "build/*/models/*/joint-baseline.json",
)
_PERFORMANCE_REPORTS = (
    "build/*/performance.json",
    "build/*/host-performance.json",
    "build/*/native-batch-sessions.json",
)
_DRAWING_REPORT = "build/*/models/*/drawing-artifacts.json"


def evidence_paths() -> dict[str, tuple[str, ...]]:
    """Preserve the accepted archive path patterns for every CI evidence type."""
    return {
        "performance": (*_PERFORMANCE_REPORTS, "build/*/verification-report.md",
                        "build/*/build-plan.json", *_MODEL_REPORTS, _DRAWING_REPORT),
        "verification": ("build/*/build-plan.json", "build/*/verification-report.md",
                         *_MODEL_REPORTS, _DRAWING_REPORT, "build/*/models/*/drawings/**"),
        "qualification": ("build/qualification-selection.json", "build/*/build-plan.json",
                          *_PERFORMANCE_REPORTS, "build/*/verification-report.md",
                          *_MODEL_REPORTS),
    }


def write_outputs(repo: Path, destination: Path) -> None:
    """Emit the checked-out SHA and multiline path inputs without staging copies."""
    source = subprocess.check_output(
        ["git", "-C", str(repo), "rev-parse", "HEAD"], text=True).strip()
    if not re.fullmatch(r"[0-9a-f]{40}", source):
        raise ValueError("CI evidence requires an exact source commit")
    with destination.open("a", encoding="utf-8") as output:
        output.write(f"sha={source}\n")
        for name, paths in evidence_paths().items():
            output.write(f"{name}_paths<<CAD_EVIDENCE\n")
            output.write("\n".join(paths) + "\nCAD_EVIDENCE\n")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--github-output", type=Path, required=True)
    args = parser.parse_args(argv)
    write_outputs(Path.cwd(), args.github_output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
