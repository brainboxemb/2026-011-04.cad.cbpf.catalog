"""Distribute an existing stable release without rebuilding its CAD files."""
from __future__ import annotations

import argparse
import filecmp
import json
from pathlib import Path
import re
import subprocess
import tempfile

from cad_model_build.release import (GitSnapshot, ReleaseError, _git, file_inventory,
                                     require_version, validate_release_selection)
from cad_model_build.release_publish import _check_remote, _ensure_commit, _remote_tip
from .history import HistoryError, require_exact_history
from .release_preview import write_zip


def _prefix(owner, version):
    if not re.fullmatch(r"[a-z0-9][a-z0-9._-]*", owner):
        raise ReleaseError("invalid release owner")
    require_version(version, "stable")
    return f"models/{owner}/{version}"


def resolve_package(repo, owner, version):
    """Require one introducing commit and no subsequent changes to its package."""
    prefix = _prefix(owner, version)
    tip = _remote_tip(repo)
    if tip is None:
        raise ReleaseError("no published stable release branch")
    try:
        require_exact_history(repo, tip)
    except HistoryError as exc:
        raise ReleaseError("release distribution requires exact complete Git history") from exc
    commits = _git(repo, "log", "--first-parent", "--full-history", "--format=%H",
                   tip, "--", prefix).decode().splitlines()
    if len(commits) != 1:
        raise ReleaseError("release package is missing or its history changed")
    commit = commits[0]
    tree = _git(repo, "rev-parse", "--verify", f"{commit}:{prefix}").strip()
    if tree != _git(repo, "rev-parse", "--verify", f"{tip}:{prefix}").strip():
        raise ReleaseError("published package tree changed")
    return commit


def archive_package(repo, owner, version, directory):
    """Copy and verify the original committed package, then archive it."""
    prefix = _prefix(owner, version)
    commit = resolve_package(repo, owner, version)
    snapshot = GitSnapshot(repo, commit)
    with tempfile.TemporaryDirectory(prefix="cad-release-archive-") as tmp:
        package = Path(tmp)
        for path in snapshot.below(prefix):
            snapshot.copy(path, package / path.removeprefix(prefix + "/"))
        manifest = json.loads((package / "manifest.json").read_text(encoding="utf-8"))
        if (not isinstance(manifest, dict) or manifest.get("schema") != 1
                or manifest.get("channel") != "stable" or manifest.get("owner") != owner
                or manifest.get("version") != version
                or manifest.get("qualification_verification") != "full"
                or not all(isinstance(manifest.get(key), str)
                           and re.fullmatch(r"[0-9a-f]{40}", manifest[key])
                           for key in ("source_commit", "build_commit"))
                or manifest.get("files") != file_inventory(package, include_manifest=False)):
            raise ReleaseError("published package differs from its manifest")
        validate_release_selection(manifest)
        if resolve_package(repo, owner, version) != commit:
            raise ReleaseError("published release moved during archive creation")
        archive = write_zip(package, directory / f"{owner}-{version}.zip")
    return commit, archive


def ensure_tag(repo, tag, commit):
    """Create one lightweight tag, or require its existing exact identity."""
    ref = f"refs/tags/{tag}"

    def remote_tag():
        lines = _git(repo, "ls-remote", "--refs", "origin", ref).decode().splitlines()
        if not lines:
            return None
        if len(lines) != 1:
            raise ReleaseError("ambiguous release tag")
        sha, separator, name = lines[0].partition("\t")
        if not separator or name != ref or not re.fullmatch(r"[0-9a-f]{40}", sha):
            raise ReleaseError("invalid release tag")
        return sha

    existing = remote_tag()
    if existing is None:
        _git(repo, "push", "--porcelain", "--no-follow-tags", "origin", f"{commit}:{ref}")
    if remote_tag() != commit:
        raise ReleaseError("existing release tag points to a different commit")


