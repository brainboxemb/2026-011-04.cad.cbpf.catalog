from contextlib import redirect_stdout
import io
import json
import os
import sys
from pathlib import Path
import tempfile
import subprocess
import shutil
import unittest
from unittest.mock import patch
from types import SimpleNamespace

from cad_model_build.publish import _update_scope, _update_test_scope, publish, publish_permanent, PublishError
from test_config import write_project, write_source
from cad_model_build.plan import plan_digest


def write_plan(path: Path, namespace: str, source_sha: str, models: list[dict]) -> dict:
    plan = {
        "schema": 1,
        "namespace": namespace,
        "source_sha": source_sha,
        "forge": {"version": "0.14.0"},
        "solidcraft": {"version": "0.48.1"},
        "models": models,
    }
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(plan), encoding="utf-8")
    return plan


class PublishScopeTests(unittest.TestCase):
    def test_incremental_update_preserves_unselected_active_model(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            worktree = root / "worktree"
            candidate = root / "candidate"
            worktree.mkdir()
            candidate.mkdir()

            durable = worktree / "dev"
            old_a = durable / "models/a"
            old_b = durable / "models/b"
            old_a.mkdir(parents=True)
            old_b.mkdir(parents=True)
            (old_a / "model.sc").write_text("old-a", encoding="utf-8")
            (old_b / "model.sc").write_text("old-b", encoding="utf-8")
            write_plan(
                durable / "build-plan.json",
                "dev",
                "1" * 40,
                [
                    {"id": "a", "built_source_sha": "1" * 40},
                    {"id": "b", "built_source_sha": "1" * 40},
                ],
            )

            new_a = candidate / "models/a"
            new_a.mkdir(parents=True)
            (new_a / "model.sc").write_text("new-a", encoding="utf-8")
            candidate_plan = write_plan(
                candidate / "build-plan.json",
                "dev",
                "2" * 40,
                [{"id": "a", "built_source_sha": "2" * 40}],
            )

            candidate_plan["solidcraft"] = {"version": "0.57.0"}
            _update_scope(
                worktree=worktree,
                candidate_scope=candidate,
                candidate_plan=candidate_plan,
                active_ids={"a", "b"},
                namespace="dev",
                full=False,
            )

            self.assertEqual(
                (durable / "models/a/model.sc").read_text(encoding="utf-8"),
                "new-a",
            )
            self.assertEqual(
                (durable / "models/b/model.sc").read_text(encoding="utf-8"),
                "old-b",
            )
            merged = json.loads(
                (durable / "build-plan.json").read_text(encoding="utf-8")
            )
            self.assertEqual([row["id"] for row in merged["models"]], ["a", "b"])
            self.assertEqual(merged["models"][0]["built_source_sha"], "2" * 40)
            self.assertEqual(merged["models"][1]["built_source_sha"], "1" * 40)
            self.assertEqual(merged["models"][0]["built_toolchain"]["solidcraft"]["version"], "0.57.0")
            self.assertEqual(merged["models"][1]["built_toolchain"]["solidcraft"]["version"], "0.48.1")

    def test_inherited_toolchain_is_retained_and_unknown_legacy_pins_not_guessed(self):
        from cad_model_build.publish import _with_built_toolchain
        pins = {"forge": {"version": "old"}, "solidcraft": {"version": "0.48.1"}}
        plan = {"source_sha": "a" * 40, **pins}
        fresh = _with_built_toolchain({"id": "a", "built_source_sha": "a" * 40}, plan)
        self.assertEqual(fresh["built_toolchain"], pins)
        self.assertEqual(_with_built_toolchain(fresh, {**plan, "source_sha": "b" * 40}), fresh)
        legacy = _with_built_toolchain({"id": "b", "built_source_sha": "b" * 40}, plan)
        self.assertIsNone(legacy["built_toolchain"])
        self.assertIsNone(_with_built_toolchain(legacy, {**plan, "source_sha": "b" * 40})["built_toolchain"])

    def test_explicit_partial_publication_keeps_complete_inventory(self):
        with tempfile.TemporaryDirectory() as tmp:
            worktree = Path(tmp) / "worktree"
            candidate = Path(tmp) / "candidate"
            durable = worktree / "dev"

            def row(name, sha):
                return {"id": name, "built_source_sha": sha,
                        "commands": f"models/{name}/solidcraft.json",
                        "native": {"sc": f"models/{name}/model.sc"},
                        "snapshots": [], "drawings": []}

            for name in ("a", "b"):
                path = durable / "models" / name
                path.mkdir(parents=True)
                (path / "solidcraft.json").write_text("old commands")
                (path / "model.sc").write_text("old " + name)
            write_plan(durable / "build-plan.json", "dev", "1" * 40,
                       [row("a", "1" * 40), row("b", "1" * 40)])
            path = candidate / "models/a"
            path.mkdir(parents=True)
            (path / "model.sc").write_text("new a")
            (path / "solidcraft.json").write_text("new commands")
            plan = write_plan(candidate / "build-plan.json", "dev", "2" * 40,
                              [row("a", "2" * 40)])
            plan["selected_targets"] = ["a"]
            args = dict(worktree=worktree, candidate_scope=candidate,
                        candidate_plan=plan, active_ids={"a", "b"}, namespace="dev", full=False)
            (durable / "models/b/model.sc").unlink()
            with self.assertRaisesRegex(PublishError, "missing published artifact"):
                _update_scope(**args)
            self.assertEqual((durable / "models/a/model.sc").read_text(), "old a")
            (durable / "models/b/model.sc").write_text("old b")
            _update_scope(**args)
            self.assertEqual((durable / "models/a/model.sc").read_text(), "new a")
            self.assertEqual((durable / "models/b/model.sc").read_text(), "old b")
            published = json.loads((durable / "build-plan.json").read_text())
            self.assertEqual([(r["id"], r["built_source_sha"]) for r in published["models"]],
                             [("a", "2" * 40), ("b", "1" * 40)])
            with self.assertRaisesRegex(PublishError, "lacks active model output"):
                _update_scope(**{**args, "active_ids": {"a", "b", "c"}})

    def test_incremental_update_removes_inactive_model(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            worktree = root / "worktree"
            candidate = root / "candidate"
            worktree.mkdir()
            candidate.mkdir()

            stale = worktree / "dev/models/stale"
            stale.mkdir(parents=True)
            (stale / "model.sc").write_text("stale", encoding="utf-8")
            write_plan(
                worktree / "dev/build-plan.json",
                "dev",
                "1" * 40,
                [{"id": "stale", "built_source_sha": "1" * 40}],
            )
            current = candidate / "models/current"
            current.mkdir(parents=True)
            (current / "model.sc").write_text("current", encoding="utf-8")
            candidate_plan = write_plan(
                candidate / "build-plan.json",
                "dev",
                "2" * 40,
                [{"id": "current", "built_source_sha": "2" * 40}],
            )

            _update_scope(
                worktree=worktree,
                candidate_scope=candidate,
                candidate_plan=candidate_plan,
                active_ids={"current"},
                namespace="dev",
                full=False,
            )

            self.assertFalse(stale.exists())
            self.assertTrue((worktree / "dev/models/current/model.sc").is_file())

    def test_rolling_test_scope_overlays_candidate_on_dev_baseline(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            worktree = root / "worktree"
            candidate = root / "candidate"
            worktree.mkdir()
            candidate.mkdir()

            for model_id, content in (
                ("a", "old-a"),
                ("b", "old-b"),
            ):
                model_dir = worktree / "dev/models" / model_id
                model_dir.mkdir(parents=True)
                (model_dir / "model.sc").write_text(content, encoding="utf-8")

            baseline_plan = write_plan(
                worktree / "dev/build-plan.json",
                "dev",
                "1" * 40,
                [
                    {"id": "a", "built_source_sha": "1" * 40},
                    {"id": "b", "built_source_sha": "1" * 40},
                ],
            )
            baseline_plan["source_ref"] = "dev"
            (worktree / "dev/build-plan.json").write_text(
                json.dumps(baseline_plan),
                encoding="utf-8",
            )

            for name in ("main", "exp", "test"):
                (worktree / name).mkdir()
                (worktree / name / "sentinel").write_text(name)
            (worktree / "test/models/stale").mkdir(parents=True)
            (worktree / "test/models/stale/model.sc").write_text("old-test")
            (worktree / "dev/host-performance.json").write_text("old-run")
            (worktree / "dev/performance.json").write_text("old-run")
            (worktree / "dev/qualification").mkdir()
            new_a = candidate / "models/a"
            new_a.mkdir(parents=True)
            (new_a / "model.sc").write_text("new-a", encoding="utf-8")
            (candidate / "host-performance.json").write_text("new-run")
            candidate_plan = write_plan(
                candidate / "build-plan.json",
                "test",
                "2" * 40,
                [{"id": "a", "built_source_sha": "2" * 40}],
            )
            candidate_plan["source_ref"] = "issue/review"
            candidate_plan["forge"]["qualification_ref"] = "f" * 40

            _update_test_scope(
                worktree=worktree,
                candidate_scope=candidate,
                candidate_plan=candidate_plan,
                active_ids={"a", "b"},
                baseline_namespace="dev",
            )

            test_scope = worktree / "test"
            self.assertEqual((test_scope / "host-performance.json").read_text(), "new-run")
            self.assertFalse((test_scope / "performance.json").exists())
            self.assertFalse((test_scope / "qualification").exists())
            self.assertEqual((worktree / "dev/host-performance.json").read_text(), "old-run")
            for name in ("main", "exp"):
                self.assertEqual((worktree / name / "sentinel").read_text(), name)
            with self.assertRaisesRegex(PublishError, "every active"):
                _update_test_scope(worktree=worktree, candidate_scope=candidate,
                                   candidate_plan=candidate_plan, active_ids={"a", "b", "missing"},
                                   baseline_namespace="dev")
            self.assertTrue((test_scope / "models/a/model.sc").is_file())
            self.assertEqual(
                (test_scope / "models/a/model.sc").read_text(encoding="utf-8"),
                "new-a",
            )
            self.assertEqual(
                (test_scope / "models/b/model.sc").read_text(encoding="utf-8"),
                "old-b",
            )
            self.assertFalse((test_scope / "models/stale").exists())

            plan = json.loads(
                (test_scope / "build-plan.json").read_text(encoding="utf-8")
            )
            self.assertEqual(plan["namespace"], "test")
            self.assertEqual(plan["source_ref"], "issue/review")
            self.assertEqual(plan["source_sha"], "2" * 40)
            self.assertEqual(plan["forge"]["qualification_ref"], "f" * 40)
            self.assertEqual([row["id"] for row in plan["models"]], ["a", "b"])
            self.assertEqual(plan["models"][0]["built_source_sha"], "2" * 40)
            self.assertEqual(plan["models"][1]["built_source_sha"], "1" * 40)
            self.assertEqual(plan["models"][1]["built_toolchain"]["solidcraft"],
                             baseline_plan["solidcraft"])

    def test_partial_review_preserves_last_preview_and_marks_missing_variants(self):
        with tempfile.TemporaryDirectory() as tmp:
            worktree = Path(tmp) / "worktree"
            candidate = Path(tmp) / "candidate"
            worktree.mkdir()
            candidate.mkdir()
            baseline = worktree / "dev"
            previous = worktree / "test"
            for scope, name, content in (
                    (baseline, "a", "stable-a"), (previous, "b", "old-review-b"),
                    (candidate, "a", "new-a")):
                root = scope / "models" / name
                root.mkdir(parents=True)
                (root / "model.sc").write_text(content)
            write_plan(baseline / "build-plan.json", "dev", "1" * 40,
                       [{"id": "a", "built_source_sha": "1" * 40}])
            old = write_plan(previous / "build-plan.json", "test", "2" * 40,
                             [{"id": "b", "built_source_sha": "2" * 40,
                               "commands": "models/b/solidcraft.json"}])
            old["source_ref"] = "issue/review"
            (previous / "build-plan.json").write_text(json.dumps(old))
            rows = [{"id": name, "built_source_sha": "3" * 40,
                     "commands": f"models/{name}/solidcraft.json",
                     "native": {"sc": f"models/{name}/model.sc"}}
                    for name in ("a", "b", "c")]
            plan = write_plan(candidate / "build-plan.json", "test", "3" * 40, rows)
            plan["source_ref"] = "issue/review"
            (candidate / "test-preview-results.json").write_text("{}")
            results = {
                "a": {"build_status": "passed", "verification_status": "failed"},
                "b": {"build_status": "failed", "verification_status": "not_run"},
                "c": {"build_status": "failed", "verification_status": "not_run"},
            }
            _update_test_scope(worktree=worktree, candidate_scope=candidate,
                               candidate_plan=plan, active_ids={"a", "b", "c"},
                               baseline_namespace="dev", results=results)
            published = json.loads((previous / "build-plan.json").read_text())
            a, b, c = published["models"]
            self.assertEqual(a["review"]["preview"], "current")
            self.assertEqual(a["review"]["verification_status"], "failed")
            self.assertEqual((previous / "models/a/model.sc").read_text(), "new-a")
            self.assertEqual(b["review"]["preview"], "stale")
            self.assertEqual(b["built_source_sha"], "2" * 40)
            self.assertEqual((previous / "models/b/model.sc").read_text(), "old-review-b")
            self.assertEqual(c["review"]["preview"], "unavailable")
            self.assertIsNone(c["commands"])
            self.assertIsNone(c["built_source_sha"])
            self.assertFalse((previous / "models/c").exists())
            self.assertEqual((baseline / "models/a/model.sc").read_text(), "stable-a")

    def test_rolling_test_cannot_shrink_existing_dev_inventory(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            worktree, candidate = root / "worktree", root / "candidate"
            for name in ("a", "b"):
                (worktree / "dev/models" / name).mkdir(parents=True)
            write_plan(worktree / "dev/build-plan.json", "dev", "1" * 40,
                       [{"id": "a"}, {"id": "b"}])
            (worktree / "test").mkdir()
            (worktree / "test/sentinel").write_text("keep")
            (candidate / "models/a").mkdir(parents=True)
            plan = write_plan(candidate / "build-plan.json", "test", "2" * 40, [{"id": "a"}])
            with self.assertRaisesRegex(PublishError, "cannot remove"):
                _update_test_scope(worktree=worktree, candidate_scope=candidate,
                                   candidate_plan=plan, active_ids={"a"}, baseline_namespace="dev")
            self.assertEqual((worktree / "test/sentinel").read_text(), "keep")

    def test_scope_replacement_preserves_every_sibling(self):
        for namespace in ("main", "dev", "exp"):
            with self.subTest(namespace=namespace), tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp)
                worktree = root / "worktree"
                for name in ("main", "dev", "exp", "test"):
                    (worktree / name).mkdir(parents=True)
                    (worktree / name / "sentinel").write_text(name)
                candidate = root / "candidate"
                (candidate / "models/new").mkdir(parents=True)
                (candidate / "models/new/model.sc").write_text("new")
                plan = write_plan(candidate / "build-plan.json", namespace, "a" * 40, [{"id": "new"}])
                _update_scope(worktree=worktree, candidate_scope=candidate, candidate_plan=plan,
                              active_ids={"new"}, namespace=namespace, full=True)
                self.assertTrue((worktree / namespace / "models/new/model.sc").is_file())
                for name in {"main", "dev", "exp", "test"} - {namespace}:
                    self.assertEqual((worktree / name / "sentinel").read_text(), name)

    def test_invalid_candidate_does_not_replace_existing_scope(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            worktree, candidate = root / "worktree", root / "candidate"
            (worktree / "main").mkdir(parents=True)
            (worktree / "main/sentinel").write_text("keep")
            (candidate / "models/new").mkdir(parents=True)
            plan = write_plan(candidate / "build-plan.json", "main", "a" * 40, [{"id": "new"}])
            for bad, active in (({**plan, "namespace": "dev"}, {"new"}),
                                ({**plan, "models": [{"id": "../dev"}]}, {"new"}),
                                ({**plan, "models": [{"id": "new"}, {"id": "new"}]}, {"new"}),
                                (plan, {"other"}), (plan, {"new", "missing"})):
                with self.subTest(bad=bad, active=active), self.assertRaises(PublishError):
                    _update_scope(worktree=worktree, candidate_scope=candidate, candidate_plan=bad,
                                  active_ids=active, namespace="main", full=True)
                self.assertEqual((worktree / "main/sentinel").read_text(), "keep")
            (candidate / "models/unplanned").mkdir()
            with self.assertRaisesRegex(PublishError, "directories"):
                _update_scope(worktree=worktree, candidate_scope=candidate, candidate_plan=plan,
                              active_ids={"new"}, namespace="main", full=True)

    def test_full_update_replaces_scope(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            worktree = root / "worktree"
            candidate = root / "candidate"
            (worktree / "main/models/old").mkdir(parents=True)
            (worktree / "main/models/old/model.sc").write_text("old", encoding="utf-8")
            (candidate / "models/new").mkdir(parents=True)
            (candidate / "models/new/model.sc").write_text("new", encoding="utf-8")
            candidate_plan = write_plan(
                candidate / "build-plan.json",
                "main",
                "2" * 40,
                [{"id": "new", "built_source_sha": "2" * 40}],
            )

            _update_scope(
                worktree=worktree,
                candidate_scope=candidate,
                candidate_plan=candidate_plan,
                active_ids={"new"},
                namespace="main",
                full=True,
            )

            self.assertFalse((worktree / "main/models/old").exists())
            self.assertTrue((worktree / "main/models/new/model.sc").is_file())


    def test_qualification_only_cases_never_enter_published_scopes(self):
        for namespace, full in (("main", True), ("dev", False), ("test", True)):
            with self.subTest(namespace=namespace), tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp)
                worktree = root / "worktree"
                candidate = root / "candidate"
                for variant in ("box", "box-marked-check"):
                    directory = candidate / "models" / variant
                    directory.mkdir(parents=True)
                    (directory / "model.sc").write_text(variant, encoding="utf-8")
                plan = write_plan(candidate / "build-plan.json", namespace, "2" * 40,
                                  [{"id": "box"},
                                   {"id": "box-marked-check", "qualification_only": True}])
                if namespace == "test":
                    baseline = worktree / "dev/models/box"
                    baseline.mkdir(parents=True)
                    (baseline / "model.sc").write_text("old", encoding="utf-8")
                    write_plan(worktree / "dev/build-plan.json", "dev", "1" * 40,
                               [{"id": "box"}])
                    _update_test_scope(worktree=worktree, candidate_scope=candidate,
                                       candidate_plan=plan, active_ids={"box"},
                                       baseline_namespace="dev")
                else:
                    _update_scope(worktree=worktree, candidate_scope=candidate,
                                  candidate_plan=plan, active_ids={"box"},
                                  namespace=namespace, full=full)
                scope = worktree / namespace
                self.assertTrue((scope / "models/box/model.sc").is_file())
                self.assertFalse((scope / "models/box-marked-check").exists())
                durable = json.loads((scope / "build-plan.json").read_text())
                self.assertEqual([r["id"] for r in durable["models"]], ["box"])
                self.assertTrue((candidate / "models/box-marked-check/model.sc").is_file())
                self.assertEqual(len(plan["models"]), 2)
                completed = scope / "completed-build-plan.json"
                self.assertEqual(completed.read_bytes(), (candidate / "build-plan.json").read_bytes())
                self.assertEqual([row["id"] for row in json.loads(completed.read_text())["models"]],
                                 ["box", "box-marked-check"])


class PermanentPublicationTests(unittest.TestCase):
    def test_experiment_cannot_publish_other_scopes_or_incremental_output(self):
        project = SimpleNamespace(stable_branch="main", development_branch="dev",
                                  experimental_branch="exp", output_root=Path("build"))
        with patch("cad_model_build.publish.load_project", return_value=project), \
             patch("cad_model_build.publish._prepare_worktree") as worktree:
            for namespace, source, full in (("exp", "exp", False), ("test", "exp", True),
                                            ("dev", "exp", True), ("main", "exp", True),
                                            ("exp", "topic", True), ("exp", "dev", True)):
                with self.subTest(namespace=namespace, source=source, full=full), self.assertRaisesRegex(
                        PublishError, "matching EXP source"):
                    publish(repo=Path("."), namespace=namespace, source_ref=source,
                            source_sha="a" * 40, full=full)
            worktree.assert_not_called()

    def test_independent_qualification_cannot_publish(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            project = SimpleNamespace(stable_branch="main", development_branch="dev", experimental_branch="exp",
                                      output_root=Path("build"))
            scope = repo / "build/dev"
            scope.mkdir(parents=True)
            plan = {"schema": 1, "namespace": "dev", "source_ref": "dev",
                    "source_sha": "a"*40, "models": [{"id": "box"}],
                    "publication_previews": False}
            (scope / "build-plan.json").write_text(json.dumps(plan))
            with (patch("cad_model_build.publish.load_project", return_value=project),
                  patch("cad_model_build.publish._prepare_worktree") as worktree):
                with self.assertRaisesRegex(PublishError, "cannot be published"):
                    publish(repo=repo, namespace="dev", source_ref="dev", source_sha="a"*40)
                worktree.assert_not_called()

    def test_publication_skips_no_plan_and_retains_stable_decision(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            project = SimpleNamespace(stable_branch="main", development_branch="dev", experimental_branch="exp",
                                      output_root=Path("build"))
            with patch("cad_model_build.publish.load_project", return_value=project), \
                 patch("cad_model_build.publish.publish", return_value="commit") as publish:
                args = dict(repo=repo, namespace="main", source_ref="main", source_sha="a"*40)
                self.assertIsNone(publish_permanent(**args))
                publish.assert_not_called()
                scope = repo / "build/main"
                scope.mkdir(parents=True)
                (scope / "build-plan.json").write_text("{}")
                decision = repo / "build/stable-publication-verification.json"
                decision.write_text('{"verification":"full","reused":null}')
                self.assertEqual(publish_permanent(**args), "commit")
                self.assertEqual((scope / decision.name).read_text(), decision.read_text())
                publish.assert_called_once_with(**args, full=True)
                with self.assertRaises(PublishError):
                    publish_permanent(**{**args, "namespace": "test", "source_ref": "test"})



class LocalGitPublicationTests(unittest.TestCase):
    """Exercise the real publisher against a disposable local bare repository."""

    def git(self, cwd, *args):
        return subprocess.run(["git", *args], cwd=cwd, check=True,
                              capture_output=True, text=True).stdout.strip()

    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        root = Path(temporary.name)
        self.remote = root / "origin.git"
        self.repo = root / "source"
        self.seed = root / "generated"
        self.repo.mkdir()
        self.seed.mkdir()
        self.git(root, "init", "--bare", str(self.remote))
        for checkout, branch in ((self.repo, "dev"), (self.seed, "build")):
            self.git(checkout, "init", "-b", branch)
            self.git(checkout, "config", "user.name", "Local Test")
            self.git(checkout, "config", "user.email", "test@example.invalid")
            self.git(checkout, "remote", "add", "origin", str(self.remote))
        write_project(self.repo)
        for name in ("a", "b"):
            owner = self.repo / "models" / name
            write_source(owner, "cbpf/model.py")
            (owner / "ci.yml").write_text(
                f"schema: 1\nid: {name}\nbuilder: forge\nsource: cbpf/model.py\n")
        self.git(self.repo, "add", ".")
        self.git(self.repo, "commit", "-m", "source")
        self.sha = self.git(self.repo, "rev-parse", "HEAD")
        for branch in ("dev", "main", "exp", "topic"):
            self.git(self.repo, "push", "origin", f"HEAD:refs/heads/{branch}")
        for scope in ("main", "dev", "exp", "test"):
            self.materialize(self.seed / scope, scope, scope, ("a", "b"), "old")
        self.git(self.seed, "add", ".")
        self.git(self.seed, "commit", "-m", "generated baseline")
        self.git(self.seed, "push", "origin", "build")
        self.publisher = root / "publisher"
        self.git(root, "clone", "--branch", "main", str(self.remote), str(self.publisher))

    def materialize(self, path, namespace, source_ref, ids, content):
        for name in ids:
            directory = path / "models" / name
            directory.mkdir(parents=True)
            (directory / "model.sc").write_text(f"{content}-{name}")
        plan = write_plan(path / "build-plan.json", namespace, self.sha,
                          [{"id": name, "built_source_sha": self.sha} for name in ids])
        plan["source_ref"] = source_ref
        plan["verification"] = "full"
        (path / "build-plan.json").write_text(json.dumps(plan))
        report = {key: plan[key] for key in ("source_sha", "forge", "solidcraft", "verification")}
        report.update(schema=1, status="passed", variant_count=len(ids), plan_sha256=plan_digest(plan))
        (path / "host-performance.json").write_text(json.dumps(report))

    def trees(self):
        return {name: self.git(self.remote, "rev-parse", f"refs/heads/build:{name}")
                for name in ("main", "dev", "exp", "test")}

    def show(self, path):
        return self.git(self.remote, "show", f"refs/heads/build:{path}")

    def test_writer_fetches_only_current_generated_tree(self):
        # The source checkout has never fetched the generated branch.
        # Put a unique blob on the remote, then remove it from the live tree.
        retired = self.seed / "dev" / "retired.bin"
        retired.write_bytes(b"retired CAD artifact" * 10000)
        self.git(self.seed, "add", ".")
        self.git(self.seed, "commit", "-m", "retired CAD artifact")
        old = self.git(self.seed, "rev-parse", "HEAD")
        blob = self.git(self.seed, "rev-parse", "HEAD:dev/retired.bin")
        retired.unlink()
        self.git(self.seed, "add", "-A")
        self.git(self.seed, "commit", "-m", "remove old CAD artifact")
        for scope in ("main", "exp", "test"):
            (self.seed / scope / "unrelated.bin").write_bytes(scope.encode() * 10000)
        self.git(self.seed, "add", ".")
        self.git(self.seed, "commit", "-m", "unrelated current scope blobs")
        tip = self.git(self.seed, "rev-parse", "HEAD")
        unrelated = [
            self.git(self.seed, "rev-parse", f"HEAD:{scope}/unrelated.bin")
            for scope in ("main", "exp", "test")
        ]
        self.git(self.seed, "push", "origin", "build")
        self.git(self.remote, "config", "uploadpack.allowFilter", "true")
        self.git(self.remote, "config", "uploadpack.allowAnySHA1InWant", "true")
        self.git(self.repo, "remote", "set-url", "origin", self.remote.as_uri())
        before = self.trees()
        source = (self.repo / "ci.yml").read_bytes()
        self.materialize(self.repo / "build/dev", "dev", "dev", ("a",), "candidate")
        commit = publish(repo=self.repo, namespace="dev", source_ref="dev",
                         source_sha=self.sha)
        for object_id in (old + "^{commit}", blob, *unrelated):
            result = subprocess.run(
                ["git", "--no-lazy-fetch", "-C", str(self.repo),
                 "cat-file", "-e", object_id], capture_output=True)
            self.assertNotEqual(result.returncode, 0)
        self.assertEqual(self.git(self.repo, "rev-parse", "HEAD"), self.sha)
        self.assertEqual(self.git(self.remote, "rev-parse", commit + "^"), tip)
        self.git(self.remote, "merge-base", "--is-ancestor", old, commit)
        self.assertEqual(self.show("dev/models/a/model.sc"), "candidate-a")
        after = self.trees()
        for scope in ("main", "exp", "test"):
            self.assertEqual(before[scope], after[scope])
        self.assertEqual((self.repo / "ci.yml").read_bytes(), source)
        self.assertEqual(self.git(self.repo, "config", "--get",
                                  "remote.cad-build-writer.partialclonefilter"), "blob:none")
        self.assertEqual(subprocess.run(
            ["git", "config", "--get", "remote.origin.partialclonefilter"],
            cwd=self.repo, capture_output=True).returncode, 1)
        # Ordinary origin fetch must still retrieve a newly introduced source blob.
        self.git(self.publisher, "config", "user.name", "Local Test")
        self.git(self.publisher, "config", "user.email", "test@example.invalid")
        (self.publisher / "source-note.txt").write_text("new source blob")
        self.git(self.publisher, "add", "source-note.txt")
        self.git(self.publisher, "commit", "-m", "source advances")
        self.git(self.publisher, "push", "origin", "HEAD:refs/heads/dev")
        self.git(self.repo, "fetch", "--depth=1", "--no-tags", "origin", "refs/heads/dev")
        new_blob = self.git(self.repo, "rev-parse", "FETCH_HEAD:source-note.txt")
        self.git(self.repo, "--no-lazy-fetch", "cat-file", "-e", new_blob)
        self.assertEqual(self.git(self.repo, "rev-parse", "HEAD"), self.sha)

    def test_writer_refuses_conflicting_promisor_remote(self):
        self.git(self.repo, "remote", "add", "cad-build-writer", str(self.seed))
        before = self.trees()
        self.materialize(self.repo / "build/dev", "dev", "dev", ("a",), "candidate")
        with self.assertRaisesRegex(PublishError, "remote does not match origin"):
            publish(repo=self.repo, namespace="dev", source_ref="dev", source_sha=self.sha)
        self.assertEqual(self.trees(), before)

    def test_writer_logs_unsupported_filter_and_preserves_siblings(self):
        self.git(self.remote, "config", "uploadpack.allowFilter", "false")
        self.git(self.repo, "remote", "set-url", "origin", self.remote.as_uri())
        before = self.trees()
        self.materialize(self.repo / "build/dev", "dev", "dev", ("a",), "candidate")
        output = io.StringIO()
        with redirect_stdout(output):
            publish(repo=self.repo, namespace="dev", source_ref="dev", source_sha=self.sha)
        self.assertIn("server ignored the requested blob filter", output.getvalue())
        self.assertIn("scopes: dev", output.getvalue())
        self.assertEqual(self.show("dev/models/a/model.sc"), "candidate-a")
        self.assertEqual(self.show("dev/models/b/model.sc"), "old-b")
        for scope in ("main", "exp", "test"):
            self.assertEqual(self.trees()[scope], before[scope])

    def test_filtered_rolling_review_materializes_dev_and_test_only(self):
        for scope in ("main", "exp"):
            (self.seed / scope / "unrelated.bin").write_bytes(scope.encode() * 10000)
        self.git(self.seed, "add", ".")
        self.git(self.seed, "commit", "-m", "unrelated current scope blobs")
        self.git(self.seed, "push", "origin", "build")
        self.git(self.remote, "config", "uploadpack.allowFilter", "true")
        self.git(self.remote, "config", "uploadpack.allowAnySHA1InWant", "true")
        for checkout in (self.repo, self.publisher):
            self.git(checkout, "remote", "set-url", "origin", self.remote.as_uri())
        unrelated = [self.git(self.seed, "rev-parse", f"HEAD:{scope}/unrelated.bin")
                     for scope in ("main", "exp")]
        before = self.trees()
        self.materialize(self.repo / "build/test", "test", "topic", ("a",), "candidate")
        publish(repo=self.repo, namespace="test", source_ref="topic", source_sha=self.sha,
                full=True, publisher_repo=self.publisher,
                review_run={"id": 101, "number": 1, "attempt": 1})
        for object_id in unrelated:
            result = subprocess.run(
                ["git", "--no-lazy-fetch", "-C", str(self.publisher),
                 "cat-file", "-e", object_id], capture_output=True)
            self.assertNotEqual(result.returncode, 0)
        self.assertEqual(self.show("test/models/a/model.sc"), "candidate-a")
        self.assertEqual(self.show("test/models/b/model.sc"), "old-b")
        for scope in ("main", "dev", "exp"):
            self.assertEqual(self.trees()[scope], before[scope])

    def test_confirmed_absent_build_branch_initializes_orphan(self):
        self.git(self.seed, "push", "origin", ":build")
        self.materialize(self.repo / "build/dev", "dev", "dev", ("a",), "candidate")
        commit = publish(repo=self.repo, namespace="dev", source_ref="dev",
                         source_sha=self.sha)
        self.assertEqual(self.git(self.remote, "rev-list", "--count", commit), "1")
        self.assertEqual(self.git(self.remote, "ls-tree", "--name-only", commit), "dev")
        self.assertEqual(self.show("dev/models/a/model.sc"), "candidate-a")

    def test_existing_build_branch_fetch_failure_does_not_initialize(self):
        from cad_model_build import publish as publisher
        self.materialize(self.repo / "build/dev", "dev", "dev", ("a",), "candidate")
        before = self.git(self.remote, "rev-parse", "refs/heads/build")
        original = publisher._run
        commands = []

        def fail_fetch(command, *, cwd, check=True):
            commands.append(command)
            if command[:2] == ["git", "fetch"]:
                return subprocess.CompletedProcess(command, 1, "", "transport error")
            return original(command, cwd=cwd, check=check)

        with patch("cad_model_build.publish._run", side_effect=fail_fetch):
            with self.assertRaisesRegex(PublishError, "could not fetch existing"):
                publish(repo=self.repo, namespace="dev", source_ref="dev",
                        source_sha=self.sha)
        self.assertFalse(any(c[:2] == ["git", "switch"] for c in commands))
        self.assertFalse(any(c[:2] == ["git", "push"] for c in commands))
        self.assertEqual(self.git(self.remote, "rev-parse", "refs/heads/build"), before)

    def test_staged_diff_error_is_not_treated_as_a_change(self):
        from cad_model_build import publish as publisher
        self.materialize(self.repo / "build/dev", "dev", "dev", ("a",), "candidate")
        before = self.git(self.remote, "rev-parse", "refs/heads/build")
        original = publisher._run

        def fail_diff(command, *, cwd, check=True):
            if command == ["git", "diff", "--cached", "--quiet"]:
                return subprocess.CompletedProcess(command, 2, "", "diff error")
            return original(command, cwd=cwd, check=check)

        with patch("cad_model_build.publish._run", side_effect=fail_diff):
            with self.assertRaisesRegex(PublishError, "cannot inspect staged"):
                publish(repo=self.repo, namespace="dev", source_ref="dev",
                        source_sha=self.sha)
        self.assertEqual(self.git(self.remote, "rev-parse", "refs/heads/build"), before)

    def test_real_scope_updates_preserve_sibling_trees_and_source_refs(self):
        for namespace, source, ids, full in (
            ("dev", "dev", ("a",), False),
            ("main", "main", ("a", "b"), True),
            ("test", "topic", ("a",), True),
        ):
            with self.subTest(namespace=namespace):
                before = self.trees()
                self.materialize(self.repo / "build" / namespace, namespace, source, ids, namespace)
                review = {"id": 101, "number": 1, "attempt": 1} if namespace == "test" else None
                commit = publish(repo=self.repo, namespace=namespace, source_ref=source,
                                 source_sha=self.sha, full=full, review_run=review,
                                 publisher_repo=self.publisher if review is not None else None)
                self.assertEqual(commit, self.git(self.remote, "rev-parse", "refs/heads/build"))
                after = self.trees()
                self.assertNotEqual(before[namespace], after[namespace])
                for sibling in set(before) - {namespace}:
                    self.assertEqual(before[sibling], after[sibling])
                self.assertEqual(self.show(f"{namespace}/models/a/model.sc"), f"{namespace}-a")
                self.assertEqual(self.show(f"{namespace}/models/b/model.sc"),
                                 "main-b" if namespace == "main" else "old-b")
                plan = json.loads(self.show(f"{namespace}/build-plan.json"))
                self.assertEqual(plan["source_ref"], source)
                self.assertEqual([row["id"] for row in plan["models"]], ["a", "b"])
                original = self.repo / "build" / namespace / "build-plan.json"
                retained = json.loads(self.show(f"{namespace}/completed-build-plan.json"))
                self.assertEqual(retained, json.loads(original.read_text()))
                self.assertEqual([row["id"] for row in retained["models"]], list(ids))
                self.assertNotIn("review_run", retained)
                self.assertEqual(
                    self.git(self.remote, "rev-parse",
                             f"refs/heads/build:{namespace}/completed-build-plan.json"),
                    self.git(self.repo, "hash-object", str(original)))
                completion = json.loads(self.show(f"{namespace}/host-performance.json"))
                self.assertEqual(completion["plan_sha256"], plan_digest(retained))
                self.assertEqual(completion["variant_count"], len(ids))
                if review is not None:
                    self.assertEqual({key: plan["review_run"][key] for key in review}, review)
                    self.assertEqual(plan["review_run"]["candidate_plan_sha256"],
                                     plan_digest(json.loads((self.repo / "build/test/build-plan.json").read_text())))
        for branch in ("main", "dev", "exp", "topic"):
            self.assertEqual(self.git(self.remote, "rev-parse", f"refs/heads/{branch}"), self.sha)

    def test_stable_reuse_publishes_original_archive_or_leaves_all_scopes_unchanged(self):
        before = self.trees()
        scope = self.repo / "build/main"
        self.materialize(scope, "main", "main", ("a", "b"), "candidate")
        plan_path = scope / "build-plan.json"
        plan = json.loads(plan_path.read_text())
        plan["verification"] = "baseline"
        plan_path.write_text(json.dumps(plan))
        report = {key: plan[key] for key in ("source_sha", "forge", "solidcraft", "verification")}
        report.update(schema=1, status="passed", variant_count=2, plan_sha256=plan_digest(plan))
        (scope / "host-performance.json").write_text(json.dumps(report))
        receipt = {"source_sha": "1" * 40, "verification": "full", "pull_request": 17}
        decision = {"verification": "baseline", "reason": "exact-promotion-receipt",
                    "reused": {"receipt": receipt, "stable_source_sha": self.sha,
                               "run_id": 25, "run_attempt": 1}}
        decision_path = self.repo / "build/stable-publication-verification.json"
        decision_path.write_text(json.dumps(decision))

        def publish_stable():
            return publish_permanent(repo=self.repo, namespace="main",
                                     source_ref="main", source_sha=self.sha)

        with self.assertRaisesRegex(PublishError, "matching retained promotion evidence"):
            publish_stable()
        self.assertEqual(self.trees(), before)

        archive = scope / "qualification"
        archive.mkdir()
        proof = archive / "promotion-qualification.json"
        proof.write_text(json.dumps({**receipt, "source_sha": "2" * 40}))
        with self.assertRaisesRegex(PublishError, "matching retained promotion evidence"):
            publish_stable()
        self.assertEqual(self.trees(), before)

        proof.write_text(json.dumps(receipt))
        full_plan = archive / "build-plan.json"
        full_plan.write_text(json.dumps({"source_sha": receipt["source_sha"],
                                         "verification": "full",
                                         "models": [{"id": "a"}, {"id": "private-case"}]}))
        private = archive / "models/private-case"
        private.mkdir(parents=True)
        (private / "model-checks.json").write_text('{"status":"passed"}')
        for wrong in ({**decision, "reused": None},
                      {**decision, "reused": {**decision["reused"], "stable_source_sha": "3" * 40}}):
            decision_path.write_text(json.dumps(wrong))
            with self.assertRaisesRegex(PublishError, "matching retained promotion evidence"):
                publish_stable()
            self.assertEqual(self.trees(), before)
        decision_path.write_text(json.dumps(decision))
        commit = publish_stable()
        self.assertEqual(commit, self.git(self.remote, "rev-parse", "refs/heads/build"))
        after = self.trees()
        self.assertNotEqual(before["main"], after["main"])
        for sibling in ("dev", "exp", "test"):
            self.assertEqual(before[sibling], after[sibling])
        self.assertEqual(self.show("main/qualification/promotion-qualification.json"), proof.read_text())
        self.assertEqual(self.show("main/qualification/build-plan.json"), full_plan.read_text())
        self.assertEqual(self.show("main/qualification/models/private-case/model-checks.json"),
                         '{"status":"passed"}')
        self.assertEqual(json.loads(self.show("main/stable-publication-verification.json")), decision)
        published = json.loads(self.show("main/build-plan.json"))
        self.assertEqual(published["verification"], "baseline")
        self.assertEqual([row["id"] for row in published["models"]], ["a", "b"])

    def test_incremental_publication_replaces_completed_plan_not_public_inventory(self):
        scope = self.repo / "build/dev"
        self.materialize(scope, "dev", "dev", ("a",), "first")
        publish_permanent(repo=self.repo, namespace="dev", source_ref="dev", source_sha=self.sha)
        first = json.loads(self.show("dev/completed-build-plan.json"))
        self.assertEqual([row["id"] for row in first["models"]], ["a"])

        shutil.rmtree(scope)
        self.materialize(scope, "dev", "dev", ("b",), "second")
        publish_permanent(repo=self.repo, namespace="dev", source_ref="dev", source_sha=self.sha)
        second = json.loads(self.show("dev/completed-build-plan.json"))
        self.assertEqual([row["id"] for row in second["models"]], ["b"])
        public = json.loads(self.show("dev/build-plan.json"))
        self.assertEqual([row["id"] for row in public["models"]], ["a", "b"])
        self.assertEqual(self.show("dev/models/a/model.sc"), "first-a")
        self.assertEqual(self.show("dev/models/b/model.sc"), "second-b")
        report = json.loads(self.show("dev/host-performance.json"))
        self.assertEqual(report["plan_sha256"], plan_digest(second))
        self.assertEqual(report["variant_count"], 1)

    def test_exp_replaces_only_its_scope_on_real_git_remote(self):
        before = self.trees()
        self.materialize(self.repo / "build/exp", "exp", "exp", ("a", "b"), "candidate")
        with self.assertRaisesRegex(PublishError, "exactly one active owner"):
            publish_permanent(repo=self.repo, namespace="exp", source_ref="exp", source_sha=self.sha)
        self.assertEqual(before, self.trees())
        shutil.rmtree(self.repo / "build/exp")
        self.git(self.repo, "checkout", "-b", "exp", self.sha)
        config = self.repo / "models/b/ci.yml"
        config.write_text(config.read_text() + "process: false\n")
        self.git(self.repo, "add", "models/b/ci.yml")
        self.git(self.repo, "commit", "-m", "park other experimental owner")
        self.git(self.repo, "push", "origin", "exp")
        original = self.sha
        self.sha = self.git(self.repo, "rev-parse", "HEAD")
        self.materialize(self.repo / "build/exp", "exp", "exp", ("a",), "exp")
        commit = publish_permanent(repo=self.repo, namespace="exp", source_ref="exp", source_sha=self.sha)
        self.assertEqual(commit, self.git(self.remote, "rev-parse", "refs/heads/build"))
        after = self.trees()
        self.assertNotEqual(before["exp"], after["exp"])
        for sibling in ("main", "dev", "test"):
            self.assertEqual(before[sibling], after[sibling])
        self.assertEqual(self.show("exp/models/a/model.sc"), "exp-a")
        plan = json.loads(self.show("exp/build-plan.json"))
        self.assertEqual([row["id"] for row in plan["models"]], ["a"])
        self.assertEqual(plan["source_sha"], self.sha)
        self.assertEqual(plan["source_ref"], "exp")
        for other in ("main", "dev", "topic"):
            self.assertEqual(self.git(self.remote, "rev-parse", f"refs/heads/{other}"), original)

    def test_rolling_publication_cli_imports_only_stable_publisher(self):
        stable_package = self.publisher / "modules/build/src/cad_model_build"
        shutil.copytree(Path(__file__).resolve().parents[1] / "src/cad_model_build",
                        stable_package, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
        self.git(self.publisher, "config", "user.name", "Local Test")
        self.git(self.publisher, "config", "user.email", "test@example.invalid")
        self.git(self.publisher, "add", "modules")
        self.git(self.publisher, "commit", "-m", "stable publication implementation")
        self.git(self.publisher, "push", "origin", "HEAD:refs/heads/main")
        stable_sha = self.git(self.publisher, "rev-parse", "HEAD")

        candidate_package = self.repo / "cad_model_build"
        candidate_package.mkdir()
        (candidate_package / "__init__.py").write_text(
            'raise AssertionError("candidate code was imported")\n')
        self.git(self.repo, "add", "cad_model_build")
        self.git(self.repo, "commit", "-m", "candidate package sentinel")
        self.sha = self.git(self.repo, "rev-parse", "HEAD")
        self.git(self.repo, "push", "origin", "HEAD:refs/heads/topic")
        self.materialize(self.repo / "build/test", "test", "topic", ("a",), "candidate")
        before = self.trees()

        result = subprocess.run(
            [sys.executable, "-m", "cad_model_build.publish",
             "--repo", str(self.repo), "--publisher-repo", ".",
             "--namespace", "test", "--source-ref", "topic",
             "--source-sha", self.sha, "--review-run-id", "101",
             "--review-run-number", "1", "--review-run-attempt", "1", "--full"],
            cwd=self.publisher, check=True, capture_output=True, text=True,
            env={**os.environ, "PYTHONPATH": "modules/build/src",
                 "PYTHONDONTWRITEBYTECODE": "1"})
        commit = self.git(self.remote, "rev-parse", "refs/heads/build")
        self.assertIn(f"Build commit: {commit}", result.stdout)
        after = self.trees()
        self.assertNotEqual(before["test"], after["test"])
        for sibling in ("main", "dev", "exp"):
            self.assertEqual(before[sibling], after[sibling])
        self.assertEqual(self.show("test/models/a/model.sc"), "candidate-a")
        self.assertEqual(self.show("test/models/b/model.sc"), "old-b")
        self.assertEqual(self.git(self.remote, "rev-parse", "refs/heads/main"), stable_sha)
        self.assertEqual(self.git(self.remote, "rev-parse", "refs/heads/topic"), self.sha)

    def test_rolling_publication_rejects_candidate_config_symlink_before_reading(self):
        config = self.repo / "ci.yml"
        config.unlink()
        config.symlink_to(self.publisher / "ci.yml")
        before = self.trees()
        with patch("cad_model_build.publish.load_project") as load:
            with self.assertRaisesRegex(PublishError, "unsafe candidate configuration"):
                publish(repo=self.repo, namespace="test", source_ref="topic",
                        source_sha=self.sha, full=True, publisher_repo=self.publisher,
                        review_run={"id": 101, "number": 1, "attempt": 1})
            load.assert_not_called()
        self.assertEqual(before, self.trees())

    def test_review_requires_identity_and_never_replaces_newer_different_source(self):
        scope = self.repo / "build/test"
        old_sha = self.sha
        self.git(self.repo, "commit", "--allow-empty", "-m", "new review source")
        self.sha = self.git(self.repo, "rev-parse", "HEAD")
        self.git(self.repo, "push", "origin", "HEAD:refs/heads/topic-new")
        self.materialize(scope, "test", "topic-new", ("a",), "new")
        before = self.trees()
        args = dict(repo=self.repo, namespace="test", source_ref="topic-new",
                    source_sha=self.sha, full=True, publisher_repo=self.publisher)
        for invalid in (None, {}, {"id": 20, "number": 2, "attempt": 0}):
            with self.subTest(invalid=invalid), self.assertRaisesRegex(PublishError, "run identity"):
                publish(**args, review_run=invalid)
            self.assertEqual(self.trees(), before)
        new_review = {"id": 20, "number": 2, "attempt": 1}
        new_commit = publish(**args, review_run=new_review)
        self.assertEqual(publish(**args, review_run=new_review), new_commit)
        for invalid in ({"id": 21, "number": 2, "attempt": 2},
                        {"id": 20, "number": 3, "attempt": 2}):
            with self.assertRaisesRegex(PublishError, "inconsistent workflow"):
                publish(**args, review_run=invalid)
        retry = publish(**args, review_run={**new_review, "attempt": 2})
        self.assertNotEqual(retry, new_commit)
        with self.assertRaisesRegex(PublishError, "older"):
            publish(**args, review_run=new_review)
        self.git(self.repo, "checkout", "--detach", old_sha)
        self.sha = old_sha
        shutil.rmtree(scope)
        self.materialize(scope, "test", "topic", ("a",), "old-late")
        with self.assertRaisesRegex(PublishError, "older"):
            publish(repo=self.repo, namespace="test", source_ref="topic",
                    source_sha=old_sha, full=True, publisher_repo=self.publisher,
                    review_run={"id": 10, "number": 1, "attempt": 99})
        self.assertEqual(self.git(self.remote, "rev-parse", "refs/heads/build"), retry)
        self.assertEqual(self.show("test/models/a/model.sc"), "new-a")
        for sibling in ("main", "dev", "exp"):
            self.assertEqual(self.trees()[sibling], before[sibling])

    def test_older_review_loses_concurrent_push_and_cannot_replace_on_retry(self):
        from cad_model_build import publish as publisher
        self.materialize(self.repo / "build/test", "test", "topic", ("a",), "late")
        original_run = publisher._run
        pushes = []

        def concurrent_review(command, *, cwd, check=True):
            if command[:3] == ["git", "push", "origin"]:
                pushes.append(command)
                if len(pushes) == 1:
                    path = self.seed / "test/build-plan.json"
                    plan = json.loads(path.read_text())
                    plan["source_ref"] = "topic-new"
                    plan["review_run"] = {"id": 20, "number": 2, "attempt": 1,
                                          "candidate_plan_sha256": plan_digest(plan)}
                    path.write_text(json.dumps(plan))
                    (self.seed / "test/models/a/model.sc").write_text("newer-a")
                    self.git(self.seed, "add", "test")
                    self.git(self.seed, "commit", "-m", "newer review published")
                    self.git(self.seed, "push", "origin", "build")
            return original_run(command, cwd=cwd, check=check)

        before = self.trees()
        with patch("cad_model_build.publish._run", side_effect=concurrent_review):
            with self.assertRaisesRegex(PublishError, "older"):
                publish(repo=self.repo, namespace="test", source_ref="topic",
                        source_sha=self.sha, full=True, publisher_repo=self.publisher,
                        review_run={"id": 10, "number": 1, "attempt": 1})
        self.assertEqual(len(pushes), 1)
        self.assertEqual(self.show("test/models/a/model.sc"), "newer-a")
        for sibling in ("main", "dev", "exp"):
            self.assertEqual(self.trees()[sibling], before[sibling])

    def test_rolling_publication_requires_separate_fresh_stable_checkout(self):
        scope = self.repo / "build/test"
        self.materialize(scope, "test", "topic", ("a",), "candidate")
        args = dict(repo=self.repo, namespace="test", source_ref="topic",
                    source_sha=self.sha, full=True,
                    review_run={"id": 101, "number": 1, "attempt": 1})
        before = self.trees()
        for publisher in (None, self.repo):
            with self.subTest(publisher=publisher), self.assertRaisesRegex(
                    PublishError, "separate stable publisher"):
                publish(**args, publisher_repo=publisher)
            self.assertEqual(self.trees(), before)
        self.git(self.publisher, "remote", "set-url", "origin", str(self.seed))
        with self.assertRaisesRegex(PublishError, "same origin"):
            publish(**args, publisher_repo=self.publisher)
        self.git(self.publisher, "remote", "set-url", "origin", str(self.remote))
        self.git(self.repo, "commit", "--allow-empty", "-m", "stable moved")
        self.git(self.repo, "push", "origin", "HEAD:refs/heads/main")
        self.git(self.repo, "checkout", "--detach", self.sha)
        with self.assertRaisesRegex(PublishError, "source ref moved: main"):
            publish(**args, publisher_repo=self.publisher)
        self.assertEqual(self.trees(), before)

    def test_rolling_publication_rejects_candidate_routing_changes(self):
        config = self.repo / "ci.yml"
        config.write_text(config.read_text().replace("build_branch: build", "build_branch: other"))
        self.git(self.repo, "add", "ci.yml")
        self.git(self.repo, "commit", "-m", "different generated routing")
        self.sha = self.git(self.repo, "rev-parse", "HEAD")
        self.git(self.repo, "push", "origin", "HEAD:refs/heads/topic")
        self.materialize(self.repo / "build/test", "test", "topic", ("a",), "candidate")
        before = self.trees()
        with self.assertRaisesRegex(PublishError, "routing differs"):
            publish(repo=self.repo, namespace="test", source_ref="topic", source_sha=self.sha,
                    full=True, review_run={"id": 101, "number": 1, "attempt": 1},
                    publisher_repo=self.publisher)
        self.assertEqual(self.trees(), before)

    def test_candidate_artifacts_cannot_copy_links_or_nested_git_metadata(self):
        scope = self.repo / "build/test"
        self.materialize(scope, "test", "topic", ("a",), "candidate")
        args = dict(repo=self.repo, namespace="test", source_ref="topic",
                    source_sha=self.sha, full=True, publisher_repo=self.publisher,
                    review_run={"id": 101, "number": 1, "attempt": 1})
        before = self.trees()
        nested = scope / "models/a/nested"
        nested.mkdir()
        link = nested / "linked.txt"
        link.symlink_to(self.repo / "ci.yml")
        with self.assertRaisesRegex(PublishError, "unsafe publication entry"):
            publish(**args)
        link.unlink()
        marker = nested / ".git"
        marker.write_text("not a repository")
        with self.assertRaisesRegex(PublishError, "unsafe publication entry"):
            publish(**args)
        marker.unlink()
        self.assertEqual(self.trees(), before)
        commit = publish(**args)
        self.assertEqual(self.git(self.remote, "rev-parse", "refs/heads/build"), commit)
        for sibling in ("main", "dev", "exp"):
            self.assertEqual(self.trees()[sibling], before[sibling])
        self.assertEqual(self.git(self.repo, "status", "--porcelain", "--", "ci.yml", "models"), "")

    def test_incomplete_or_mismatched_build_never_writes_generated_branch(self):
        scope = self.repo / "build/dev"
        self.materialize(scope, "dev", "dev", ("a",), "candidate")
        path = scope / "host-performance.json"
        report = json.loads(path.read_text())
        before = self.git(self.remote, "rev-parse", "refs/heads/build")
        for changes in ({"status": "failed"}, {"variant_count": 2},
                        {"plan_sha256": "wrong"}, {"source_sha": "b" * 40}):
            path.write_text(json.dumps({**report, **changes}))
            with self.subTest(changes=changes), self.assertRaisesRegex(PublishError, "completion report"):
                publish(repo=self.repo, namespace="dev", source_ref="dev", source_sha=self.sha)
            self.assertEqual(self.git(self.remote, "rev-parse", "refs/heads/build"), before)
        path.unlink()
        with self.assertRaisesRegex(PublishError, "completion report"):
            publish(repo=self.repo, namespace="dev", source_ref="dev", source_sha=self.sha)
        self.assertEqual(self.git(self.remote, "rev-parse", "refs/heads/build"), before)

    def test_changed_plan_rejected_even_with_previous_passed_report(self):
        scope = self.repo / "build/dev"
        self.materialize(scope, "dev", "dev", ("a",), "candidate")
        path = scope / "build-plan.json"
        plan = json.loads(path.read_text())
        plan["models"][0]["built_source_sha"] = "b" * 40
        path.write_text(json.dumps(plan))
        before = self.git(self.remote, "rev-parse", "refs/heads/build")
        with self.assertRaisesRegex(PublishError, "completion report"):
            publish(repo=self.repo, namespace="dev", source_ref="dev", source_sha=self.sha)
        self.assertEqual(self.git(self.remote, "rev-parse", "refs/heads/build"), before)

    def test_mismatched_checkout_rejected_even_if_remote_source_is_current(self):
        self.materialize(self.repo / "build/dev", "dev", "dev", ("a",), "candidate")
        self.git(self.repo, "commit", "--allow-empty", "-m", "different checkout")
        before = self.git(self.remote, "rev-parse", "refs/heads/build")
        with self.assertRaisesRegex(PublishError, "checked-out source"):
            publish(repo=self.repo, namespace="dev", source_ref="dev", source_sha=self.sha)
        self.assertEqual(self.git(self.remote, "rev-parse", "refs/heads/build"), before)
        self.assertEqual(self.git(self.remote, "rev-parse", "refs/heads/dev"), self.sha)

    def test_stale_source_never_writes_generated_branch(self):
        self.materialize(self.repo / "build/dev", "dev", "dev", ("a",), "candidate")
        self.git(self.repo, "commit", "--allow-empty", "-m", "new source")
        self.git(self.repo, "push", "origin", "dev")
        before = self.git(self.remote, "rev-parse", "refs/heads/build")
        with self.assertRaisesRegex(PublishError, "source ref moved"):
            publish(repo=self.repo, namespace="dev", source_ref="dev", source_sha=self.sha)
        self.assertEqual(self.git(self.remote, "rev-parse", "refs/heads/build"), before)

    def test_non_fast_forward_retry_preserves_concurrent_sibling_update(self):
        from cad_model_build import publish as publisher
        self.git(self.remote, "config", "uploadpack.allowFilter", "true")
        self.git(self.remote, "config", "uploadpack.allowAnySHA1InWant", "true")
        self.git(self.repo, "remote", "set-url", "origin", self.remote.as_uri())
        self.materialize(self.repo / "build/dev", "dev", "dev", ("a",), "candidate")
        original_run = publisher._run
        pushes = []

        def concurrent_push(command, *, cwd, check=True):
            if command[:3] == ["git", "push", "origin"]:
                pushes.append(command)
                if len(pushes) == 1:
                    (self.seed / "exp" / "new.txt").write_text("concurrent")
                    self.git(self.seed, "add", "exp/new.txt")
                    self.git(self.seed, "commit", "-m", "concurrent sibling update")
                    self.git(self.seed, "push", "origin", "build")
            return original_run(command, cwd=cwd, check=check)

        before = self.trees()
        with patch("cad_model_build.publish._run", side_effect=concurrent_push):
            publish(repo=self.repo, namespace="dev", source_ref="dev", source_sha=self.sha)
        self.assertEqual(len(pushes), 2)
        self.assertEqual(self.show("exp/new.txt"), "concurrent")
        self.assertEqual(self.show("dev/models/a/model.sc"), "candidate-a")
        after = self.trees()
        for sibling in ("main", "test"):
            self.assertEqual(before[sibling], after[sibling])
        self.assertEqual(self.git(self.remote, "rev-parse", "refs/heads/dev"), self.sha)


if __name__ == "__main__":
    unittest.main()
