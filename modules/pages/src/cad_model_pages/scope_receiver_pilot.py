"""Read-only end-to-end receiver check for the current candidate's actual CI."""
from __future__ import annotations

import argparse
import re
from time import monotonic, sleep

from .scope_publish import _api, publish_run


def wait_for_ci(*, get, repository, renderer, review, timeout=180, interval=5,
                clock=monotonic, pause=sleep):
    """Wait for the exact ordinary PR CI run, never an older source or attempt."""
    prefix = f"/repos/{repository}"
    deadline = clock() + timeout
    while True:
        response = get(f"{prefix}/actions/workflows/ci.yml/runs"
                       f"?event=pull_request&head_sha={renderer}&per_page=100")
        rows = response.get("workflow_runs")
        if not isinstance(rows, list) or response.get("total_count") != len(rows):
            raise RuntimeError("incomplete exact CI run inventory")
        matches = [row for row in rows if row.get("head_sha") == renderer
                   and row.get("event") == "pull_request"
                   and any(pr.get("number") == review for pr in row.get("pull_requests", []))]
        if len(matches) > 1:
            raise RuntimeError("ambiguous exact CI runs")
        if matches and matches[0].get("status") == "completed":
            return matches[0]
        if clock() >= deadline:
            raise RuntimeError("exact CI run did not complete within the bounded pilot")
        pause(interval)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repository", required=True)
    parser.add_argument("--renderer", required=True)
    parser.add_argument("--review", type=int, required=True)
    args = parser.parse_args(argv)
    if (not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", args.repository)
            or not re.fullmatch(r"[0-9a-f]{40}", args.renderer) or args.review < 1):
        raise RuntimeError("invalid pilot identity")
    run = wait_for_ci(get=_api, repository=args.repository, renderer=args.renderer,
                      review=args.review)
    identity = publish_run(repository=args.repository, run_id=run["id"],
                           attempt=run["run_attempt"], renderer=args.renderer,
                           execute=False)
    if not identity or (identity["scope"], identity["review"]) != ("test", args.review):
        raise RuntimeError("ordinary CI did not produce the authorized TEST package")
    print(f"Actual CI {run['id']} attempt {run['run_attempt']} passed static receiver dry-run",
          flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
