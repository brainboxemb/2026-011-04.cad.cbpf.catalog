from pathlib import Path
from tempfile import TemporaryDirectory
import json
import unittest
from types import SimpleNamespace
from unittest.mock import patch


from cad_model_ci.workflow import (pages_dispatch_refs, pages_route, rolling_source, test_output, qualification_summary,
                                   require_permanent_source, prepare_source_history,
                                   require_qualified_source)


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

    def test_one_pages_render_route_for_each_candidate(self):
        with TemporaryDirectory() as tmp:
            repo = Path(tmp)
            for head, base, same_repo, scope, package in (
                    ("topic", "dev", True, "dev", "true"),
                    ("topic", "dev", False, "dev", "false"),
                    ("topic", "main", True, "main", "false"),
                    ("topic", "main", False, "main", "false"),
                    ("dev", "main", True, "dev", "false"),
                    ("main", "dev", True, "dev", "true"),
                    ("topic", "exp", True, "exp", "false"),
                    ("exp", "dev", True, "exp", "false")):
                with self.subTest(head=head, base=base, same_repo=same_repo):
                    self.assertEqual(pages_route(repo, head, base, same_repo),
                                     {"scope": scope, "rolling": "false", "package": package})
            (repo / "build.yml").write_text(
                "schema: 1\nbranch: topic\nmodules: []\nmodels: all\ntasks: [build]\n"
                "output: {scope: test}\n")
            self.assertEqual(pages_route(repo, "topic", "dev", True),
                             {"scope": "dev", "rolling": "true", "package": "true"})
            self.assertEqual(pages_route(repo, "topic", "dev", False),
                             {"scope": "dev", "rolling": "false", "package": "false"})

    def test_rolling_candidate_routes_and_missing_build(self):
        with TemporaryDirectory() as tmp:
            repo = Path(tmp)
            self.assertEqual(pages_route(repo, "dev", "main", True),
                             {"scope": "dev", "rolling": "false", "package": "false"})
            self.assertEqual(pages_route(repo, "topic", "main", True)["scope"], "main")
            (repo / "build.yml").write_text(
                "schema: 1\nbranch: topic\nmodules: []\nmodels: all\ntasks: [build]\noutput: {scope: test}\n")
            self.assertEqual(pages_route(repo, "topic", "dev", True)["rolling"], "true")
            self.assertEqual(pages_route(repo, "topic", "dev", False)["rolling"], "false")
            self.assertEqual(pages_route(repo, "topic", "main", True),
                             {"scope": "main", "rolling": "false", "package": "false"})
            self.assertEqual(pages_route(repo, "topic", "", True)["rolling"], "false")
            with self.assertRaisesRegex(ValueError, "was not built"):
                test_output(repo, "topic")
            plan = repo / "build/test/build-plan.json"
            plan.parent.mkdir(parents=True)
            good = {"schema": 1, "namespace": "test", "source_sha": "a" * 40,
                    "source_ref": "topic"}
            plan.write_text(json.dumps(good))
            with (patch("cad_model_ci.workflow.source_sha", return_value="a" * 40),
                  patch("cad_model_ci.workflow._require_review_request") as proof):
                self.assertEqual(test_output(repo, "topic"), {"enabled": "true"})
                proof.assert_called_once()
                self.assertEqual(test_output(repo, "other"), {"enabled": "false"})
                self.assertEqual(test_output(repo, "exp"), {"enabled": "false"})
                self.assertEqual(test_output(repo, "dev"), {"enabled": "false"})
                self.assertEqual(pages_route(repo, "topic", "exp", True),
                                 {"scope": "exp", "rolling": "false", "package": "false"})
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


class PagesDispatchTests(unittest.TestCase):
    def test_branch_local_dispatch_does_not_read_main(self):
        with (patch("cad_model_ci.workflow.subprocess.run") as fetch,
              patch("cad_model_ci.workflow.subprocess.check_output") as inspect):
            for branch in ("dev", "exp"):
                self.assertEqual(pages_dispatch_refs(Path("."), branch), (branch,))
            for branch in ("issue/review", "docs/report", ""):
                with self.assertRaisesRegex(ValueError, "permanent source"):
                    pages_dispatch_refs(Path("."), branch)
            fetch.assert_not_called()
            inspect.assert_not_called()

    def test_main_publisher_change_refreshes_each_renderer(self):
        for evidence, expected in ((["marker", ""], ("main", "dev", "exp")),
                                   (["new", "old"], ("main", "dev", "exp")),
                                   (["marker", "marker"], ("main",))):
            with (patch("cad_model_ci.workflow.subprocess.run") as fetch,
                  patch("cad_model_ci.workflow.subprocess.check_output",
                        side_effect=evidence) as inspect):
                self.assertEqual(pages_dispatch_refs(Path("."), "main"), expected)
                fetch.assert_not_called()
                self.assertEqual(inspect.call_count, 2)
                self.assertIn("HEAD", inspect.call_args_list[0].args[0])
                self.assertIn("HEAD^1", inspect.call_args_list[1].args[0])

    def test_missing_current_main_publisher_is_refused(self):
        with patch("cad_model_ci.workflow.subprocess.check_output",
                   return_value="") as inspect:
            with self.assertRaisesRegex(ValueError, "lacks the trusted Pages publisher"):
                pages_dispatch_refs(Path("."), "main")
            inspect.assert_called_once()
