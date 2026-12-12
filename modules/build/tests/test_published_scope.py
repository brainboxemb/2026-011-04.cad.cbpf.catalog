"""Verify the durable MAIN inventory against the actual executed plan."""

import copy
import json
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

from cad_model_build.config import discover_models, load_project
from cad_model_build.drawing_artifacts import attach_drawing_artifacts
from cad_model_build.plan import plan_digest, resolve_plan, write_plan
from cad_model_build.publish import (_update_scope, _verify_generated_files, PublishError,
                                     published_main_snapshot, publish_permanent,
                                     require_current_main_output, validate_complete_main_scope)
from test_config import write_project, write_source


class PublishedScopeTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        root = Path(directory.name)
        self.repo = root / "source"
        self.repo.mkdir()
        write_project(self.repo)
        for owner in ("box", "parked"):
            model = self.repo / "models" / owner
            write_source(model, "cbpf/model.py")
            config = f"schema: 1\nid: {owner}\nbuilder: forge\nsource: cbpf/model.py\n"
            if owner == "box":
                write_source(model, "cbpf/check.py")
                config += ("artifacts: [stl]\nsnapshots:\n  - name: side.png\n"
                           "qualifications:\n  - id: box-check\n    source: cbpf/check.py\n")
            else:
                config += "process: false\n"
            (model / "ci.yml").write_text(config)
        self.git("init", "-q")
        self.git("config", "user.email", "test@example.invalid")
        self.git("config", "user.name", "Test")
        self.git("add", ".")
        self.git("commit", "-qm", "model configuration")
        self.source = self.git("rev-parse", "HEAD")
        self.project = load_project(self.repo)
        self.models = discover_models(self.repo, self.project)
        self.candidate = root / "candidate"
        plan = resolve_plan(repo=self.repo, project=self.project, models=self.models,
                            selected_ids=("box",), namespace="main", source_ref="main",
                            verification="baseline")
        for row in plan["models"]:
            for path in (row["commands"], *row["native"].values(),
                         *(item["path"] for item in row["snapshots"])):
                if path is not None:
                    self.file(self.candidate / path, b"fixture")
        drawing = self.candidate / "models/box/drawings"
        self.file(drawing / "detail.pdf", b"%PDF-1.4 fixture")
        self.file(drawing / "detail.png", b"\x89PNG\r\n\x1a\nfixture")
        self.write(drawing / "detail.json", {"sheets": [{}]})
        self.write(drawing.parent / "drawing-artifacts.json",
                   [{"name": "Detail", "origin": "cbpf-native",
                     "path": "drawings/detail.pdf", "preview": "drawings/detail.png",
                     "inspect": "drawings/detail.json"}])
        attach_drawing_artifacts(self.candidate, plan)
        write_plan(self.candidate, plan)
        self.report(self.candidate, plan)
        self.scope = root / "generated/main"
        _update_scope(worktree=self.scope.parent, candidate_scope=self.candidate,
                      candidate_plan=plan, active_ids={"box"}, namespace="main", full=True)
        self.completed = self.read(self.scope / "completed-build-plan.json")
        self.public = self.read(self.scope / "build-plan.json")
        self.backup = root / "original"
        shutil.copytree(self.scope, self.backup)

    def git(self, *args):
        return subprocess.check_output(["git", "-C", str(self.repo), *args], text=True).strip()

    def file(self, path, data):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)

    def write(self, path, data):
        self.file(path, json.dumps(data).encode())

    def read(self, path):
        return json.loads(path.read_text())

    def report(self, scope, plan):
        report = {key: plan[key] for key in ("source_sha", "verification", "forge", "solidcraft")}
        self.write(scope / "host-performance.json",
                   {**report, "schema": 1, "status": "passed",
                    "variant_count": len(plan["models"]), "plan_sha256": plan_digest(plan)})

    def restore(self):
        shutil.rmtree(self.scope)
        shutil.copytree(self.backup, self.scope)

    def validate(self):
        return validate_complete_main_scope(self.repo, self.scope, self.project, self.models)

    def assert_rejected(self):
        with self.assertRaises(PublishError):
            self.validate()

    def test_complete_scope_is_read_only_and_preserves_original_case_inventory(self):
        def files():
            return {p.relative_to(self.scope): p.read_bytes()
                    for p in self.scope.rglob("*") if p.is_file()}
        before = files()
        refs = self.git("show-ref")
        self.assertEqual(self.validate(), self.completed)
        self.assertEqual([r["id"] for r in self.completed["models"]], ["box", "box-check"])
        self.assertEqual([r["id"] for r in self.public["models"]], ["box"])
        self.assertFalse((self.scope / "models/box-check").exists())
        self.assertEqual(files(), before)
        self.assertEqual(self.git("show-ref"), refs)

    def test_missing_plan_or_failed_completion_rejects_reuse(self):
        for name in ("completed-build-plan.json", "build-plan.json", "host-performance.json"):
            with self.subTest(name=name):
                self.restore()
                (self.scope / name).unlink()
                self.assert_rejected()
        for change in ({"status": "failed"}, {"variant_count": 1}, {"plan_sha256": "wrong"}):
            with self.subTest(change=change):
                self.restore()
                path = self.scope / "host-performance.json"
                self.write(path, {**self.read(path), **change})
                self.assert_rejected()

    def test_completed_plan_must_match_current_inventory_and_configuration(self):
        # Even a recomputed host digest cannot hide a changed required input.
        mutations = (
            lambda p: p.update(namespace="dev"),
            lambda p: p.update(source_ref="test"),
            lambda p: p.update(source_sha="invalid"),
            lambda p: p.update(verification="focused"),
            lambda p: p.update(publication_previews=False),
            lambda p: p["models"].pop(),
            lambda p: p["models"].append(copy.deepcopy(p["models"][0])),
            lambda p: p["models"][0].update(built_source_sha="f" * 40),
            lambda p: p["models"][0].update(commands="models/box/../other.json"),
            lambda p: p["forge"].update(version="different"),
            lambda p: p["solidcraft"].update(image="different"),
            lambda p: p["execution"].update(native_workers=99),
        )
        for mutate in mutations:
            with self.subTest(mutation=mutate):
                self.restore()
                plan = copy.deepcopy(self.completed)
                mutate(plan)
                self.write(self.scope / "completed-build-plan.json", plan)
                self.report(self.scope, plan)
                self.assert_rejected()

    def test_public_plan_cannot_claim_inherited_or_private_rows(self):
        mutations = (
            lambda p: p.update(source_sha="f" * 40),
            lambda p: p["models"][0].update(built_source_sha="f" * 40),
            lambda p: p["models"][0]["built_toolchain"]["forge"].update(version="wrong"),
            lambda p: p["models"].append(self.completed["models"][1]),
            lambda p: p["models"].clear(),
        )
        for mutate in mutations:
            with self.subTest(mutation=mutate):
                self.restore()
                plan = copy.deepcopy(self.public)
                mutate(plan)
                self.write(self.scope / "build-plan.json", plan)
                self.assert_rejected()

    def test_missing_empty_linked_and_unexpected_artifacts_are_rejected(self):
        row = self.public["models"][0]
        paths = (row["commands"], *row["native"].values(),
                 *(item["path"] for item in row["snapshots"]),
                 "models/box/drawing-artifacts.json", "models/box/drawings/detail.pdf",
                 "models/box/drawings/detail.png", "models/box/drawings/detail.json")
        for path in paths:
            with self.subTest(path=path):
                self.restore()
                (self.scope / path).unlink()
                self.assert_rejected()
        self.restore()
        (self.scope / row["native"]["sc"]).write_bytes(b"")
        self.assert_rejected()
        self.restore()
        linked = self.scope / row["native"]["step"]
        linked.unlink()
        linked.symlink_to(self.backup / row["native"]["step"])
        self.assert_rejected()
        self.restore()
        (self.scope / "models/extra").mkdir()
        self.assert_rejected()
        self.restore()
        (self.scope / "models/box/.git").mkdir()
        self.assert_rejected()

    def test_drawing_manifest_must_match_completed_plan(self):
        path = self.scope / "models/box/drawing-artifacts.json"
        records = self.read(path)
        records[0]["name"] = "Different drawing"
        self.write(path, records)
        self.assert_rejected()
        self.restore()
        (self.scope / "models/box/drawings/detail.pdf").write_bytes(b"wrong format")
        self.assert_rejected()

    def remote_fixture(self):
        root = self.repo.parent
        remote = root / "origin.git"
        generated = self.scope.parent

        def run(path, *args):
            return subprocess.check_output(["git", "-C", str(path), *args], text=True).strip()

        run(root, "init", "--bare", str(remote))
        self.git("remote", "add", "origin", str(remote))
        self.git("push", "origin", "HEAD:refs/heads/main")
        run(generated, "init", "-b", "build")
        run(generated, "config", "user.email", "test@example.invalid")
        run(generated, "config", "user.name", "Test")
        self.file(generated / "dev/sentinel", b"initial dev")
        self.file(generated / "test/sentinel", b"initial test")
        run(generated, "add", ".")
        run(generated, "commit", "-qm", "generated catalog")
        run(generated, "remote", "add", "origin", str(remote))
        run(generated, "push", "origin", "build")
        return remote, generated, run

    def snapshot_evidence(self):
        with published_main_snapshot(self.repo, self.project) as (scope, identity):
            completed = validate_complete_main_scope(self.repo, scope, self.project, self.models)
            return {**identity, "model_source_sha": completed["source_sha"],
                    "completed_plan_sha256": plan_digest(completed)}

    def test_exact_generated_snapshot_materializes_only_main_and_checks_blob_bytes(self):
        remote, generated, run = self.remote_fixture()
        refs = run(remote, "show-ref")
        worktrees = self.git("worktree", "list", "--porcelain")
        with published_main_snapshot(self.repo, self.project) as (scope, identity):
            self.assertEqual(identity["generated_sha"], run(generated, "rev-parse", "HEAD"))
            self.assertEqual(identity["scope_tree"], run(generated, "rev-parse", "HEAD:main"))
            self.assertEqual({p.name for p in scope.parent.iterdir()}, {".git", "main"})
            self.assertEqual(validate_complete_main_scope(
                self.repo, scope, self.project, self.models), self.completed)
            changed = scope / "models/box/model.sc"
            changed.write_bytes(b"changed")
            with self.assertRaisesRegex(PublishError, "differs from Git"):
                _verify_generated_files(self.repo, scope, identity["scope_tree"])
        self.assertFalse(scope.exists())
        self.assertEqual(self.git("worktree", "list", "--porcelain"), worktrees)
        self.assertEqual(run(remote, "show-ref"), refs)

    def test_generated_snapshot_rejects_nonregular_git_entries_and_cleans_up(self):
        remote, generated, run = self.remote_fixture()
        worktrees = self.git("worktree", "list", "--porcelain")
        run(generated, "update-index", "--chmod=+x", "main/models/box/model.sc")
        run(generated, "commit", "-qm", "invalid generated mode")
        run(generated, "push", "origin", "build")
        with self.assertRaisesRegex(PublishError, "unsafe tracked"):
            with published_main_snapshot(self.repo, self.project):
                self.fail("executable artifact accepted")
        self.assertEqual(self.git("worktree", "list", "--porcelain"), worktrees)

    def test_reused_publication_is_noop_and_accepts_only_unchanged_main_tree(self):
        remote, generated, run = self.remote_fixture()
        evidence = self.snapshot_evidence()
        receipt = {"source_sha": self.source, "source_tree": self.git("rev-parse", "HEAD^{tree}"),
                   "verification": "full", "pull_request": 17}
        decision = {"verification": "reused", "reused": {"receipt": receipt,
                    "stable_source_sha": self.source, "run_id": 25, "run_attempt": 1},
                    "reused_publication": evidence}
        output = self.repo / "build"
        decision_path = output / "stable-publication-verification.json"
        proof = output / "retained-promotion/reused-promotion-evidence/promotion-qualification.json"
        self.write(decision_path, decision)
        self.write(proof, receipt)

        def publish():
            return publish_permanent(repo=self.repo, namespace="main",
                                     source_ref="main", source_sha=self.source)

        before = run(remote, "show-ref")
        self.assertIsNone(publish())
        self.assertEqual(run(remote, "show-ref"), before)
        proof.unlink()
        with self.assertRaisesRegex(PublishError, "matching retained"):
            publish()
        self.write(proof, {**receipt, "source_sha": "f" * 40})
        with self.assertRaisesRegex(PublishError, "matching retained"):
            publish()
        self.write(proof, receipt)
        local_plan = output / "main/build-plan.json"
        self.write(local_plan, {})
        with self.assertRaisesRegex(PublishError, "matching retained"):
            publish()
        local_plan.unlink()
        self.assertEqual(run(remote, "show-ref"), before)

        # A concurrent DEV or TEST update must not invalidate an identical MAIN tree.
        self.file(generated / "dev/sentinel", b"new dev")
        run(generated, "add", "dev")
        run(generated, "commit", "-qm", "new sibling")
        run(generated, "push", "origin", "build")
        sibling = run(remote, "show-ref")
        self.assertIsNone(publish())
        self.assertEqual(run(remote, "show-ref"), sibling)

        wrong = {**evidence, "scope_tree": run(generated, "rev-parse", "HEAD:dev")}
        with self.assertRaisesRegex(PublishError, "generated revision"):
            require_current_main_output(self.repo, self.project, self.source, wrong)

        self.file(generated / "main/models/box/model.sc", b"new main")
        run(generated, "add", "main")
        run(generated, "commit", "-qm", "new main")
        run(generated, "push", "origin", "build")
        changed = run(remote, "show-ref")
        with self.assertRaisesRegex(PublishError, "scope moved"):
            publish()
        self.assertEqual(run(remote, "show-ref"), changed)

    def test_reused_publication_rejects_stale_main_source(self):
        remote, generated, run = self.remote_fixture()
        evidence = self.snapshot_evidence()
        old = self.source
        self.git("commit", "--allow-empty", "-qm", "new stable source")
        self.git("push", "origin", "HEAD:refs/heads/main")
        self.git("checkout", "--detach", old)
        with self.assertRaisesRegex(PublishError, "source ref moved"):
            require_current_main_output(self.repo, self.project, old, evidence)
