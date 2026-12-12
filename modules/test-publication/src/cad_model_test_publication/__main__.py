"""CLI for the trusted TEST publisher."""
from __future__ import annotations

import argparse
import os
from pathlib import Path

from cad_model_ci.config import load_project
from .policy import review_request, stage_review_candidate


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("review-request", "stage-review-candidate"))
    parser.add_argument("--pr", type=int)
    parser.add_argument("--run", type=int)
    parser.add_argument("--attempt", type=int)
    parser.add_argument("--sha")
    parser.add_argument("--candidate-repo", type=Path)
    parser.add_argument("--artifact", type=Path)
    parser.add_argument("--branch")
    args = parser.parse_args(argv)
    repo = Path.cwd()
    if args.command == "review-request":
        outputs = review_request(project=load_project(repo),
                                 repository=os.environ["GITHUB_REPOSITORY"],
                                 token=os.environ["GH_TOKEN"], pr_number=args.pr,
                                 run_id=args.run, attempt=args.attempt, sha=args.sha or "")
        for key, value in outputs.items():
            print(f"{key}={value}")
    else:
        if not all((args.candidate_repo, args.artifact, args.branch, args.sha)):
            parser.error("stage-review-candidate needs candidate repo, artifact, branch and SHA")
        stage_review_candidate(publisher=repo, repo=args.candidate_repo,
                               artifact=args.artifact, branch=args.branch, sha=args.sha)


if __name__ == "__main__":
    main()
