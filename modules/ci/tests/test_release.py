"""Real Git release fixtures using the existing MAIN and promotion validators."""
import copy
import hashlib
import json
from pathlib import Path
import subprocess
import tempfile
import unittest

from cad_model_build.config import load_project
from cad_model_build.plan import plan_digest, resolve_plan
from cad_model_build.publish import _with_built_toolchain, PublishError
from cad_model_build.release import GitSnapshot, ReleaseError, verify_package_files
from cad_model_ci.items import discover_models, discover_modules
from cad_model_ci.promotion import receipt
from cad_model_ci.release import assemble_main_release
from cad_model_ci.release_preview import prepare_preview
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
            (owner / "ci.yml").write_text(config)
        module = self.repo / "modules/build"
        module.mkdir(parents=True)
        (module / "ci.yml").write_text("schema: 1\nid: build\nkind: python\n")
        (module / "pyproject.toml").write_text("# fixture build module\n")
        self.commit("main base")
        self.git("switch", "-c", "dev")
        (self.repo / "LICENSE").write_text("Fixture license\n")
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
        self.assertEqual(manifest["public_variants"], ["assembly"])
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
