"""Read-only EXP demonstration using the actual durable CAD build."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import tempfile

from .scope_package import make_package, replace_scope, verify_package


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--site", type=Path, required=True)
    parser.add_argument("--manifest", type=Path, required=True)
    parser.add_argument("--build-root", type=Path, required=True)
    parser.add_argument("--renderer", required=True)
    args = parser.parse_args(argv)
    plan_path = args.build_root / "exp/build-plan.json"
    plan = json.loads(plan_path.read_text(encoding="utf-8"))
    build = subprocess.check_output(
        ["git", "-C", str(args.build_root), "rev-parse", "HEAD"], text=True).strip()
    if plan["namespace"] != "exp" or plan["source_ref"] != "exp":
        raise RuntimeError("expected durable EXP CAD output")
    expected = {"scope": "exp", "review": None, "source": plan["source_sha"],
                "renderer": args.renderer, "build": build,
                "plan_sha256": hashlib.sha256(plan_path.read_bytes()).hexdigest()}
    # The producer checks its own renderer evidence. The generic publisher
    # treats that file as opaque content; it is not part of the transfer schema.
    evidence = json.loads((args.site / "pages-build.json").read_text(encoding="utf-8"))
    for key, wanted in {
            "namespace": "exp", "source_commit": expected["source"],
            "renderer_commit": expected["renderer"], "build_commit": expected["build"],
            "plan_source_sha": expected["source"],
            "plan_sha256": expected["plan_sha256"]}.items():
        if evidence.get(key) != wanted:
            raise RuntimeError(f"renderer evidence differs: {key}")
    manifest = make_package(args.site, expected)
    args.manifest.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n",
                             encoding="utf-8")
    with tempfile.TemporaryDirectory(prefix="pages-pilot-") as tmp:
        target = Path(tmp)
        for folder in ("", "dev", "test", "exp"):
            directory = target / folder
            directory.mkdir(exist_ok=True)
            (directory / "index.html").write_text("previous " + folder, encoding="utf-8")
        (target / "exp/old.txt").write_text("stale", encoding="utf-8")
        before = {folder: (target / folder / "index.html").read_bytes()
                  for folder in ("", "dev", "test")}
        replace_scope(args.site, manifest, expected, target)
        verify_package(target / "exp", manifest, expected)
        if (target / "exp/old.txt").exists() or any(
                (target / folder / "index.html").read_bytes() != content
                for folder, content in before.items()):
            raise RuntimeError("scope-local replacement failed")
    print(f"EXP renderer {args.renderer}; CAD source {expected['source']}; "
          f"{len(manifest['files'])} static files verified. No remote writes.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
