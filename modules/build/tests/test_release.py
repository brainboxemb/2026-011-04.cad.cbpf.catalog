"""Real Git witnesses for EXP package assembly and negative release gates."""
import json
from pathlib import Path
import subprocess
import tempfile
import unittest

from cad_model_build.config import discover_models, load_project
from cad_model_build.plan import plan_digest, resolve_plan
from cad_model_build.release import assemble_release, ReleaseError
from cad_model_build.release_publish import publish_experiment
from cad_model_build.release_request import read_request, request_changed, publish_request
from test_config import write_project, write_source


class ReleaseTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).resolve()
        self.repo = self.root / "repo"
        self.repo.mkdir()
        self.git("init", "-b", "exp")
        self.git("config", "user.name", "Release Test")
        self.git("config", "user.email", "release@example.invalid")
        write_project(self.repo)
        group = self.repo / "models/basic"
        group.mkdir(parents=True)
        (group / "ci.yml").write_text("schema: 1\nkind: group\npriority: 10\n")
        for name, dependency, active in (
            ("leaf", None, False), ("part", "leaf", False),
            ("assembly", "part", True), ("unrelated", None, False),
        ):
            owner = group / name
            write_source(owner, "cbpf/model.py")
            config = (f"schema: 1\nid: {name}\nbuilder: forge\nsource: cbpf/model.py\n"
                      f"process: {str(active).lower()}\n")
            if dependency:
                config += f"dependencies: [{dependency}]\nexecution_dependencies: []\n"
            (owner / "ci.yml").write_text(config)
            (owner / "model.yml").write_text(f"title: {name}\n")
        (self.repo / "LICENSE").write_text("Test license\n")
        module = self.repo / "modules/build"
        module.mkdir(parents=True)
        (module / "pyproject.toml").write_text("# Test build module\n")
        self.source = self.commit("source")
        project = load_project(self.repo)
        models = discover_models(self.repo, project, include_disabled=True)
        original = resolve_plan(repo=self.repo, project=project, models=models,
                                selected_ids=("assembly",), namespace="exp",
                                source_ref="exp", verification="full")
        self.plan = json.loads(json.dumps(original))
        self.plan["models"][0]["built_toolchain"] = {
            key: original[key] for key in ("forge", "solidcraft")
        }
        self.report = {
            "schema": 1, "status": "passed", "source_sha": self.source,
            "verification": "full", "variant_count": 1,
            "forge": original["forge"], "solidcraft": original["solidcraft"],
            "plan_sha256": plan_digest(original),
            "runtime_image": {"id": "sha256:" + "a" * 64, "repo_digests": []},
        }
        self.git("switch", "--orphan", "build")
        self.scope = self.repo / "exp"
        self.model = self.scope / "models/assembly"
        self.model.mkdir(parents=True)
        for name in ("model.sc", "model.step", "model.png", "solidcraft.json"):
            (self.model / name).write_bytes(b"fixture:" + name.encode())
        self.build = self.commit_evidence()
        self.output = self.root / "release"

    def git(self, *args):
        return subprocess.check_output(
            ["git", "-C", str(self.repo), *args], stderr=subprocess.STDOUT,
        ).decode().strip()

    def commit(self, message):
        self.git("add", "-A")
        self.git("commit", "-m", message)
        return self.git("rev-parse", "HEAD")

    def commit_evidence(self):
        (self.scope / "build-plan.json").write_text(json.dumps(self.plan))
        (self.scope / "host-performance.json").write_text(json.dumps(self.report))
        return self.commit("build evidence")

    def assemble(self, **overrides):
        args = dict(repo=self.repo, source_sha=self.source, build_sha=self.build,
                    owner_id="assembly", version="0.1.0-exp.1", output=self.output)
        return assemble_release(**{**args, **overrides})

    def test_exact_blobs_transitive_dependencies_and_idempotence(self):
        package = self.assemble()
        manifest = json.loads((package / "manifest.json").read_text())
        self.assertEqual(manifest["source_commit"], self.source)
        self.assertEqual(manifest["build_commit"], self.build)
        self.assertEqual(manifest["source_owners"], ["assembly", "leaf", "part"])
        self.assertEqual(manifest["public_variants"], ["assembly"])
        for name in ("assembly", "leaf", "part"):
            path = f"models/basic/{name}/cbpf/model.py"
            self.assertEqual((package / "source" / path).read_bytes(),
                             subprocess.check_output(["git", "-C", str(self.repo),
                                                      "show", f"{self.source}:{path}"]))
        self.assertFalse((package / "source/models/basic/unrelated").exists())
        self.assertEqual((package / "build/models/assembly/model.step").read_bytes(),
                         b"fixture:model.step")
        self.assertEqual((package / "source/LICENSE").read_text(), "Test license\n")
        self.assertEqual(self.assemble(), package)
        self.assertEqual(self.git("rev-parse", "HEAD"), self.build)

    def test_existing_version_is_not_overwritten(self):
        package = self.assemble()
        path = package / "build/models/assembly/model.step"
        path.write_text("changed")
        with self.assertRaisesRegex(ReleaseError, "already exists"):
            self.assemble()
        self.assertEqual(path.read_text(), "changed")

    def test_missing_artifact_rejected_without_package(self):
        (self.model / "model.step").unlink()
        bad = self.commit("missing artifact")
        with self.assertRaisesRegex(ReleaseError, "missing build artifacts"):
            self.assemble(build_sha=bad)
        self.assertFalse((self.output / "models/assembly/0.1.0-exp.1").exists())

    def test_failed_or_wrong_completion_rejected(self):
        for field, value in (("status", "failed"), ("plan_sha256", "0" * 64)):
            with self.subTest(field=field):
                old = self.report[field]
                self.report[field] = value
                bad = self.commit_evidence()
                with self.assertRaisesRegex(ReleaseError, "completed build"):
                    self.assemble(build_sha=bad)
                self.report[field] = old

    def test_mixed_variant_provenance_rejected(self):
        self.plan["models"][0]["built_source_sha"] = "0" * 40
        bad = self.commit_evidence()
        with self.assertRaisesRegex(ReleaseError, "variant provenance"):
            self.assemble(build_sha=bad)

    def test_non_experimental_and_path_traversal_rejected(self):
        for changes in ({"version": "1.0.0"}, {"owner_id": "../assembly"},
                        {"version": "../1.0.0"}, {"source_sha": "exp"}):
            with self.subTest(changes=changes), self.assertRaises(ReleaseError):
                self.assemble(**changes)

    def test_symlink_artifact_rejected(self):
        path = self.model / "model.step"
        path.unlink()
        path.symlink_to("model.sc")
        bad = self.commit("symlink artifact")
        with self.assertRaisesRegex(ReleaseError, "not a regular Git file"):
            self.assemble(build_sha=bad)

    def test_worktree_edits_are_not_packaged(self):
        (self.model / "model.step").write_text("uncommitted")
        package = self.assemble()
        self.assertEqual((package / "build/models/assembly/model.step").read_bytes(),
                         b"fixture:model.step")

    def test_next_version_preserves_previous_package(self):
        first = self.assemble()
        first_manifest = (first / "manifest.json").read_bytes()
        second = self.assemble(version="0.1.0-exp.2")
        self.assertNotEqual(first, second)
        self.assertEqual((first / "manifest.json").read_bytes(), first_manifest)

    def configure_remote(self):
        remote = self.root / "remote.git"
        subprocess.check_call(["git", "init", "--bare", str(remote)],
                              stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        self.git("remote", "add", "origin", str(remote))
        for branch, sha in (("main", self.source), ("dev", self.source),
                            ("gh-pages", self.build)):
            self.git("branch", branch, sha)
        self.git("push", "origin", "exp", "build", "main", "dev", "gh-pages")
        return remote

    def remote_refs(self):
        return {ref: sha for sha, ref in
                (line.split("\t") for line in self.git("ls-remote", "--heads", "origin").splitlines())}

    def publish(self, **overrides):
        args = dict(repo=self.repo, source_sha=self.source, build_sha=self.build,
                    owner_id="assembly", version="0.1.0-exp.1")
        return publish_experiment(**{**args, **overrides})

    def test_remote_publication_orphan_append_only_and_idempotent(self):
        remote = self.configure_remote()
        before = self.remote_refs()
        first = self.publish()
        after = self.remote_refs()
        self.assertEqual(after.pop("refs/heads/release-exp"), first)
        self.assertEqual(after, before)
        self.assertEqual(self.git("rev-list", "--parents", "-n", "1", first), first)
        self.assertEqual(self.publish(), first)
        first_tree = self.git("rev-parse", f"{first}:models/assembly/0.1.0-exp.1")
        second = self.publish(version="0.1.0-exp.2")
        self.assertEqual(self.git("rev-parse", f"{second}^"), first)
        self.assertEqual(self.git("rev-parse", f"{second}:models/assembly/0.1.0-exp.1"),
                         first_tree)
        self.assertEqual(self.git("rev-parse", "HEAD"), self.build)
        self.assertEqual(self.git("status", "--porcelain"), "")
        self.assertEqual(subprocess.check_output(
            ["git", "-C", str(remote), "show",
             "release-exp:models/assembly/0.1.0-exp.1/build/models/assembly/model.step"]),
            b"fixture:model.step")
        after = self.remote_refs()
        self.assertEqual(after.pop("refs/heads/release-exp"), second)
        self.assertEqual(after, before)

    def test_remote_publication_rejects_nonaccepted_build(self):
        self.configure_remote()
        before = self.remote_refs()
        (self.model / "model.step").write_bytes(b"other")
        unaccepted = self.commit("local build only")
        with self.assertRaisesRegex(ReleaseError, "origin/build history"):
            self.publish(build_sha=unaccepted)
        self.assertEqual(self.remote_refs(), before)

    def test_remote_publication_rejects_version_collision(self):
        self.configure_remote()
        first = self.publish()
        (self.model / "model.step").write_bytes(b"new accepted artifact")
        second_build = self.commit("new build")
        self.git("push", "origin", "build")
        before = self.remote_refs()
        with self.assertRaisesRegex(ReleaseError, "already exists"):
            self.publish(build_sha=second_build)
        self.assertEqual(self.remote_refs(), before)
        self.assertEqual(before["refs/heads/release-exp"], first)

    def test_remote_publication_rejects_unrelated_existing_branch(self):
        self.configure_remote()
        self.git("push", "origin", f"{self.source}:refs/heads/release-exp")
        before = self.remote_refs()
        with self.assertRaisesRegex(ReleaseError, "dedicated release tree"):
            self.publish()
        self.assertEqual(self.remote_refs(), before)

    def test_remote_publication_rejects_mirror_configuration(self):
        self.configure_remote()
        self.git("config", "remote.origin.mirror", "true")
        before = self.remote_refs()
        with self.assertRaisesRegex(ReleaseError, "mirrored origin"):
            self.publish()
        self.assertEqual(self.remote_refs(), before)

    def write_request(self):
        path = self.repo / "release-request.yml"
        path.write_text(f"schema: 1\nowner: assembly\nversion: 0.1.0-exp.1\n"
                        f"source_sha: {self.source}\nbuild_sha: {self.build}\n")
        return path

    def test_request_must_be_new_and_committed(self):
        self.git("switch", "exp")
        self.assertFalse(request_changed(self.repo, self.source))
        path = self.write_request()
        self.assertFalse(request_changed(self.repo, self.source))
        request = self.commit("explicit release request")
        self.assertTrue(request_changed(self.repo, request))
        path.write_text("uncommitted edit")
        self.assertEqual(read_request(self.repo, request)["owner"], "assembly")
        self.git("restore", "release-request.yml")
        (self.repo / "README.md").write_text("ordinary change")
        next_head = self.commit("ordinary change")
        self.assertFalse(request_changed(self.repo, next_head))
        with self.assertRaisesRegex(ReleaseError, "exact checked-out commit"):
            request_changed(self.repo, request)
        path.unlink()
        removed = self.commit("retire request")
        self.assertFalse(request_changed(self.repo, removed))

    def test_only_accepted_exp_request_can_publish(self):
        self.configure_remote()
        before = self.remote_refs()
        self.git("switch", "exp")
        self.write_request()
        request = self.commit("explicit release request")
        with self.assertRaisesRegex(ReleaseError, "not been accepted"):
            publish_request(self.repo, request)
        self.assertEqual(self.remote_refs(), before)
        self.git("push", "origin", "exp")
        before = self.remote_refs()
        first = publish_request(self.repo, request)
        self.assertEqual(publish_request(self.repo, request), first)
        after = self.remote_refs()
        self.assertEqual(after.pop("refs/heads/release-exp"), first)
        self.assertEqual(after, before)


if __name__ == "__main__":
    unittest.main()
