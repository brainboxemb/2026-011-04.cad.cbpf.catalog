"""Maintain the TEST landing page and retire closed published reviews.

Only the trusted publisher calls this module on its disposable Git checkout.
PR metadata comes from GitHub, not from candidate HTML or model configuration.
"""
from __future__ import annotations

import html
import json
from pathlib import Path
import re
import shutil

from .scope_package import RECEIPT, destination_parts


class ReviewIndexError(RuntimeError):
    """The review inventory cannot be safely reconciled."""


def reconcile_test(*, root: Path, repository: str, get_review) -> tuple[int, ...]:
    """Refresh the TEST index and remove only receipt-owned closed reviews.

    get_review(number) must return the current GitHub PR response or raise.
    Fetch and validate all metadata before touching the staging tree. A missing
    receipt or incomplete API response never grants deletion permission.
    """
    if not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", repository):
        raise ReviewIndexError("invalid repository")
    test = root / "test"
    if test.is_symlink() or (test.exists() and not test.is_dir()):
        raise ReviewIndexError("invalid TEST root")
    active = []
    closed = []
    if test.exists():
        for directory in sorted(test.iterdir()):
            match = re.fullmatch(r"pr-([1-9][0-9]*)", directory.name)
            if not match:
                continue
            if directory.is_symlink() or not directory.is_dir():
                raise ReviewIndexError("invalid review directory")
            receipt_path = directory / RECEIPT
            if receipt_path.is_symlink():
                raise ReviewIndexError("invalid review receipt")
            if not receipt_path.exists():
                continue  # Not a directory managed by this publisher.
            try:
                receipt = json.loads(receipt_path.read_text(encoding="utf-8"))
                identity = receipt["identity"]
                number = int(match[1])
                run = receipt["run"]
                if (receipt["schema"] != 1
                        or destination_parts(identity) != ("test", directory.name)
                        or identity["review"] != number
                        or not isinstance(receipt["source_ref"], str)
                        or any(type(run[k]) is not int or run[k] < 1
                               for k in ("id", "attempt"))):
                    raise ValueError("invalid receipt")
            except (OSError, ValueError, TypeError, KeyError) as exc:
                raise ReviewIndexError("invalid review receipt") from exc
            pr = get_review(number)
            head, base = pr.get("head") or {}, pr.get("base") or {}
            if (pr.get("number") != number or pr.get("state") not in {"open", "closed"}
                    or (base.get("repo") or {}).get("full_name") != repository
                    or base.get("ref") != "dev"
                    or head.get("ref") != receipt["source_ref"]):
                raise ReviewIndexError("PR identity does not match the published review")
            if pr["state"] == "closed":
                closed.append((number, directory))
                continue
            if ((head.get("repo") or {}).get("full_name") != repository
                    or not isinstance(head.get("sha"), str)
                    or not re.fullmatch(r"[0-9a-f]{40}", head["sha"])
                    or not isinstance(pr.get("title"), str) or not pr["title"].strip()):
                raise ReviewIndexError("incomplete active PR metadata")
            active.append({
                "number": number, "title": pr["title"], "branch": head["ref"],
                "source": identity["source"], "head": head["sha"],
                "run": run["id"], "attempt": run["attempt"],
                "status": "current" if head["sha"] == identity["source"] else "stale",
            })
    active.sort(key=lambda row: row["number"], reverse=True)
    links = []
    for row in active:
        number = row["number"]
        title = html.escape(row["title"])
        branch = html.escape(row["branch"])
        status = "Current source" if row["status"] == "current" else "Older preview; new source pending"
        links.append(
            f'<li><h2><a href="pr-{number}/">{title}</a></h2>'
            f'<p>{status} · <code>{row["source"][:12]}</code> · {branch}</p>'
            f'<p><a href="https://github.com/{repository}/pull/{number}">PR #{number}</a>'
            f' · <a href="https://github.com/{repository}/actions/runs/{row["run"]}/attempts/{row["attempt"]}">'
            'Build and verification</a></p></li>')
    page = (
        '<!doctype html><html lang="en"><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width, initial-scale=1">'
        '<meta name="googlebot" content="noindex, follow">'
        '<title>TEST — active model reviews</title>'
        '<style>body{font:16px system-ui;max-width:60rem;margin:2rem auto;padding:0 1rem}'
        'li{margin:1.5rem 0}h2{font-size:1.15rem}a{color:inherit}</style>'
        '<h1>TEST — active model reviews</h1>'
        '<p><a href="../">MAIN</a> · <a href="../dev/">DEV</a> · <a href="../exp/">EXP</a></p>'
        + ("<ul>" + "".join(links) + "</ul>" if links else "<p>No published active reviews.</p>")
        + "</html>\n")
    # These are the only two files owned by the TEST index, not by a PR.
    test.mkdir(exist_ok=True)
    for name in ("index.html", "reviews.json"):
        path = test / name
        if path.is_symlink() or (path.exists() and not path.is_file()):
            raise ReviewIndexError("invalid TEST index target")
    for _, directory in closed:
        shutil.rmtree(directory)
    (test / "index.html").write_text(page, encoding="utf-8")
    (test / "reviews.json").write_text(json.dumps(
        {"schema": 1, "reviews": active}, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return tuple(number for number, _ in closed)
