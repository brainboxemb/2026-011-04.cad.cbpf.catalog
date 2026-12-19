"""Classify and retire temporary branches without losing unmerged commits."""

from __future__ import annotations

import re

from .config import CleanupConfig
from .github import GitHubError
from .policy import eligible_post_merge, is_temporary, merge_targets


def classify(client, *, branch: str, sha: str, config: CleanupConfig) -> dict:
    """Describe the current branch; an old PR is not proof of its current head."""
    prs = client.pull_requests(branch)
    open_prs = [row for row in prs if row["state"] == "open"]
    closed = [row for row in prs if row["state"] == "closed"
              and (row.get("head", {}).get("repo") or {}).get("full_name") == client.repository
              and row.get("base", {}).get("ref") in merge_targets(branch, config)]
    merged = [row for row in closed if row.get("merged_at")]
    exact = [row for row in merged if row["head"].get("sha") == sha]
    rejected = [row for row in closed if not row.get("merged_at")
                and row["head"].get("sha") == sha]
    open_base = client.has_open_base_pr(branch)
    if open_prs or open_base:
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
            "integrated_prs": sorted(row["number"] for row in exact),
            "archive_eligible": status == "closed-unmerged" and bool(rejected),
            "open_base": open_base}


def inventory(client, *, config: CleanupConfig) -> tuple[dict, ...]:
    return tuple(classify(client, branch=branch, sha=sha, config=config)
                 for branch, sha in sorted(client.branch_heads().items())
                 if is_temporary(branch, config))


def _remove_if_integrated(client, *, branch: str, sha: str,
                          config: CleanupConfig) -> bool:
    # Re-read branch and PRs; Git lease protects the final ref race.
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


def _archive_if_inactive(client, *, branch: str, sha: str,
                         config: CleanupConfig, explicit: bool = False) -> str | None:
    if not is_temporary(branch, config) or client.branch_head(branch) != sha:
        return None
    row = classify(client, branch=branch, sha=sha, config=config)
    if row["status"] in {"active", "integrated"}:
        return None
    if not explicit and not row["archive_eligible"]:
        return None
    return client.archive_branch(branch, sha)


def sweep(client, *, config: CleanupConfig, report=None, archive_rejected: bool = True) -> tuple[str, ...]:
    """Remove integrated heads and archive exact rejected heads; keep others."""
    removed, failures = [], []
    for row in inventory(client, config=config):
        if report is not None:
            report(row)
        branch, sha = row["branch"], row["sha"]
        if row["status"] != "integrated" and not (archive_rejected and row["archive_eligible"]):
            continue
        try:
            if row["status"] == "integrated":
                changed = _remove_if_integrated(client, branch=branch, sha=sha, config=config)
                outcome = {"status": "deleted" if changed else "kept-changed"}
            else:
                tag = _archive_if_inactive(client, branch=branch, sha=sha, config=config)
                changed = tag is not None
                outcome = {"status": "archived" if changed else "kept-changed",
                           "archive": tag}
            if changed:
                removed.append(branch)
        except GitHubError as exc:
            failures.append(branch)
            outcome = {"status": "failed", "error": str(exc)}
        if report is not None:
            report({**row, **outcome})
    if failures:
        raise GitHubError(f"cleanup failed for {len(failures)} branch(es): {', '.join(failures)}")
    return tuple(removed)


def retirement_request(body: str, *, config: CleanupConfig) -> tuple[tuple[str, str], ...]:
    """Parse an explicit owner request before performing any Git writes."""
    lines = body.strip().splitlines()
    if not lines or lines[0] != "/retire-branches":
        raise ValueError("expected /retire-branches followed by branch SHA pairs")
    entries, seen = [], set()
    for line in lines[1:]:
        fields = line.split()
        if len(fields) != 2:
            raise ValueError("each retirement line requires exactly one branch and full SHA")
        branch, sha = fields
        if (branch in seen or not is_temporary(branch, config)
                or not re.fullmatch(r"[0-9a-f]{40}", sha)):
            raise ValueError(f"invalid retirement identity: {branch}")
        seen.add(branch)
        entries.append((branch, sha))
    if not entries:
        raise ValueError("retirement request is empty")
    return tuple(entries)


def retire(client, *, body: str, config: CleanupConfig, report=None) -> tuple[str, ...]:
    """Archive explicitly selected inactive heads; refuse stale or active refs."""
    entries = retirement_request(body, config=config)
    removed, failures = [], []
    for branch, sha in entries:
        row = {"branch": branch, "sha": sha}
        try:
            current = client.branch_head(branch)
            if current is None:
                outcome = {"status": "already-absent"}
            elif current != sha:
                raise GitHubError("requested branch head moved")
            else:
                tag = _archive_if_inactive(client, branch=branch, sha=sha,
                                           config=config, explicit=True)
                if tag is None:
                    raise GitHubError("branch is active, integrated or changed")
                removed.append(branch)
                outcome = {"status": "archived", "archive": tag}
        except GitHubError as exc:
            failures.append(branch)
            outcome = {"status": "failed", "error": str(exc)}
        if report is not None:
            report({**row, **outcome})
    if failures:
        raise GitHubError(f"retirement refused for {', '.join(failures)}")
    return tuple(removed)
