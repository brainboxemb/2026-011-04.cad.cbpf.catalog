from pathlib import Path
from tempfile import TemporaryDirectory
import json
import subprocess
from copy import deepcopy
import unittest
from types import SimpleNamespace
from unittest.mock import patch

from cad_model_build.config import load_project as read_project
from cad_model_build.plan import resolve_plan, source_sha
from cad_model_ci.items import discover_models

from cad_model_ci.workflow import (pages_route, rolling_source, test_output, qualification_summary,
                                   review_request, stage_review_candidate, require_permanent_source,
                                   prepare_source_history, require_qualified_source)


class WorkflowAdapterTests(unittest.TestCase):
    project = SimpleNamespace(stable_branch="main", development_branch="dev",
                              experimental_branch="exp", output_root=Path("build"))

    def setUp(self):
        loader = patch("cad_model_ci.workflow.load_project", return_value=self.project)
        loader.start()
        self.addCleanup(loader.stop)

    def test_permanent_source_checks_event_checkout_and_remote_ref(self):
        repo = Path(".")
        sha = "a" * 40
        with patch("cad_model_ci.workflow.source_sha", return_value=sha), patch(
                "cad_model_ci.workflow.subprocess.check_output",
                return_value=f"{sha}\trefs/heads/dev\n") as remote:
            require_permanent_source(repo, branch="dev", event_sha=sha)
            require_permanent_source(repo, branch="dev", event_sha=sha, requested_sha=sha)
            remote.assert_called_with(
                ["git", "-C", str(repo), "ls-remote", "--heads", "origin", "refs/heads/dev"],
                text=True)
            with self.assertRaisesRegex(ValueError, "event revision"):
                require_permanent_source(repo, branch="dev", event_sha=sha,
                                         requested_sha="b" * 40)
            remote.return_value = f"{sha}\trefs/heads/exp\n"
            require_permanent_source(repo, branch="exp", event_sha=sha, requested_sha=sha)
            with self.assertRaisesRegex(ValueError, "configured permanent"):
                require_permanent_source(repo, branch="topic", event_sha=sha)
            remote.return_value = f"{'b' * 40}\trefs/heads/dev\n"
            with self.assertRaisesRegex(ValueError, "ref moved or is stale"):
                require_permanent_source(repo, branch="dev", event_sha=sha)
            remote.return_value = ""
            with self.assertRaisesRegex(ValueError, "ref moved or is stale"):
                require_permanent_source(repo, branch="dev", event_sha=sha)
        with patch("cad_model_ci.workflow.source_sha", return_value="b" * 40):
            with self.assertRaisesRegex(ValueError, "checked-out source"):
                require_permanent_source(repo, branch="main", event_sha=sha)

    def test_qualification_requires_exact_ancestry_and_development_branch(self):
        repo = Path(".")
        source, dispatch = "a"*40, "b"*40
        with (patch("cad_model_ci.workflow.source_sha", return_value=source),
              patch("cad_model_ci.workflow.require_exact_history") as history,
              patch("cad_model_ci.workflow.subprocess.run") as git):
            git.return_value.returncode = 0
            summary = require_qualified_source(repo, branch="dev", source=source,
                                               dispatch_sha=dispatch)
            self.assertIn(source, summary)
            self.assertIn(dispatch, summary)
            history.assert_called_once_with(repo, source, dispatch)
            git.assert_called_once_with(["git", "-C", ".", "merge-base", "--is-ancestor",
                                         source, dispatch], capture_output=True)
            git.return_value.returncode = 1
            with self.assertRaisesRegex(ValueError, "not an ancestor"):
                require_qualified_source(repo, branch="dev", source=source, dispatch_sha=dispatch)
            for branch, sha in (("main", source), ("dev", "dev"), ("dev", dispatch)):
                with self.assertRaises(ValueError):
                    require_qualified_source(repo, branch=branch, source=sha, dispatch_sha=dispatch)
            history.reset_mock()
            prepare_source_history(repo, source)
            history.assert_called_once_with(repo, source)
            with self.assertRaises(ValueError):
                prepare_source_history(repo, dispatch)

    def test_rolling_candidate_routes_and_missing_build(self):
        with TemporaryDirectory() as tmp:
            repo = Path(tmp)
            self.assertEqual(pages_route(repo, "dev", "main", True),
                             {"scope": "dev", "rolling": "false"})
            self.assertEqual(pages_route(repo, "topic", "main", True)["scope"], "main")
            (repo / "build.yml").write_text(
                "schema: 1\nbranch: topic\nmodules: []\nmodels: all\ntasks: [build]\noutput: {scope: test}\n")
            self.assertEqual(pages_route(repo, "topic", "dev", True)["rolling"], "true")
            self.assertEqual(pages_route(repo, "topic", "dev", False)["rolling"], "false")
            self.assertEqual(pages_route(repo, "topic", "main", True),
                             {"scope": "main", "rolling": "false"})
            self.assertEqual(pages_route(repo, "topic", "", True)["rolling"], "false")
            with self.assertRaisesRegex(ValueError, "was not built"):
                test_output(repo, "topic")
            plan = repo / "build/test/build-plan.json"
            plan.parent.mkdir(parents=True)
            good = {"schema": 1, "namespace": "test", "source_sha": "a" * 40,
                    "source_ref": "topic"}
            plan.write_text(json.dumps(good))
            with patch("cad_model_ci.workflow.source_sha", return_value="a" * 40):
                self.assertEqual(test_output(repo, "topic"), {"enabled": "true"})
                self.assertEqual(test_output(repo, "other"), {"enabled": "false"})
                self.assertEqual(test_output(repo, "exp"), {"enabled": "false"})
                self.assertEqual(test_output(repo, "dev"), {"enabled": "false"})
                self.assertEqual(pages_route(repo, "topic", "exp", True),
                                 {"scope": "exp", "rolling": "false"})
                plan.write_text(json.dumps({**good, "source_sha": "b" * 40}))
                with self.assertRaisesRegex(ValueError, "checked-out source"):
                    test_output(repo, "topic")
                plan.write_text(json.dumps({**good, "source_ref": "other"}))
                with self.assertRaisesRegex(ValueError, "checked-out source"):
                    test_output(repo, "topic")

    def test_rolling_source_must_be_exact_and_single_line(self):
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / "build-plan.json"
            self.assertEqual(rolling_source(path, self.project), {"exists": "false"})
            good = {"schema": 1, "namespace": "test", "source_sha": "a"*40, "source_ref": "topic"}
            path.write_text(json.dumps(good))
            self.assertEqual(rolling_source(path, self.project),
                             {"exists": "true", "source_sha": "a"*40, "source_ref": "topic"})
            for bad in ({"source_sha": "z"*40}, {"source_ref": "bad\nnext=evil"},
                        {"source_ref": ""}, {"source_ref": "exp"}, {"source_ref": "dev"},
                        {"namespace": "exp"}, {"publication_previews": False}):
                path.write_text(json.dumps({**good, **bad}))
                with self.assertRaises(ValueError):
                    rolling_source(path, self.project)

    def test_review_request_matches_exact_open_pr_run_and_artifact(self):
        repository = "owner/repo"
        sha = "a" * 40
        identity = {"full_name": repository, "id": 20}
        workflow = {"id": 10, "path": ".github/workflows/ci.yml"}
        run = {"id": 11, "workflow_id": 10, "path": workflow["path"],
               "run_attempt": 2, "run_number": 5, "event": "pull_request",
               "status": "completed", "conclusion": "success",
               "head_branch": "issue/review", "head_sha": sha,
               "repository": identity, "head_repository": identity, "pull_requests": []}
        pr = {"number": 12, "state": "open",
              "head": {"repo": identity, "ref": "issue/review", "sha": sha},
              "base": {"repo": identity, "ref": "dev"}}
        jobs = {"total_count": 1, "jobs": [
            {"name": "ci", "run_id": 11, "run_attempt": 2, "head_sha": sha,
             "status": "completed", "conclusion": "success",
             "steps": [{"name": step, "status": "completed", "conclusion": "success"}
                       for step in ("Run selected project items", "Detect rolling test output",
                                    "Upload rolling test candidate")]}]}
        artifacts = {"total_count": 1, "artifacts": [
            {"id": 13, "name": "cad-test-output-pr-12-11-2", "expired": False, "size_in_bytes": 100,
             "workflow_run": {"id": 11, "head_branch": "issue/review", "head_sha": sha,
                              "repository_id": 20, "head_repository_id": 20}}]}
        args = dict(project=self.project, repository=repository, token="test-token",
                    pr_number=12, run_id=11, attempt=2, sha=sha)
        with patch("cad_model_ci.workflow._json", side_effect=[workflow, run, pr, jobs, artifacts]) as api:
            self.assertEqual(review_request(**args), {
                "source_ref": "issue/review", "source_sha": sha,
                "run_id": "11", "run_number": "5", "run_attempt": "2", "artifact_id": "13"})
            self.assertEqual(api.call_count, 5)
            self.assertTrue(api.call_args_list[-1].args[0].endswith(
                "/actions/runs/11/artifacts?name=cad-test-output-pr-12-11-2&per_page=100"))
        cases = [
            (0, {"id": 99}), (1, {"run_attempt": 1}), (1, {"conclusion": "failure"}),
            (1, {"status": "in_progress"}), (1, {"event": "workflow_dispatch"}),
            (1, {"head_sha": "b" * 40}), (1, {"head_repository": {"full_name": "fork/repo"}}),
            (1, {"pull_requests": [{"number": 999}]}), (2, {"state": "closed"}),
            (2, {"head": {**pr["head"], "sha": "b" * 40}}),
            (2, {"base": {**pr["base"], "ref": "main"}}),
            (2, {"head": {**pr["head"], "ref": "exp"}}),
            (3, {"jobs": []}), (3, {"jobs": jobs["jobs"] * 2}),
            (4, {"total_count": 2}), (4, {"artifacts": []}),
        ]
        for index, changes in cases:
            responses = deepcopy([workflow, run, pr, jobs, artifacts])
            responses[index].update(changes)
            with self.subTest(changes=changes), patch("cad_model_ci.workflow._json",
                     side_effect=responses), self.assertRaises(ValueError):
                review_request(**args)
        for changes in ({"run_attempt": 1}, {"conclusion": "skipped"},
                        {"steps": jobs["jobs"][0]["steps"][:-1]},
                        {"steps": [{**step, "conclusion": "skipped"}
                                   for step in jobs["jobs"][0]["steps"]]}):
            responses = deepcopy([workflow, run, pr, jobs, artifacts])
            responses[3]["jobs"][0].update(changes)
            with self.subTest(changes=changes), patch("cad_model_ci.workflow._json",
                     side_effect=responses), self.assertRaises(ValueError):
                review_request(**args)
        for changes in ({"expired": True}, {"name": "cad-test-output-pr-12-11-1"},
                        {"name": "cad-test-output-pr-99-11-2"},
                        {"workflow_run": {**artifacts["artifacts"][0]["workflow_run"], "id": 99}},
                        {"size_in_bytes": 0}):
            responses = deepcopy([workflow, run, pr, jobs, artifacts])
            responses[4]["artifacts"][0].update(changes)
            with self.subTest(changes=changes), patch("cad_model_ci.workflow._json",
                     side_effect=responses), self.assertRaises(ValueError):
                review_request(**args)
        with patch("cad_model_ci.workflow._json") as api, self.assertRaises(ValueError):
            review_request(**{**args, "attempt": 0})
        api.assert_not_called()

    def test_stage_review_requires_committed_selection_and_exact_plan(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            publisher, repo, artifact = (root / name for name in ("stable", "candidate", "download"))
            for path in (publisher, repo, artifact):
                path.mkdir()
            project_config = (
                "schema: 1\nbranches: {stable: main, development: dev}\n"
                "generated: {build_branch: build}\n"
                "dependencies:\n"
                "  forge: {repository: brainboxemb/lib.py.cad.cbpf, version: "
                + "a" * 40 + ", snapshot: step0121}\n"
                "  solidcraft: {image: ghcr.io/brainboxemb/cad-solidcraft:v0.3.13, version: 0.57.0}\n"
                "roots: {modules: modules, models: models, output: build}\n")
            for path in (publisher, repo):
                (path / "ci.yml").write_text(project_config)
            model = repo / "models/box"
            (model / "cbpf").mkdir(parents=True)
            (model / "ci.yml").write_text(
                "schema: 1\nid: box\nbuilder: forge\nsource: cbpf/model.py\n")
            (model / "cbpf/model.py").write_text("raise AssertionError('Do not execute CAD')\n")
            config = repo / "build.yml"
            raw = ("schema: 1\nbranch: issue/review\nmodules: []\n"
                   "models: [box]\ntasks: [build]\nverification: full\n")
            config.write_text(raw)

            def git(*args):
                return subprocess.check_output(["git", "-C", str(repo), *args],
                                               text=True, stderr=subprocess.STDOUT).strip()

            git("init")
            git("config", "user.name", "Local Test")
            git("config", "user.email", "test@example.invalid")
            git("add", ".")
            git("commit", "-m", "candidate without review request")
            args = dict(publisher=publisher, repo=repo,
                        artifact=publisher / ".." / artifact.name,
                        branch="issue/review", sha=source_sha(repo))
            with patch("cad_model_ci.workflow.load_project", side_effect=read_project):
                with self.assertRaisesRegex(ValueError, "explicit output.scope"):
                    stage_review_candidate(**args)
                self.assertTrue(artifact.exists())
                config.write_text(raw + "output: {scope: test}\n")
                with self.assertRaisesRegex(ValueError, "configuration or source changed"):
                    stage_review_candidate(**args)
                git("add", "build.yml")
                git("commit", "-m", "request review")
                sha = source_sha(repo)
                args["sha"] = sha
                project = read_project(repo)
                plan = resolve_plan(repo=repo, project=project,
                                    models=discover_models(repo, project),
                                    selected_ids=("box",), namespace="test",
                                    source_ref="issue/review", verification="full")
                path = artifact / "build-plan.json"
                path.write_text(json.dumps(plan))
                (repo / "build").symlink_to(publisher, target_is_directory=True)
                with self.assertRaisesRegex(ValueError, "must not exist"):
                    stage_review_candidate(**args)
                (repo / "build").unlink()
                path.write_text(json.dumps({**plan, "source_sha": "b"*40}))
                with self.assertRaisesRegex(ValueError, "does not match"):
                    stage_review_candidate(**args)
                for bad in ({**plan, "verification": "baseline"},
                            {**plan, "models": []},
                            {**plan, "forge": {**plan["forge"], "version": "c" * 40}},
                            {**plan, "models": [{**plan["models"][0], "commands": "other.json"}]}):
                    path.write_text(json.dumps(bad))
                    with self.subTest(bad=bad), self.assertRaisesRegex(ValueError, "committed model selection"):
                        stage_review_candidate(**args)
                    self.assertFalse((repo / "build").exists())
                    self.assertTrue(artifact.exists())
                path.write_text(json.dumps(plan))
                (artifact / "unsafe").symlink_to(repo / "ci.yml")
                with self.assertRaisesRegex(RuntimeError, "unsafe publication entry"):
                    stage_review_candidate(**args)
                (artifact / "unsafe").unlink()
                row = plan["models"][0]
                files = [row["commands"], *row["native"].values(),
                         *(item["path"] for item in row["snapshots"])]
                for relative in filter(None, files):
                    output = artifact / relative
                    output.parent.mkdir(parents=True, exist_ok=True)
                    output.write_bytes(b"fixture output")
                for content in (None, b""):
                    output = artifact / row["native"]["step"]
                    output.unlink()
                    if content is not None:
                        output.write_bytes(content)
                    with self.assertRaisesRegex(ValueError, "missing or empty model output"):
                        stage_review_candidate(**args)
                    self.assertFalse((repo / "build").exists())
                    self.assertTrue(artifact.exists())
                    output.write_bytes(b"fixture output")
                stage_review_candidate(**args)
                self.assertFalse(artifact.exists())
                self.assertEqual(json.loads((repo / "build/test/build-plan.json").read_text()), plan)

    def test_summary_is_readable(self):
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / "selection.json"
            self.assertEqual(qualification_summary(path), "")
            path.write_text(json.dumps({"source_sha": "a"*40, "baseline_sha": None,
                "requested_scope": "full", "reason": "explicit", "modules": ["build"],
                "models": ["box", "latch"], "verification": "regression",
                "full_models": ["box"]}))
            summary = qualification_summary(path)
            self.assertIn("Model owners (2): box, latch", summary)
            self.assertIn("Baseline: `none`", summary)
            self.assertIn("Verification: regression", summary)
            self.assertIn("Full-test overrides: box", summary)
            self.assertNotIn("```json", summary)
