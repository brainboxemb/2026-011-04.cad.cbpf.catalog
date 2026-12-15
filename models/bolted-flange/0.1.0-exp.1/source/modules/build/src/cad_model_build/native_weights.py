"""Refresh scheduling hints from two successful exact-source native profiles.

This tool does not update qualification evidence or change test selection.
"""
from __future__ import annotations

import argparse
import json
import math
from pathlib import Path
import re


def _variant_weights(profile, mode):
    if (profile.get("schema") != 1 or profile.get("status") != "passed"
            or profile.get("verification") != mode):
        raise ValueError(f"Expected a successful {mode} native profile")
    rows = profile.get("models")
    if not isinstance(rows, list) or not rows:
        raise ValueError("Empty native profile inventory")
    result = {}
    for row in rows:
        variant = row.get("id")
        elapsed = row.get("elapsed_seconds")
        if (not isinstance(variant, str)
                or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*", variant)
                or variant in result or row.get("status") != "passed"
                or type(elapsed) not in (int, float)
                or not math.isfinite(elapsed) or elapsed <= 0):
            raise ValueError("Invalid native variant evidence")
        result[variant] = max(0.001, round(elapsed, 3))
    return dict(sorted(result.items()))


def refresh_weights(full, baseline, *, source_run, baseline_source_run):
    """Use only the same toolchain, exact source and identical case inventory."""
    if any(type(run) is not int or run < 1 for run in (source_run, baseline_source_run)):
        raise ValueError("Invalid evidence run identity")
    source = full.get("source_sha")
    if (not isinstance(source, str) or not re.fullmatch(r"[0-9a-f]{40}", source)
            or source != baseline.get("source_sha")):
        raise ValueError("Native profiles have different or invalid source SHAs")
    for key in ("forge", "solidcraft"):
        if (not isinstance(full.get(key), dict) or not full[key]
                or full[key] != baseline.get(key)):
            raise ValueError(f"Native profiles have different {key} configuration")
    full_weights = _variant_weights(full, "full")
    baseline_weights = _variant_weights(baseline, "baseline")
    if full_weights.keys() != baseline_weights.keys():
        raise ValueError("Native profile inventories differ")
    return {"schema": 1, "source_run": source_run,
            "baseline_source_run": baseline_source_run, "source_sha": source,
            "forge": full["forge"], "solidcraft": full["solidcraft"],
            "variant_seconds": full_weights, "baseline_variant_seconds": baseline_weights}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full", type=Path, required=True)
    parser.add_argument("--baseline", type=Path, required=True)
    parser.add_argument("--full-run", type=int, required=True)
    parser.add_argument("--baseline-run", type=int, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args(argv)
    data = refresh_weights(json.loads(args.full.read_text(encoding="utf-8")),
                           json.loads(args.baseline.read_text(encoding="utf-8")),
                           source_run=args.full_run, baseline_source_run=args.baseline_run)
    args.output.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
