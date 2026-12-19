"""Real Git release fixtures using the existing MAIN and promotion validators."""
import copy
import hashlib
import json
from pathlib import Path
import subprocess
import tempfile
import unittest
import io
from contextlib import redirect_stdout
from unittest.mock import patch
from types import SimpleNamespace

from cad_model_build.config import load_project
from cad_model_build.plan import plan_digest, resolve_plan
from cad_model_build.publish import _with_built_toolchain, PublishError
from cad_model_build.release import GitSnapshot, ReleaseError, verify_package_files
from cad_model_ci.items import discover_models, discover_modules
from cad_model_ci.promotion import receipt
from cad_model_ci.release import assemble_main_release, _release_owner
from cad_model_ci.release_preview import prepare_preview
from cad_model_ci.release_distribution import archive_package
from cad_model_ci.release_publish import main as release_main, prepare_selected_release, publish_selected_release
from cad_model_build.release_publish import append_release
from zipfile import ZipFile


PROJECT = """schema: 1
branches:
  stable: main
  development: dev
generated:
  build_branch: build
dependencies:
  forge:
    repository: brainboxemb/lib.py.cad.cbpf
    version: aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa
    snapshot: step0121
  solidcraft:
    image: ghcr.io/brainboxemb/cad-solidcraft:v0.3.13
    version: 0.57.0
roots:
  modules: modules
  models: models
  output: build
"""


class MainAssemblyReleaseTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        self.repo = self.root / "repo"
        self.repo.mkdir()
        self.git("init", "-b", "main")
        self.git("config", "user.name", "Release Test")
        self.git("config", "user.email", "release@example.invalid")
        (self.repo / "ci.yml").write_text(PROJECT)
        group = self.repo / "models/basic"
        group.mkdir(parents=True)
        (group / "ci.yml").write_text("schema: 1\nkind: group\npriority: 10\n")
        for name, dependency, execution in (
            ("rail", None, None), ("part", "rail", None),
            ("assembly", "part", []), ("unrelated", None, None),
        ):
            owner = group / name
            (owner / "cbpf").mkdir(parents=True)
            (owner / "cbpf/model.py").write_text(f"# {name}\n")
            config = f"schema: 1\nid: {name}\nbuilder: forge\nsource: cbpf/model.py\n"
            if dependency:
                config += f"dependencies: [{dependency}]\n"
            if execution == []:
                config += "execution_dependencies: []\n"
            if name == "rail":
                (owner / "cbpf/short.py").write_text("# Internal rail case\n")
                config += "qualifications: [{id: rail-private, source: cbpf/short.py}]\n"
            if name == "part":
                config += "artifacts: [stl]\n"
            if name == "assembly":
                config += "watch: [models/basic/part/cbpf/model.py]\n"
                config = config.replace("source: cbpf/model.py\n", "")
                (owner / "cbpf/bracket.py").write_text("# A local assembly part\n")
                (owner / "cbpf/insert.py").write_text("# Another local assembly part\n")
                config += ("variants:\n"
                           "  - {id: assembly, source: cbpf/model.py}\n"
                           "  - {id: assembly-bracket, source: cbpf/bracket.py, artifacts: [stl]}\n"
                           "  - {id: assembly-insert, source: cbpf/insert.py, artifacts: [stl]}\n")
            (owner / "ci.yml").write_text(config)
        module = self.repo / "modules/build"
        module.mkdir(parents=True)
        (module / "ci.yml").write_text("schema: 1\nid: build\nkind: python\n")
        (module / "pyproject.toml").write_text("# fixture build module\n")
        self.commit("main base")
        self.git("switch", "-c", "dev")
        (self.repo / "LICENSE").write_text("Fixture license\n")
        catalog = Path(__file__).resolve().parents[3]
        for name in ("LICENSE.md", "LICENSE.policy.json"):
            (self.repo / name).write_bytes((catalog / name).read_bytes())
        self.promoted = self.commit("qualified source")
        self.git("switch", "main")
        self.git("merge", "--no-ff", "dev", "-m", "stable promotion")
        self.source = self.git("rev-parse", "HEAD")
        project = load_project(self.repo)
        models = discover_models(self.repo, project)
        modules = discover_modules(self.repo, project)
        selected = tuple(model.id for model in models)
        self.completed = resolve_plan(repo=self.repo, project=project, models=models,
                                      selected_ids=selected, namespace="main",
                                      source_ref="main", verification="baseline")
        self.public = {**self.completed, "models": sorted(
            [_with_built_toolchain(row, self.completed)
             for row in self.completed["models"] if not row.get("qualification_only")],
            key=lambda row: row["id"])}
        self.proof = copy.deepcopy(self.completed)
        self.proof.update(source_sha=self.promoted, verification="full")
        for row in self.proof["models"]:
            row.update(built_source_sha=self.promoted, verification="full")
        self.receipt = receipt(project, self.promoted, self.git("rev-parse", "HEAD^{tree}"),
                               17, modules, models)
        self.runtime = {"id": "sha256:" + "a" * 64, "repo_digests": []}
        self.git("switch", "--orphan", "build")
        self.scope = self.repo / "main"
        self.scope.mkdir()
        self.bundle = self.scope / "qualification"
        for row in self.public["models"]:
            folder = self.scope / "models" / row["id"]
            folder.mkdir(parents=True)
            for path in [row["commands"], *[p for p in row["native"].values() if p]]:
                (self.scope / path).write_bytes(("fixture:" + path).encode())
        for row in self.proof["models"]:
            folder = self.bundle / "models" / row["id"]
            folder.mkdir(parents=True)
            self.write(folder / "verification-scope.json", {
                "profile": "full", "status": "passed", "model_contract": False,
                "qualification": "no-contract", "model_checks": False,
                "model_test_selection": "not_requested", "selected_model_tests": [],
                "model_checks_execution": "not_requested",
            })
            self.write(folder / "measurements.json", [])
        self.decision = {"verification": "baseline", "reason": "exact-promotion-receipt",
                         "reused_publication": None,
                         "reused": {"receipt": self.receipt, "stable_source_sha": self.source,
                                    "run_id": 20, "run_attempt": 1}}
        self.write_evidence()
        self.build = self.commit("published build")
        self.output = self.root / "release"

    def git(self, *args):
        return subprocess.check_output(["git", "-C", str(self.repo), *args],
                                       stderr=subprocess.STDOUT).decode().strip()

    def commit(self, message):
        self.git("add", "-A")
        self.git("commit", "-m", message)
        return self.git("rev-parse", "HEAD")

    @staticmethod
    def write(path, data):
        path.write_text(json.dumps(data), encoding="utf-8")

    def report(self, plan):
        return {"schema": 1, "status": "passed", "source_sha": plan["source_sha"],
                "verification": plan["verification"], "variant_count": len(plan["models"]),
                "forge": plan["forge"], "solidcraft": plan["solidcraft"],
                "plan_sha256": plan_digest(plan), "runtime_image": self.runtime}

    def write_evidence(self):
        self.write(self.scope / "build-plan.json", self.public)
        self.write(self.scope / "completed-build-plan.json", self.completed)
        self.write(self.scope / "host-performance.json", self.report(self.completed))
        self.write(self.scope / "stable-publication-verification.json", self.decision)
        self.write(self.bundle / "build-plan.json", self.proof)
        self.write(self.bundle / "host-performance.json", self.report(self.proof))
        self.write(self.bundle / "promotion-qualification.json", self.receipt)

    def assemble(self, **overrides):
        args = dict(repo=self.repo, source_sha=self.source, build_sha=self.build,
                    owner_id="assembly", version="0.1.0-exp.1", output=self.output)
        return assemble_main_release(**{**args, **overrides})

    def test_complete_component_package_and_private_evidence(self):
        refs = self.git("show-ref")
        package = self.assemble()
        manifest = json.loads((package / "manifest.json").read_text())
        self.assertEqual(manifest["source_owners"], ["assembly", "part", "rail"])
        self.assertEqual(manifest["public_variants"],
                         ["assembly", "assembly-bracket", "assembly-insert"])
        self.assertEqual(manifest["component_variants"], ["part", "rail"])
        self.assertEqual(manifest["internal_qualification_cases"], ["rail-private"])
        self.assertEqual(manifest["execution_dependencies"]["part"], ["rail"])
        self.assertEqual(manifest["build_verification"], "baseline")
        self.assertEqual(manifest["qualification_verification"], "full")
        self.assertFalse((package / "build/models/rail-private").exists())
        self.assertTrue((package / "evidence/qualification/models/rail-private/measurements.json").is_file())
        self.assertFalse((package / "source/models/basic/unrelated").exists())
        self.assertFalse((package / "build/models/unrelated").exists())
        self.assertFalse((package / "evidence/qualification/models/unrelated").exists())
        for rel in ("build/models/part/model.stl", "build/models/rail/model.step",
                    "source/models/basic/rail/cbpf/short.py", "source/LICENSE"):
            p = package / rel
            self.assertTrue(p.is_file(), rel)
            self.assertEqual(manifest["files"][rel]["sha256"], hashlib.sha256(p.read_bytes()).hexdigest())
        self.assertEqual(self.assemble(), package)
        self.assertEqual(self.git("show-ref"), refs)
        self.assertEqual(self.git("status", "--porcelain"), "")

    def test_independent_local_parts_keep_exact_source_without_sibling_outputs(self):
        for target in ("assembly-bracket", "assembly-insert"):
            with self.subTest(target=target):
                package = self.assemble(owner_id=target, selection="target")
                manifest = json.loads((package / "manifest.json").read_text())
                self.assertEqual(package.parent.name, target)
                self.assertEqual(manifest["owner"], target)
                self.assertEqual(manifest["release_target"], target)
                self.assertEqual(manifest["source_owner"], "assembly")
                self.assertEqual(manifest["release_scope"], "target")
                self.assertEqual(manifest["public_variants"], [target])
                self.assertEqual(manifest["component_variants"], [])
                self.assertEqual(manifest["source_owners"], ["assembly", "part", "rail"])
                self.assertEqual({p.name for p in (package / "build/models").iterdir()}, {target})
                self.assertTrue((package / "build/models" / target / "model.stl").is_file())
                self.assertTrue((package / "source/models/basic/assembly/cbpf/model.py").is_file())
                self.assertTrue((package / "evidence/qualification/models" /
                                 target / "measurements.json").is_file())
                self.assertEqual(self.assemble(owner_id=target, selection="target"), package)

    def test_target_keeps_declared_generated_execution_inputs(self):
        package = self.assemble(owner_id="part", selection="target")
        manifest = json.loads((package / "manifest.json").read_text())
        self.assertEqual(manifest["public_variants"], ["part"])
        self.assertEqual(manifest["component_variants"], ["rail"])
        self.assertFalse((package / "build/models/rail-private").exists())

    def test_target_selector_refuses_unknown_private_and_parked(self):
        public = SimpleNamespace(id="part", qualification_only=False)
        private = SimpleNamespace(id="private", qualification_only=True)
        owner = SimpleNamespace(id="family", process=True, variants=[public, private])
        parked = SimpleNamespace(id="parked", process=False,
                                 variants=[SimpleNamespace(id="parked-part", qualification_only=False)])
        self.assertIs(_release_owner([owner, parked], "part", "target"), owner)
        for key in ("family", "private", "parked-part", "unknown"):
            with self.subTest(key=key), self.assertRaises(ReleaseError):
                _release_owner([owner, parked], key, "target")
        with self.assertRaises(ReleaseError):
            _release_owner([owner, parked], "part", "invalid")

    def test_two_sibling_releases_have_independent_versions_and_archives(self):
        self.release_remote()
        before = self.remote_refs()
        first = self.publish_selected(owner_id="assembly-bracket", selection="target")
        second = self.publish_selected(owner_id="assembly-insert", selection="target")
        self.assertNotEqual(first, second)
        after = self.remote_refs()
        self.assertEqual(after.pop("refs/heads/release"), second)
        self.assertEqual(after, before)
        self.assertEqual(self.publish_selected(owner_id="assembly-bracket",
                                              selection="target"), second)
        for target, commit in (("assembly-bracket", first), ("assembly-insert", second)):
            original, archive = archive_package(self.repo, target, "1.0.0", self.output)
            self.assertEqual(original, commit)
            self.assertEqual(archive.name, f"{target}-1.0.0.zip")
            with ZipFile(archive) as result:
                manifest = json.loads(result.read("manifest.json"))
                self.assertEqual(manifest["public_variants"], [target])
                self.assertEqual({p.split("/")[2] for p in result.namelist()
                                  if p.startswith("build/models/")}, {target})

    def test_license_policy_is_copied_and_matches_exact_source(self):
        package = self.assemble()
        policy = json.loads((package / "source/LICENSE.policy.json").read_text())
        manifest = json.loads((package / "manifest.json").read_text())
        self.assertEqual(manifest["licensing"], policy)
        self.assertEqual(policy["designs"]["spdx"], "CC-BY-NC-SA-4.0")
        self.assertEqual(policy["software"]["spdx"], "MIT")
        self.assertIn("Third-party", policy["exceptions"])
        self.assertEqual((package / "source/LICENSE.md").read_bytes(),
                         subprocess.check_output(["git", "-C", str(self.repo), "show",
                                                  f"{self.source}:LICENSE.md"]))
        self.assertIn("source/LICENSE.md", (package / "README.md").read_text())
        manifest["licensing"]["designs"]["spdx"] = "MIT"
        self.write(package / "manifest.json", manifest)
        with self.assertRaisesRegex(ReleaseError, "license metadata differs"):
            verify_package_files(package, GitSnapshot(self.repo, self.source),
                                 GitSnapshot(self.repo, self.build), "main")

    def test_modified_file_and_rewritten_manifest_still_fail_git_check(self):
        package = self.assemble()
        source = GitSnapshot(self.repo, self.source)
        build = GitSnapshot(self.repo, self.build)
        counts = verify_package_files(package, source, build, "main")
        self.assertGreater(counts["source"], 0)
        self.assertGreater(counts["build"], 0)
        self.assertGreater(counts["evidence"], 0)
        rel = "build/models/part/model.step"
        path = package / rel
        path.write_text("changed")
        with self.assertRaisesRegex(ReleaseError, "manifest differs"):
            verify_package_files(package, source, build, "main")
        manifest = json.loads((package / "manifest.json").read_text())
        manifest["files"][rel]["sha256"] = hashlib.sha256(path.read_bytes()).hexdigest()
        manifest["files"][rel]["bytes"] = path.stat().st_size
        self.write(package / "manifest.json", manifest)
        with self.assertRaisesRegex(ReleaseError, "differs from original Git blob"):
            verify_package_files(package, source, build, "main")

    def test_automatic_preview_validates_complete_main_package(self):
        remote = self.root / "remote.git"
        subprocess.check_call(["git", "init", "--bare", str(remote)],
                              stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        self.git("remote", "add", "origin", str(remote))
        self.git("push", "origin", "main", "build")
        refs = self.git("show-ref")
        args = dict(repo=self.repo, expected_main=self.source,
                    owner_id="assembly", version="1.2.3", output=self.output)
        archive = prepare_preview(**args)
        original = archive.read_bytes()
        self.assertEqual(archive.name, "assembly-1.2.3-exp.1.zip")
        self.assertEqual(prepare_preview(**args), archive)
        self.assertEqual(archive.read_bytes(), original)
        self.assertEqual(self.git("show-ref"), refs)
        with ZipFile(archive) as result:
            manifest = json.loads(result.read("manifest.json"))
            self.assertEqual(manifest["source_commit"], self.source)
            self.assertEqual(manifest["build_commit"], self.build)
            self.assertEqual(manifest["version"], "1.2.3-exp.1")
            self.assertEqual(set(result.namelist()), {"manifest.json", *manifest["files"]})
            for path, metadata in manifest["files"].items():
                self.assertEqual(hashlib.sha256(result.read(path)).hexdigest(), metadata["sha256"])

    def release_remote(self):
        remote = self.root / "remote.git"
        subprocess.check_call(["git", "init", "--bare", str(remote)],
                              stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        self.git("remote", "add", "origin", str(remote))
        self.git("branch", "exp", self.promoted)
        self.git("branch", "gh-pages", self.build)
        self.git("branch", "release-exp", self.build)
        self.git("push", "origin", "main", "dev", "build", "exp", "gh-pages", "release-exp")
        return remote

    def remote_refs(self):
        return {ref: sha for sha, ref in
                (line.split("\t") for line in self.git("ls-remote", "--heads", "origin").splitlines())}

    def publish_selected(self, **overrides):
        args = dict(repo=self.repo, expected_main=self.source,
                    expected_build=self.build, owner_id="assembly", version="1.0.0")
        return publish_selected_release(**{**args, **overrides})

    def test_release_preflight_and_cli_select_exact_pair(self):
        self.release_remote()
        before = self.remote_refs()
        args = dict(repo=self.repo, expected_main=self.source,
                    owner_id="assembly", version="1.0.0")
        selection = prepare_selected_release(**args)
        self.assertEqual(selection, {"source_sha": self.source,
                                     "build_sha": self.build,
                                     "owner": "assembly", "version": "1.0.0",
                                     "selection": "family"})
        self.assertEqual(self.remote_refs(), before)
        cli = ["--repo", str(self.repo), "--expected-main", self.source,
               "--owner", "assembly", "--version", "1.0.0"]
        with redirect_stdout(io.StringIO()) as output:
            self.assertEqual(release_main([*cli, "--prepare"]), 0)
        self.assertEqual(json.loads(output.getvalue()), selection)
        self.assertEqual(self.remote_refs(), before)
        with redirect_stdout(io.StringIO()) as output:
            self.assertEqual(release_main([*cli, "--publish", "--expected-build",
                                           selection["build_sha"]]), 0)
        commit = output.getvalue().strip()
        after = self.remote_refs()
        self.assertEqual(after.pop("refs/heads/release"), commit)
        self.assertEqual(after, before)
        with redirect_stdout(io.StringIO()) as output:
            self.assertEqual(release_main([*cli, "--publish", "--expected-build",
                                           selection["build_sha"]]), 0)
        self.assertEqual(output.getvalue().strip(), commit)

    def test_release_preflight_rejects_bad_evidence_without_writes(self):
        self.release_remote()
        (self.scope / "models/part/model.step").unlink()
        self.commit("incomplete build")
        self.git("push", "origin", "build")
        before = self.remote_refs()
        with self.assertRaises(PublishError):
            prepare_selected_release(repo=self.repo, expected_main=self.source,
                                     owner_id="assembly", version="1.0.0")
        self.assertEqual(self.remote_refs(), before)

    def test_stable_release_appends_and_preserves_every_other_ref(self):
        remote = self.release_remote()
        before = self.remote_refs()
        first = self.publish_selected()
        after = self.remote_refs()
        self.assertEqual(after.pop("refs/heads/release"), first)
        self.assertEqual(after, before)
        self.assertEqual(self.git("rev-list", "--parents", "-n", "1", first), first)
        manifest = json.loads(self.git("show", f"{first}:models/assembly/1.0.0/manifest.json"))
        self.assertEqual(manifest["channel"], "stable")
        self.assertEqual(manifest["version"], "1.0.0")
        self.assertEqual(manifest["source_commit"], self.source)
        self.assertEqual(manifest["build_commit"], self.build)
        self.assertEqual(self.publish_selected(), first)
        previous = self.git("rev-parse", f"{first}:models/assembly/1.0.0")
        second = self.publish_selected(version="1.1.0")
        self.assertEqual(self.git("rev-parse", f"{second}^"), first)
        self.assertEqual(self.git("rev-parse", f"{second}:models/assembly/1.0.0"), previous)
        after = self.remote_refs()
        self.assertEqual(after.pop("refs/heads/release"), second)
        self.assertEqual(after, before)
        self.assertEqual(self.git("rev-parse", "HEAD"), self.build)
        self.assertEqual(self.git("status", "--porcelain"), "")
        artifact = subprocess.check_output(
            ["git", "-C", str(remote), "show",
             "release:models/assembly/1.1.0/build/models/part/model.stl"])
        self.assertEqual(artifact, b"fixture:models/part/model.stl")

    def test_archive_uses_exact_fully_verified_published_package(self):
        self.release_remote()
        first = self.publish_selected()
        self.publish_selected(version="1.1.0")
        before = self.remote_refs()
        commit, archive = archive_package(self.repo, "assembly", "1.0.0", self.output)
        self.assertEqual(commit, first)
        prefix = "models/assembly/1.0.0/"
        snapshot = GitSnapshot(self.repo, first)
        expected = snapshot.below(prefix.rstrip("/"))
        with ZipFile(archive) as result:
            manifest = json.loads(result.read("manifest.json"))
            self.assertEqual(manifest["qualification_verification"], "full")
            self.assertEqual(manifest["version"], "1.0.0")
            self.assertEqual(set(result.namelist()),
                             {name.removeprefix(prefix) for name in expected})
            for name in expected:
                mode, _, oid = snapshot.entries[name]
                relative = name.removeprefix(prefix)
                data = subprocess.check_output(
                    ["git", "-C", str(self.repo), "cat-file", "blob", oid])
                self.assertEqual(result.read(relative), data)
                self.assertEqual(result.getinfo(relative).external_attr >> 16, int(mode, 8))
        self.assertEqual(self.remote_refs(), before)

    def test_stable_release_rejects_stale_build_and_version(self):
        self.release_remote()
        before = self.remote_refs()
        with self.assertRaisesRegex(ReleaseError, "selected build differs"):
            self.publish_selected(expected_build="0" * 40)
        with self.assertRaisesRegex(ReleaseError, "invalid stable release version"):
            self.publish_selected(version="1.0.0-exp.1")
        self.assertEqual(self.remote_refs(), before)

    def test_stable_release_rechecks_source_after_package_assembly(self):
        self.release_remote()

        def move_main_after_assembly(**kwargs):
            package = assemble_main_release(**kwargs)
            self.git("switch", "main")
            (self.repo / "LICENSE").write_text("new source")
            self.commit("main advanced")
            self.git("push", "origin", "main")
            self.git("switch", "build")
            return package

        with patch("cad_model_ci.release_publish.assemble_main_release",
                   side_effect=move_main_after_assembly):
            with self.assertRaisesRegex(ReleaseError, "MAIN changed during"):
                self.publish_selected()
        self.assertNotIn("refs/heads/release", self.remote_refs())

    def test_stable_release_rejects_version_collision(self):
        self.release_remote()
        first = self.publish_selected()
        (self.scope / "models/part/model.step").write_bytes(b"new accepted CAD output")
        newer = self.commit("updated main output")
        self.git("push", "origin", "build")
        before = self.remote_refs()
        with self.assertRaisesRegex(ReleaseError, "already exists"):
            self.publish_selected(expected_build=newer)
        self.assertEqual(self.remote_refs(), before)
        self.assertEqual(before["refs/heads/release"], first)

    def test_stable_release_rejects_unrelated_destination(self):
        self.release_remote()
        self.git("push", "origin", f"{self.source}:refs/heads/release")
        before = self.remote_refs()
        with self.assertRaisesRegex(ReleaseError, "dedicated release tree"):
            self.publish_selected()
        self.assertEqual(self.remote_refs(), before)

    def test_stable_release_rejects_tampered_archived_file(self):
        self.release_remote()
        first = self.publish_selected()
        self.git("switch", "--detach", first)
        path = self.repo / "models/assembly/1.0.0/build/models/part/model.step"
        path.write_text("manual edit")
        tampered = self.commit("manual release edit")
        self.git("push", "origin", f"{tampered}:refs/heads/release")
        self.git("switch", "build")
        before = self.remote_refs()
        with self.assertRaisesRegex(ReleaseError, "existing release file differs"):
            self.publish_selected(version="1.1.0")
        self.assertEqual(self.remote_refs(), before)

    def test_stable_release_rejects_mirror_configuration(self):
        self.release_remote()
        self.git("config", "remote.origin.mirror", "true")
        before = self.remote_refs()
        with self.assertRaisesRegex(ReleaseError, "mirrored origin"):
            self.publish_selected()
        self.assertEqual(self.remote_refs(), before)

    def test_stable_release_rejects_concurrent_release_ref(self):
        self.release_remote()
        package = self.assemble(channel="stable", version="1.0.0")
        calls = 0

        def concurrent_writer():
            nonlocal calls
            calls += 1
            if calls == 2:
                self.git("push", "origin", f"{self.source}:refs/heads/release")

        with self.assertRaisesRegex(ReleaseError, "release branch changed"):
            append_release(repo=self.repo, package=package, require_fresh=concurrent_writer)
        self.assertEqual(self.remote_refs()["refs/heads/release"], self.source)

    def test_collision_never_overwrites(self):
        package = self.assemble()
        path = package / "build/models/part/model.step"
        path.write_text("changed")
        with self.assertRaisesRegex(ReleaseError, "already exists"):
            self.assemble()
        self.assertEqual(path.read_text(), "changed")

    def test_public_row_with_mixed_source_is_rejected(self):
        self.public["models"][0]["built_source_sha"] = "0" * 40
        self.write_evidence()
        bad = self.commit("mixed source")
        with self.assertRaises(PublishError):
            self.assemble(build_sha=bad)

    def test_missing_component_artifact_rejected(self):
        (self.scope / "models/rail/model.step").unlink()
        bad = self.commit("missing rail")
        with self.assertRaises(PublishError):
            self.assemble(build_sha=bad)

    def test_wrong_promotion_tree_rejected(self):
        self.decision["reused"]["receipt"]["source_tree"] = "0" * 40
        self.write_evidence()
        bad = self.commit("wrong receipt")
        with self.assertRaisesRegex(ReleaseError, "receipt differs"):
            self.assemble(build_sha=bad)

    def test_unsupported_baseline_without_full_receipt_rejected(self):
        self.decision["reason"] = "no-proof"
        self.write_evidence()
        bad = self.commit("no proof")
        with self.assertRaisesRegex(ReleaseError, "no supported exact full"):
            self.assemble(build_sha=bad)

    def test_missing_private_proof_rejected(self):
        (self.bundle / "models/rail-private/measurements.json").unlink()
        bad = self.commit("missing private proof")
        with self.assertRaises(FileNotFoundError):
            self.assemble(build_sha=bad)

    def test_different_runtime_image_rejected(self):
        report = self.report(self.proof)
        report["runtime_image"] = {"id": "sha256:" + "b" * 64}
        self.write(self.bundle / "host-performance.json", report)
        bad = self.commit("different runtime")
        with self.assertRaisesRegex(ReleaseError, "runtime image identities differ"):
            self.assemble(build_sha=bad)

    def test_wrong_host_plan_digest_rejected(self):
        report = self.report(self.proof)
        report["plan_sha256"] = "0" * 64
        self.write(self.bundle / "host-performance.json", report)
        bad = self.commit("wrong proof digest")
        with self.assertRaises(ValueError):
            self.assemble(build_sha=bad)

    def test_original_full_stable_build_supported(self):
        self.completed["verification"] = "full"
        for row in self.completed["models"]:
            row["verification"] = "full"
        self.public = {**self.completed, "models": sorted(
            [_with_built_toolchain(row, self.completed)
             for row in self.completed["models"] if not row.get("qualification_only")],
            key=lambda row: row["id"])}
        self.proof = copy.deepcopy(self.completed)
        self.receipt.update(source_sha=self.source, pull_request=None)
        self.write_evidence()
        (self.scope / "stable-publication-verification.json").unlink()
        full = self.commit("full stable build")
        package = self.assemble(build_sha=full)
        manifest = json.loads((package / "manifest.json").read_text())
        self.assertEqual(manifest["build_verification"], "full")
        self.assertEqual(manifest["qualification_source_commit"], self.source)


if __name__ == "__main__":
    unittest.main()
