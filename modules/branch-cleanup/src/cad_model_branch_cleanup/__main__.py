"""CLI for automatic post-merge cleanup, inventory and reconciliation."""

from __future__ import annotations

import argparse
import json
import os
from pathlib import Path

from .config import load_config
from .github import GitHubClient
from .service import inventory, post_merge_cleanup, retire, sweep


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repository", required=True)
    sub = parser.add_subparsers(dest="command", required=True)
    post = sub.add_parser("post-merge")
    post.add_argument("--head", required=True)
    post.add_argument("--head-sha", required=True)
    post.add_argument("--base", required=True)
    post.add_argument("--head-repository", required=True)
    post.add_argument("--merged", action="store_true")
    sub.add_parser("sweep")
    sub.add_parser("sweep-integrated")
    sub.add_parser("audit")
    sub.add_parser("retire")
    args = parser.parse_args()
    token = os.environ.get("GH_TOKEN")
    if not token:
        raise RuntimeError("GH_TOKEN is required")
    root = Path.cwd()
    config = load_config(root)
    client = GitHubClient(args.repository, token, root)

    if args.command == "post-merge":
        changed = post_merge_cleanup(client, head=args.head, head_sha=args.head_sha,
                                     base=args.base,
                                     same_repository=args.head_repository == args.repository,
                                     merged=args.merged, config=config)
        print("deleted" if changed else "kept")
        return
    if args.command == "audit":
        for row in inventory(client, config=config):
            print(json.dumps(row, sort_keys=True))
        return
    def report(row):
        print(json.dumps(row, sort_keys=True), flush=True)

    if args.command == "retire":
        # Read the event as data, never interpolate its comment into a shell.
        event = json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_text(encoding="utf-8"))
        retire(client, body=event["comment"]["body"], config=config, report=report)
        return
    sweep(client, config=config, report=report, archive_rejected=args.command == "sweep")


if __name__ == "__main__":
    main()