class GitHubReleaseService:
    """Small adapter around the GitHub CLI; no release or asset replacement."""

    def __init__(self, repository):
        if not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", repository):
            raise ReleaseError("invalid GitHub repository")
        self.repository = repository

    @staticmethod
    def _gh(*args):
        return subprocess.run(["gh", *args], check=True, stdout=subprocess.PIPE,
                              stderr=subprocess.PIPE).stdout

    def find(self, tag):
        pages = json.loads(self._gh("api", "--paginate", "--slurp",
                                   f"repos/{self.repository}/releases?per_page=100"))
        matches = [item for page in pages for item in page if item["tag_name"] == tag]
        if len(matches) > 1:
            raise ReleaseError("ambiguous GitHub Release")
        return matches[0] if matches else None

    def create_draft(self, tag, commit, owner, version):
        self._gh("release", "create", tag, "--repo", self.repository, "--verify-tag",
                 "--draft", "--title", f"{owner} {version}",
                 "--notes", f"CAD model package from immutable release commit {commit}. "
                 f"Source and build: https://github.com/{self.repository}/tree/{commit}/models/{owner}/{version}")

    def upload(self, tag, archive):
        self._gh("release", "upload", tag, str(archive), "--repo", self.repository)

    def download(self, tag, name, directory):
        self._gh("release", "download", tag, "--repo", self.repository,
                 "--pattern", name, "--dir", str(directory))

    def publish(self, tag):
        self._gh("release", "edit", tag, "--repo", self.repository,
                 "--draft=false", "--latest=false")


def _verify_asset(service, tag, archive, release):
    if not release or release.get("prerelease") is not False:
        raise ReleaseError("invalid GitHub Release state")
    assets = release.get("assets")
    if (not isinstance(assets, list) or len(assets) != 1
            or assets[0].get("name") != archive.name
            or assets[0].get("state") != "uploaded"
            or assets[0].get("size") != archive.stat().st_size):
        raise ReleaseError("existing release asset differs from expected ZIP")
    with tempfile.TemporaryDirectory(prefix="cad-release-download-") as tmp:
        directory = Path(tmp)
        service.download(tag, archive.name, directory)
        received = directory / archive.name
        if not received.is_file() or not filecmp.cmp(received, archive, shallow=False):
            raise ReleaseError("downloaded release ZIP differs from expected bytes")


def distribute(*, repo, owner, version, service, expected_release=None):
    """Publish only a ZIP of an existing package; retry incomplete drafts safely."""
    _check_remote(repo)
    with tempfile.TemporaryDirectory(prefix="cad-release-distribution-") as tmp:
        commit, archive = archive_package(repo, owner, version, Path(tmp))
        if expected_release is not None:
            if not re.fullmatch(r"[0-9a-f]{40}", expected_release):
                raise ReleaseError("expected release requires an exact commit SHA")
            _ensure_commit(repo, expected_release)
            tip = _remote_tip(repo)
            if tip is None or any(subprocess.run(
                    ["git", "-C", str(repo), "merge-base", "--is-ancestor", a, z],
                    capture_output=True).returncode for a, z in
                    ((commit, expected_release), (expected_release, tip))):
                raise ReleaseError("expected release is not in published package history")
            prefix = _prefix(owner, version)
            if (_git(repo, "rev-parse", "--verify", f"{expected_release}:{prefix}")
                    != _git(repo, "rev-parse", "--verify", f"{commit}:{prefix}")):
                raise ReleaseError("expected release package tree differs")
        tag = f"cad-{owner}-v{version}"
        ensure_tag(repo, tag, commit)
        release = service.find(tag)
        if release is None:
            service.create_draft(tag, commit, owner, version)
            release = service.find(tag)
        if not release or release.get("prerelease") is not False:
            raise ReleaseError("invalid GitHub Release state")
        if release.get("draft") is True and release.get("assets") == []:
            service.upload(tag, archive)
            release = service.find(tag)
        _verify_asset(service, tag, archive, release)
        if resolve_package(repo, owner, version) != commit:
            raise ReleaseError("published release moved during distribution")
        ensure_tag(repo, tag, commit)
        if release.get("draft") is True:
            service.publish(tag)
            release = service.find(tag)
        if not release or release.get("draft") is not False:
            raise ReleaseError("GitHub Release was not published")
        _verify_asset(service, tag, archive, release)
        return {"commit": commit, "tag": tag, "asset": archive.name}


def github_service(repo, repository):
    """Bind the API destination to the same repository as Git origin."""
    service = GitHubReleaseService(repository)
    origin = _git(repo, "remote", "get-url", "origin").decode().strip()
    if origin.removesuffix(".git").casefold() != f"https://github.com/{repository}".casefold():
        raise ReleaseError("GitHub release repository does not match origin")
    return service


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=Path.cwd())
    parser.add_argument("--repository", required=True)
    parser.add_argument("--owner", required=True)
    parser.add_argument("--version", required=True)
    parser.add_argument("--expected-release")
    args = parser.parse_args(argv)
    service = github_service(args.repo, args.repository)
    print(json.dumps(distribute(repo=args.repo, owner=args.owner,
                                version=args.version, service=service,
                                expected_release=args.expected_release), sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
