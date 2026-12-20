"""Exercise the actual TEST reuse decision with Git and original CAD evidence."""

from copy import deepcopy
from dataclasses import replace
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest
from unittest.mock import patch

from cad_model_build.config import load_project, read_models
from cad_model_build.input_changes import review_presentation_changes
from cad_model_build.plan import plan_digest, resolve_plan
from cad_model_build.publish import PublishError
from cad_model_build.test_preview import REUSE, require_reused_review, write_results
from cad_model_ci.config import load_build
from cad_model_ci.items import discover_modules
from cad_model_ci.review_reuse import _prior_runs, reuse_review
from cad_model_ci.workflow import test_output


BRANCH = "issue/review"
REPOSITORY = "owner/catalog"
REVIEW = 579


class ReviewReuseTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.repo = self.root / "source"
        self.repo.mkdir()
        self.git("init", "-q")
        self.git("config", "user.email", "test@example.invalid")
        self.git("config", "user.name", "Test")
        self.git("config", "core.filemode", "true")
        self.write(".gitignore", "/build/\n")
        self.write("ci.yml", """schema: 1
branches: {stable: main, development: dev, experimental: exp}
generated: {build_branch: build}
dependencies:
  forge: {repository: brainboxemb/lib.py.cad.cbpf, version: 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', snapshot: step0159}
  solidcraft: {image: ghcr.io/brainboxemb/cad-solidcraft:v0.3.14, version: '0.61.0'}
execution: {import_paths: ['models/**/cbpf']}
roots: {modules: modules, models: models, output: build}
""")
        self.write("modules/pages/ci.yml", """schema: 1
id: pages
kind: python
impact: self
watch: [models/**/model.yml, models/**/page.md]
""")
        self.write("modules/build/ci.yml", "schema: 1\nid: build\nkind: python\nimpact: models\n")
        self.write("models/square/ci.yml",
                   "schema: 1\nid: square\nbuilder: forge\nprocess: false\nsource: cbpf/model.py\n")
        self.write("models/square/cbpf/model.py", "model = None\n")
        self.write("models/square/model.yml", "description: Original\n")
        self.write("models/square/page.md", "Original page\n")
        self.write("build.yml", "schema: 1\nbranch: issue/review\nmodules: [build]\n"
                   "models: [square]\ntasks: [test, build]\nverification: full\n"
                   "output: {scope: test}\n")
        self.base = self.commit()
        self.project = load_project(self.repo)
        self.models = read_models(self.repo, self.project.models_root)
        self.modules = discover_modules(self.repo, self.project)
        self.selection = load_build(self.repo, BRANCH)
        self.original = self.root / "original"
        self.original.mkdir()
        self.plan = resolve_plan(repo=self.repo, project=self.project, models=self.models,
                                 selected_ids=("square",), namespace="test", source_ref=BRANCH,
                                 source_base_ref="dev", verification="full")
        self.artifact()
        self.write("models/square/model.yml", "description: Clear product text\n")
        self.write("docs/dhf/changes/0221-presentation.md", "Text correction\n")
        self.target = self.commit()
        self.event = self.root / "event.json"
        self.event.write_text(json.dumps({"pull_request": {
            "number": REVIEW, "user": {"login": "owner"},
            "head": {"repo": {"full_name": REPOSITORY}, "ref": BRANCH, "sha": self.target},
            "base": {"repo": {"full_name": REPOSITORY}, "ref": "dev"}}}))
        self.env = {"GITHUB_EVENT_NAME": "pull_request", "GITHUB_REPOSITORY": REPOSITORY,
                    "GITHUB_RUN_ID": "11", "GH_TOKEN": "fixture",
                    "GITHUB_EVENT_PATH": str(self.event)}
        self.run = {"id": 10, "run_number": 20, "run_attempt": 1, "head_sha": self.base}
        self.scope = self.repo / "build/test"

    def git(self, *args):
        return subprocess.check_output(["git", "-C", str(self.repo), *args], text=True).strip()

    def write(self, name, content):
        path = self.repo / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
        return path

    def commit(self):
        self.git("add", "-A")
        self.git("commit", "-qm", "change")
        return self.git("rev-parse", "HEAD")

    def artifact(self, *, status="passed"):
        plan = self.plan
        (self.original / "build-plan.json").write_text(json.dumps(plan))
        for row in plan["models"]:
            root = self.original / "models" / row["id"]
            root.mkdir(parents=True, exist_ok=True)
            for name in filter(None, [row["commands"], *row["native"].values()]):
                (self.original / name).write_bytes(b"original CAD artifact")
            (root / "preview-ready.json").write_text(json.dumps({"schema": 1, "id": row["id"]}))
            (root / "verification-scope.json").write_text(json.dumps(
                {"status": status, **({"failure_stage": "verification"} if status == "failed" else {})}))
        (self.original / "host-performance.json").write_text(json.dumps({
            "schema": 1, "status": status, "source_sha": plan["source_sha"],
            "verification": plan["verification"], "forge": plan["forge"],
            "solidcraft": plan["solidcraft"], "variant_count": len(plan["models"]),
            "plan_sha256": plan_digest(plan)}))
        write_results(self.original, plan)

    def reuse(self, *, runs=None, unavailable=False):
        actual_run = subprocess.run

        def run(command, *args, **kwargs):
            if command[:3] != ["gh", "run", "download"]:
                return actual_run(command, *args, **kwargs)
            self.assertEqual(command[3], "10")
            self.assertEqual(command[command.index("--name") + 1], "cad-review-output-pr-579-10-1")
            if unavailable:
                raise subprocess.CalledProcessError(1, command)
            shutil.copytree(self.original, command[command.index("--dir") + 1])
            return subprocess.CompletedProcess(command, 0)

        with (patch.dict(os.environ, self.env),
              patch("cad_model_ci.review_reuse._prior_runs",
                    return_value=iter([self.run] if runs is None else runs)),
              patch("cad_model_ci.review_reuse.subprocess.run", side_effect=run)):
            return reuse_review(self.repo, self.project, BRANCH, self.selection,
                                self.modules, self.models, self.models)

    def test_actual_reuse_and_output_gate_preserve_original_evidence(self):
        self.assertTrue(self.reuse())
        self.assertEqual((self.scope / "build-plan.json").read_bytes(),
                         (self.original / "build-plan.json").read_bytes())
        self.assertEqual((self.scope / "host-performance.json").read_bytes(),
                         (self.original / "host-performance.json").read_bytes())
        result, origin = require_reused_review(self.repo, self.scope, self.plan, self.target)
        self.assertEqual(origin, {"source_sha": self.base, "review": REVIEW,
                                  "run": {"id": 10, "number": 20, "attempt": 1}})
        self.assertEqual(result["square"]["verification_status"], "passed")
        self.assertEqual(test_output(self.repo, BRANCH), {"enabled": "true"})
        (self.scope / "models/square/model.step").unlink()
        with self.assertRaises(ValueError):
            test_output(self.repo, BRANCH)

    def current_candidate(self):
        plan = resolve_plan(repo=self.repo, project=self.project, models=self.models,
                            selected_ids=("square",), namespace="test", source_ref=BRANCH,
                            source_base_ref="dev", verification="full")
        self.scope.mkdir(parents=True, exist_ok=True)
        (self.scope / "build-plan.json").write_text(json.dumps(plan))
        return plan

    def test_current_output_gate_requires_exact_committed_model_request(self):
        plan = self.current_candidate()
        self.assertEqual(test_output(self.repo, BRANCH), {"enabled": "true"})
        for field, value in (("verification", "baseline"), ("models", []),
                             ("forge", {**plan["forge"], "version": "c" * 40}),
                             ("solidcraft", {**plan["solidcraft"], "version": "other"})):
            with self.subTest(field=field):
                (self.scope / "build-plan.json").write_text(
                    json.dumps({**plan, field: value}))
                with self.assertRaisesRegex(ValueError, "current CAD request"):
                    test_output(self.repo, BRANCH)
        for field, value in (("owner", "unrequested"), ("commands", "other.json"),
                             ("built_source_sha", self.base)):
            with self.subTest(field=field):
                wrong = deepcopy(plan)
                wrong["models"][0][field] = value
                (self.scope / "build-plan.json").write_text(json.dumps(wrong))
                with self.assertRaisesRegex(ValueError, "current CAD request"):
                    test_output(self.repo, BRANCH)
        (self.scope / "build-plan.json").write_text(json.dumps(plan))
        self.write("models/square/cbpf/model.py", "dirty input")
        with self.assertRaisesRegex(ValueError, "not clean"):
            test_output(self.repo, BRANCH)

    def test_current_output_gate_rejects_artifact_links_and_nested_git(self):
        self.current_candidate()
        unsafe = self.scope / "unsafe"
        unsafe.symlink_to(self.repo / "ci.yml")
        with self.assertRaisesRegex(PublishError, "unsafe publication entry"):
            test_output(self.repo, BRANCH)
        unsafe.unlink()
        (self.scope / ".git").mkdir()
        with self.assertRaisesRegex(PublishError, "unsafe publication entry"):
            test_output(self.repo, BRANCH)

    def test_failed_missing_or_already_reused_artifact_falls_back(self):
        self.assertFalse(self.reuse(unavailable=True))
        self.assertFalse(self.scope.exists())
        self.artifact(status="failed")
        self.assertFalse(self.reuse())
        self.artifact()
        (self.original / REUSE).write_text("{}")
        self.assertFalse(self.reuse())
        self.assertFalse(self.scope.exists())

    def test_changed_request_geometry_modes_and_declared_dependencies_refuse_reuse(self):
        for path, content in (
            ("models/square/cbpf/model.py", "different geometry"),
            ("models/square/ci.yml", "different camera or configuration"),
            ("build.yml", "different work request"),
            ("modules/build/ci.yml", "different software"),
            ("models/square/extra.md", "unknown input"),
        ):
            with self.subTest(path=path):
                self.git("reset", "--hard", self.target)
                self.write(path, content)
                target = self.commit()
                self.assertIsNone(review_presentation_changes(self.repo, self.base, target, self.models))
        self.git("reset", "--hard", self.target)
        self.git("update-index", "--chmod=+x", "models/square/model.yml")
        self.git("commit", "-qm", "mode change")
        target = self.git("rev-parse", "HEAD")
        self.assertIsNone(review_presentation_changes(self.repo, self.base, target, self.models))
        self.git("reset", "--hard", self.target)
        watched = tuple(replace(m, watch=(*m.watch, "models/square/model.yml")) for m in self.models)
        self.assertIsNone(review_presentation_changes(self.repo, self.base, self.target, watched))
        self.write("models/square/model.yml", "dirty checkout")
        self.assertIsNone(review_presentation_changes(self.repo, self.base, self.target, self.models))

    def test_run_discovery_rejects_other_review_repository_and_failed_run(self):
        run = {**self.run, "head_branch": BRANCH, "path": ".github/workflows/ci.yml",
               "event": "pull_request", "status": "completed", "conclusion": "success",
               "repository": {"full_name": REPOSITORY},
               "head_repository": {"full_name": REPOSITORY},
               "actor": {"login": "owner"}, "pull_requests": [{"number": REVIEW}]}
        rejected = [
            {**run, "id": 11},
            {**run, "pull_requests": [{"number": 580}]},
            {**run, "head_repository": {"full_name": "other/catalog"}},
            {**run, "conclusion": "failure"},
            {**run, "actor": {"login": "other"}},
        ]
        with patch("cad_model_ci.review_reuse._json", return_value={"workflow_runs": [*rejected, run]}):
            self.assertEqual(list(_prior_runs(REPOSITORY, BRANCH, REVIEW, 11, "fixture")), [run])
