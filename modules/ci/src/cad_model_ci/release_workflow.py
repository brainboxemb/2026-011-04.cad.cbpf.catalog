"""GitHub Actions transport for the existing stable release operations.

The workflow owns event authorization, permissions and job dependencies.
This adapter validates the exact checkout, invokes the release policy and
writes typed results to Actions outputs and summaries.
"""
from __future__ import annotations

import argparse
import os
from pathlib import Path
import re

from cad_model_build.release import ReleaseError, _git, require_version

from .release_distribution import distribute, github_service
from .release_preview import prepare_preview
from .release_publish import prepare_selected_release, publish_selected_release


_SHA = re.compile(r"[0-9a-f]{40}")
_OWNER = re.compile(r"[a-z0-9][a-z0-9._-]*")
_REPOSITORY = re.compile(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+")


def _require_sha(value):
    if not isinstance(value, str) or not _SHA.fullmatch(value):
        raise ReleaseError("workflow requires an exact commit SHA")
    return value


def _append(path, text):
    with Path(path).open("a", encoding="utf-8") as output:
        output.write(text)


def _require_current_main(repo, expected):
    lines = _git(repo, "ls-remote", "--heads", "origin",
                 "refs/heads/main").decode().splitlines()
    if lines != [f"{expected}\trefs/heads/main"]:
        raise ReleaseError("MAIN changed since the distribution request")


def _require_main_checkout(repo, env):
    main = _require_sha(env["MAIN_SHA"])
    if _git(repo, "rev-parse", "HEAD").decode().strip() != main:
        raise ReleaseError("release workflow checkout differs from exact MAIN")
    return main


def _configure_release_identity(repo):
    _git(repo, "config", "user.name", "github-actions[bot]")
    _git(repo, "config", "user.email", "41898282+github-actions[bot]@users.noreply.github.com")


def _preflight(repo, env, common):
    selection = prepare_selected_release(**common)
    source = _require_sha(selection["source_sha"])
    build = _require_sha(selection["build_sha"])
    if (source != common["expected_main"] or selection["owner"] != common["owner_id"]
            or selection["version"] != common["version"]
            or selection["selection"] != common["selection"]):
        raise ReleaseError("release selection differs from the requested identity")
    _append(env["GITHUB_OUTPUT"], f"source={source}\nbuild={build}\n")


def _publish(repo, env, common):
    selected = _require_sha(env["SELECTED_SOURCE"])
    build = _require_sha(env["SELECTED_BUILD"])
    if selected != common["expected_main"]:
        raise ReleaseError("selected release source differs from exact MAIN")
    _configure_release_identity(repo)
    commit = _require_sha(publish_selected_release(**common, expected_build=build))
    _append(env["GITHUB_OUTPUT"], f"commit={commit}\n")
    repository = env["GITHUB_REPOSITORY"]
    owner, version = common["owner_id"], common["version"]
    _append(env["GITHUB_STEP_SUMMARY"],
            f"Published [{owner} {version}](https://github.com/{repository}/tree/"
            f"{commit}/models/{owner}/{version})\n\nCommit: `{commit}`\n")
    print(f"Release commit: {commit}", flush=True)


def _distribute(repo, env, common, *, automatic):
    if automatic:
        expected_release = _require_sha(env["EXPECTED_RELEASE"])
    else:
        _require_current_main(repo, common["expected_main"])
        expected_release = None
    repository = env["GITHUB_REPOSITORY"]
    owner, version = common["owner_id"], common["version"]
    result = distribute(repo=repo, owner=owner, version=version,
                        service=github_service(repo, repository),
                        expected_release=expected_release)
    commit = _require_sha(result["commit"])
    tag, asset = result["tag"], result["asset"]
    if tag != f"cad-{owner}-v{version}" or asset != f"{owner}-{version}.zip":
        raise ReleaseError("distribution result differs from the requested package")
    _append(env["GITHUB_STEP_SUMMARY"],
            f"Download [{asset}](https://github.com/{repository}/releases/download/"
            f"{tag}/{asset})\n\nRelease commit: `{commit}`\n")


def run(repo: Path, command: str, env) -> None:
    main = _require_main_checkout(repo, env)
    owner, version = env["MODEL_OWNER"], env["RELEASE_VERSION"]
    if not _OWNER.fullmatch(owner) or not _REPOSITORY.fullmatch(env["GITHUB_REPOSITORY"]):
        raise ReleaseError("invalid release workflow model or repository identity")
    require_version(version, "stable")
    selection = env.get("RELEASE_SELECTION", "target")
    if selection not in ("target", "family"):
        raise ReleaseError("invalid release selection")
    common = dict(repo=repo, expected_main=main, owner_id=owner, version=version,
                  selection=selection)
    if command == "preview":
        print(prepare_preview(**common, output=Path(env["RUNNER_TEMP"]) / "release-preview"))
    elif command == "preflight":
        _preflight(repo, env, common)
    elif command == "publish":
        _publish(repo, env, common)
    elif command in ("distribute", "distribute-published"):
        _distribute(repo, env, common, automatic=command == "distribute-published")
    else:
        raise ReleaseError("unsupported release workflow operation")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("preview", "preflight", "publish",
                                            "distribute", "distribute-published"))
    args = parser.parse_args(argv)
    run(Path.cwd(), args.command, os.environ)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
