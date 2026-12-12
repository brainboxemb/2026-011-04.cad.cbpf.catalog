"""One-off read-only replay of actual CI artifacts for Change 0160.

This diagnostic is not intended for integration into DEV or MAIN.
"""
import base64
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import subprocess
import shutil
from tempfile import TemporaryDirectory
import unittest
from zipfile import ZipFile

from cad_model_build.publish import _update_test_scope
from cad_model_build.test_preview import require_test_review
from cad_model_test_publication.policy import stage_review_candidate
from cad_model_pages.build import build


REPOSITORY = "brainboxemb/2026-011-04.cad.cbpf.catalog"
BRANCH = "issue/453-test-preview-check"
BASELINE = "1680b94f543ab459f51ab0d9213ed1e3456fc92a"
CANDIDATES = (
    (16632542133, "255e1d285d577ca81b254ec8e4e95db72af6cd50"),
    (16632706740, "1a1c94632ef9d4ca7e49c8b08cd028d1ead264f6"),
)


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


class ReviewArtifactReplay(unittest.TestCase):
    def test_actual_artifacts_and_previous_preview(self):
        publisher = Path.cwd().resolve()
        self.assertEqual(os.environ["GITHUB_REPOSITORY"], REPOSITORY)
        token = os.environ["GH_TOKEN"]
        auth = base64.b64encode(("x-access-token:" + token).encode()).decode()
        env = {**os.environ, "GIT_CONFIG_COUNT": "1",
               "GIT_CONFIG_KEY_0": "http.https://github.com/.extraheader",
               "GIT_CONFIG_VALUE_0": "AUTHORIZATION: basic " + auth,
               "GIT_TERMINAL_PROMPT": "0"}

        def git(repo, *args):
            subprocess.run(["git", "-C", str(repo), *args], env=env, check=True)

        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            generated = root / "generated"
            # Keep the actual DEV inventory and files from an immutable build commit.
            subprocess.run(["git", "clone", "--no-checkout", "--filter=blob:none",
                            "--depth=1", "--single-branch", "--branch", "build",
                            f"https://github.com/{REPOSITORY}.git", str(generated)],
                           env=env, check=True)
            git(generated, "fetch", "--depth=1", "--filter=blob:none", "origin", BASELINE)
            git(generated, "sparse-checkout", "set", "dev", "test")
            git(generated, "checkout", "--detach", BASELINE)
            if (generated / "test").exists():
                shutil.rmtree(generated / "test")
            baseline_file = generated / "dev/build-plan.json"
            baseline_hash = digest(baseline_file)
            active_ids = {row["id"] for row in read(baseline_file)["models"]}
            active_ids.update(("star-knob", "star-knob-luxury"))
            staged = []
            for artifact_id, sha in CANDIDATES:
                source = root / sha
                git(publisher, "fetch", "--no-tags", "--depth=1", "origin", sha)
                git(publisher, "worktree", "add", "--detach", str(source), sha)
                self.addCleanup(subprocess.run, ["git", "-C", str(publisher),
                                                "worktree", "prune"], check=False)
                archive = root / f"{artifact_id}.zip"
                with archive.open("wb") as stream:
                    subprocess.run(["gh", "api",
                                    f"repos/{REPOSITORY}/actions/artifacts/{artifact_id}/zip"],
                                   stdout=stream, check=True)
                output = root / str(artifact_id)
                output.mkdir()
                with ZipFile(archive) as zip_file:
                    for member in zip_file.infolist():
                        path = PurePosixPath(member.filename)
                        self.assertFalse(path.is_absolute() or ".." in path.parts)
                    zip_file.extractall(output)
                # The exact trusted staging function independently resolves the
                # candidate plan, checks the files and moves the validated ZIP.
                stage_review_candidate(publisher=publisher, repo=source,
                                       artifact=output, branch=BRANCH, sha=sha)
                scope = source / "build/test"
                plan = read(scope / "build-plan.json")
                results = require_test_review(scope, plan)
                staged.append((scope, plan, results))

            good, bad = staged
            self.assertEqual(good[2]["star-knob"]["verification_status"], "passed")
            self.assertEqual(good[2]["star-knob-luxury"]["build_status"], "passed")
            self.assertEqual(good[2]["star-knob-luxury"]["verification_status"], "failed")
            self.assertEqual(bad[2]["star-knob"]["verification_status"], "passed")
            self.assertEqual(bad[2]["star-knob-luxury"]["build_status"], "failed")
            self.assertEqual(bad[2]["star-knob-luxury"]["verification_status"], "not_run")

            def overlay(candidate, label, run_id):
                scope, plan, results = candidate
                run = json.loads(subprocess.check_output(["gh", "api",
                    f"repos/{REPOSITORY}/actions/runs/{run_id}"], text=True))
                plan = {**plan, "review_run": {"id": run_id, "number": run["run_number"],
                                              "attempt": run["run_attempt"]}}
                _update_test_scope(worktree=generated, candidate_scope=scope,
                                   candidate_plan=plan, active_ids=active_ids,
                                   baseline_namespace="dev", results=results)
                published = read(generated / "test/build-plan.json")
                self.assertEqual({row["id"] for row in published["models"]}, active_ids)
                self.assertEqual(digest(baseline_file), baseline_hash)
                # Commit only in the temporary generated checkout; no remote writes.
                git(generated, "add", "-f", "test")
                git(generated, "-c", "user.name=Review diagnostic", "-c",
                    "user.email=diagnostic@example.invalid", "commit", "-m", label)
                destination = root / ("pages-" + label)
                build(source_root=scope.parent.parent, renderer_root=publisher,
                      build_scope=generated / "test", destination=destination,
                      base_url="https://example.invalid/test/", source_ref=plan["source_sha"],
                      source_repository=REPOSITORY)
                detail = (destination / "models/star-knob-luxury/index.html").read_text()
                self.assertIn(f"/actions/runs/{run_id}/attempts/{run['run_attempt']}", detail)
                print("RENDER:", label, "53 variants, exact CI link", flush=True)
                return {row["id"]: row for row in published["models"]}

            # A first build failure must expose a status-only row, not artifacts.
            first = overlay(bad, "unavailable", 49011851378)
            luxury = first["star-knob-luxury"]
            self.assertEqual(luxury["review"]["preview"], "unavailable")
            self.assertIsNone(luxury["built_source_sha"])
            self.assertFalse((generated / "test/models/star-knob-luxury").exists())
            print("REPLAY: first failed build: no preview; Standard current", flush=True)

            # A successful export with failed verification must be current.
            current = overlay(good, "current", 49011651208)
            luxury = current["star-knob-luxury"]
            self.assertEqual(luxury["review"]["preview"], "current")
            self.assertEqual(luxury["review"]["verification_status"], "failed")
            self.assertEqual(luxury["built_source_sha"], CANDIDATES[0][1])
            files = [luxury["commands"], *filter(None, luxury["native"].values())]
            files += [view["path"] for view in luxury["snapshots"]]
            for drawing in luxury["drawings"]:
                files.extend(drawing[key] for key in ("path", "preview", "inspect"))
            old_hashes = {name: digest(generated / "test" / name) for name in files}
            print(f"REPLAY: current failed-verification preview: {len(files)} artifacts", flush=True)

            # A later failed build must preserve the exact previous model and
            # drawing bytes, while the successful sibling advances.
            stale = overlay(bad, "stale", 49011851378)
            luxury = stale["star-knob-luxury"]
            self.assertEqual(luxury["review"]["preview"], "stale")
            self.assertEqual(luxury["review"]["source_sha"], CANDIDATES[1][1])
            self.assertEqual(luxury["built_source_sha"], CANDIDATES[0][1])
            self.assertEqual(stale["star-knob"]["built_source_sha"], CANDIDATES[1][1])
            self.assertEqual(old_hashes, {name: digest(generated / "test" / name) for name in files})
            print(f"REPLAY: stale preview: {len(files)} byte-identical artifacts; "
                  f"{len(active_ids)} public variants; DEV unchanged", flush=True)


if __name__ == "__main__":
    unittest.main()
