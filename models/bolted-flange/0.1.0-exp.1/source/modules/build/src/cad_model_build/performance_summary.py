"""Render current build performance evidence without changing geometry gates."""
from __future__ import annotations

import argparse
from collections import defaultdict
import json
from pathlib import Path


def _load(path):
    return json.loads(path.read_text(encoding="utf-8")) if path.is_file() else None


def render(root: Path) -> str:
    """Summarize only current candidate reports, never published historical data."""
    scopes = sorted({p.parent for pattern in ("*/performance.json", "*/host-performance.json")
                     for p in root.glob(pattern)})
    if not scopes:
        return ""
    lines = ["## CAD performance", "",
             "Phase and RPC times are inclusive; in parallel, summed worker times overlap.", ""]
    for scope in scopes:
        native = _load(scope / "performance.json")
        host = _load(scope / "host-performance.json")
        sessions = _load(scope / "native-batch-sessions.json")
        lines.extend([f"### Scope: {scope.name}", ""])
        if host is not None:
            if "verification" in host:
                lines.extend([f"Verification profile: **{host['verification']}**.", ""])
            lines.extend([f"Total build pipeline time: **{host['elapsed_seconds']:.2f} s**; "
                          f"status: **{host['status']}**.", "",
                          "| Build pipeline phase | Seconds |", "|---|---:|"])
            for name, row in host["phases"].items():
                lines.append(f"| {name} | {row['elapsed_seconds']:.2f} |")
            lines.append("")
            failure = host.get("failure")
            if failure is not None:
                lines.extend([f"Failed build pipeline stage: `{failure['stage']}` "
                              f"(`{failure['type']}`).", ""])
            if "prepare_runtime" in host["phases"]:
                lines.extend(["Runtime preparation is wall time; wheel, image pull and inspection "
                              "are included and may overlap.", ""])
            image = host.get("runtime_image")
            if image is not None:
                lines.extend([f"Local runtime image: `{image['id']}`.", ""])
                if image["repo_digests"]:
                    lines.extend(["Repository digests: " + ", ".join(
                        f"`{digest}`" for digest in image["repo_digests"]), ""])
        if native is None:
            continue
        models = native["models"]
        workers = native.get("actual_workers", len(native.get("workers", [])) or 1)
        process_count = len(sessions["process_starts"]) if sessions else "unknown"
        lines.extend([f"CAD build and verification time: **{native['elapsed_seconds']:.2f} s**; "
                      f"status: **{native['status']}**; workers: **{workers}**; "
                      f"SolidCraft process starts: **{process_count}**; variants: **{len(models)}**.", "",
                      f"Source: `{native['source_sha']}`", ""])
        weights = native.get("scheduling_weights")
        if weights is not None:
            missing = weights.get("missing_variants", [])
            scheduled_count = weights["covered_variants"] + len(missing)
            lines.extend([f"Scheduling weights: **{weights['covered_variants']}/{scheduled_count}** "
                          "variants covered.", ""])
            if missing:
                lines.extend(["Missing scheduling hints: " + ", ".join(f"`{v}`" for v in missing), ""])
        worker_rows = [row for row in native.get("workers", []) if "worker" in row]
        if worker_rows:
            lines.extend(["| Worker | Variants | Estimated s | Actual s | Result |",
                          "|---|---:|---:|---:|---|"])
            for row in worker_rows:
                estimated = row.get("estimated_seconds")
                actual = row.get("elapsed_seconds")
                result = ("failed" if row.get("error") or row.get("returncode") not in (0, None)
                          else "passed" if row.get("returncode") == 0 else "unknown")
                estimated_text = f"{estimated:.2f}" if estimated is not None else "—"
                actual_text = f"{actual:.2f}" if actual is not None else "—"
                lines.append(f"| {row['worker']} | {len(row.get('variants', []))} | "
                             f"{estimated_text} | {actual_text} | {result} |")
            lines.append("")
        lines.extend(["| Model | Seconds | Edits | Ray RPCs | Rays | Face RPCs |",
                      "|---|---:|---:|---:|---:|---:|"])
        totals = defaultdict(lambda: {"count": 0, "items": 0, "elapsed_seconds": 0.0})
        phases = defaultdict(lambda: {"count": 0, "elapsed_seconds": 0.0, "failures": 0})
        for model in sorted(models, key=lambda row: -row["elapsed_seconds"]):
            for name, row in model.get("phases", {}).items():
                for key in ("count", "elapsed_seconds", "failures"):
                    phases[name][key] += row[key]
            rpc = model["direct_rpc"]
            for name, values in rpc.items():
                for key in ("count", "items", "elapsed_seconds"):
                    totals[name][key] += values.get(key, 0)
            lines.append(f"| {model['id']} | {model['elapsed_seconds']:.2f} | "
                         f"{rpc.get('parameters.change', {}).get('count', 0)} | "
                         f"{rpc.get('view.pick', {}).get('count', 0)} | "
                         f"{rpc.get('view.pick', {}).get('items', 0)} | "
                         f"{rpc.get('model.faces', {}).get('count', 0)} |")
        if phases:
            lines.extend(["", "Recorded model phases (inclusive worker seconds; not additive wall time).", "",
                          "| Model phase | Calls | Failures | Total seconds |",
                          "|---|---:|---:|---:|"])
            for name, row in sorted(phases.items(), key=lambda item: (-item[1]["elapsed_seconds"], item[0])):
                lines.append(f"| {name} | {row['count']} | {row['failures']} | "
                             f"{row['elapsed_seconds']:.2f} |")
        lines.extend(["", "Direct RPC timings cover catalog-issued SolidCraft calls only. "
                      "Individual commands inside model generation (execute_model) are not measured here.", "",
                      "| Direct SolidCraft RPC | Calls | Total seconds |",
                      "|---|---:|---:|"])
        for name, row in sorted(totals.items(), key=lambda item: -item[1]["elapsed_seconds"]):
            lines.append(f"| {name} | {row['count']} | {row['elapsed_seconds']:.2f} |")
        lines.append("")
        if native.get("environment"):
            env = native["environment"]
            lines.extend([f"CPU: {env.get('cpu_model') or 'unknown'}; affinity: "
                          f"{env.get('cpu_affinity')}; CPU limit: {env.get('cgroup_cpu_max')}.", ""])
    return "\n".join(lines) + "\n"


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, required=True)
    parser.add_argument("--summary", type=Path, required=True)
    parser.add_argument("--github-output", type=Path, required=True)
    args = parser.parse_args(argv)
    text = render(args.root)
    reports = sorted(args.root.glob("*/verification-report.md"))
    if reports:
        text += "\n" + "\n".join(path.read_text(encoding="utf-8") for path in reports)
    with args.github_output.open("a", encoding="utf-8") as output:
        output.write(f"available={'true' if text else 'false'}\n")
    if text:
        with args.summary.open("a", encoding="utf-8") as out:
            out.write(text)
        print(text, flush=True)


if __name__ == "__main__":
    main()
