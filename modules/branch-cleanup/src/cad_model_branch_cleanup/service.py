"""Classify temporary branches and reconcile exact integrated heads."""

from __future__ import annotations

from .config import CleanupConfig
from .policy import eligible_post_merge, is_temporary, merge_targets


def classify(client, *, branch: str, sha: str, config: CleanupConfig) -> dict:
    """Describe the current branch without treating a reused name as proof."""
    prs = client.pull_requests(branch)
    open_prs = [row for row in prs if row["state"] == "open"]
    merged = [row for row in prs if row.get("merged_at")
              and row["state"] == "closed"
              and (row.get("head", {}).get("repo") or {}).get("full_name") == client.repository
              and row.get("base", {}).get("ref") in merge_targets(branch, config)]
    exact = [row for row in merged if row["head"].get("sha") == sha]
    if open_prs:
        status = "active"
    elif exact:
        status = "integrated"
    elif merged:
        status = "advanced-or-reused"
    elif prs:
        status = "closed-unmerged"
    else:
        status = "no-pr"
    return {"branch": branch, "sha": sha, "status": status,
            "prs": sorted(row["number"] for row in prs),
            "integrated_prs": sorted(row["number"] for row in exact)}


def inventory(client, *, config: CleanupConfig) -> tuple[dict, ...]:
    return tuple(classify(client, branch=branch, sha=sha, config=config)
                 for branch, sha in sorted(client.branch_heads().items())
                 if is_temporary(branch, config))


def _remove_if_integrated(client, *, branch: str, sha: str,
                          config: CleanupConfig) -> bool:
    # Re-read both the branch and its PRs before deleting. The Git lease
    # protects the final race in which someone advances the source ref.
    if client.branch_head(branch) != sha:
        return False
    if classify(client, branch=branch, sha=sha, config=config)["status"] != "integrated":
        return False
    client.delete_branch(branch, sha)
    return True


def post_merge_cleanup(client, *, head: str, base: str, head_sha: str,
                       same_repository: bool, merged: bool,
                       config: CleanupConfig) -> bool:
    if not eligible_post_merge(head=head, base=base, same_repository=same_repository,
                               merged=merged, config=config):
        return False
    return _remove_if_integrated(client, branch=head, sha=head_sha, config=config)


def sweep(client, *, config: CleanupConfig, report=None) -> tuple[str, ...]:
    deleted = []
    for row in inventory(client, config=config):
        if report is not None:
            report(row)
        if row["status"] == "integrated" and _remove_if_integrated(
                client, branch=row["branch"], sha=row["sha"], config=config):
            deleted.append(row["branch"])
            if report is not None:
                report({**row, "status": "deleted"})
    return tuple(deleted)
