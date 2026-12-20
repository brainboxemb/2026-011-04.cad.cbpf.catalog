"""Exact accepted DEV target requests do not replace conservative fallback."""
from dataclasses import replace
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
import unittest
from unittest.mock import patch

from cad_model_build.config import ModelConfig, ModelVariant
from cad_model_ci.config import BuildSelection
from cad_model_ci.history import reviewed_merge_head
from cad_model_ci.selection import model_selection, reviewed_target_selection


BASE = "a" * 40
MERGE = "b" * 40
HEAD = "c" * 40
TREE = "d" * 40
REPO = "owner/catalog"
BRANCH = "issue/targets"
MERGED = "2026-12-20T12:10:00Z"


class ReviewedTargetSelectionTests(unittest.TestCase):
    def test_scope_and_safe_fallback(self):
        box = ModelConfig("box", Path("models/box"),
                          (ModelVariant("box", Path("model.py")),), (), (),
                          execution_dependencies=())
        assembly = ModelConfig("assembly", Path("models/assembly"),
                               (ModelVariant("assembly", Path("model.py")),
                                ModelVariant("other", Path("other.py"))), (), (),
                               dependencies=("box",), execution_dependencies=())
        project = SimpleNamespace(models_root=Path("models"), development_branch="dev",
                                  stable_branch="main", experimental_branch="exp",
                                  forge=SimpleNamespace(snapshot="step0186"))
        impact = BuildSelection("dev", (), ("box",), ("test", "build"))
        with TemporaryDirectory() as tmp:
            repo = Path(tmp)
            config = repo / "build.yml"
            raw = ("schema: 1\nbranch: issue/targets\nmodules: []\nmodels: []\n"
                   "targets: [box, assembly]\ntasks: [build]\nverification: full\n")
            config.write_text(raw)
            args = dict(paths=("build.yml", "models/box/model.py"), baseline=BASE,
                        target=MERGE, repository=REPO, token="token")
            with patch("cad_model_ci.selection.regular_ancestor_changes", return_value=()), \
                 patch("cad_model_ci.selection.reviewed_merge_head", return_value=(HEAD, 8)) as proof:
                selected, reason = reviewed_target_selection(
                    repo, project, "dev", impact, (box, assembly), **args)
                self.assertEqual(reason, "accepted-target-request")
                self.assertEqual(selected.request_source_sha, HEAD)
                self.assertEqual(selected.targets, ("box", "assembly"))
                effective = model_selection(project, "dev", selected, (box, assembly))
                self.assertEqual(effective.targets, ("assembly", "box"))
                self.assertEqual(set(effective.models), {"box", "assembly"})
                # A model-local presentation change also selects Pages tests.
                selected, reason = reviewed_target_selection(
                    repo, project, "dev", replace(impact, modules=("pages",)),
                    (box, assembly), **{**args, "paths": (*args["paths"], "models/box/page.md")})
                self.assertEqual(reason, "accepted-target-request")
                self.assertEqual(selected.modules, ("pages",))
                self.assertEqual(selected.targets, ("box", "assembly"))
                result, reason = reviewed_target_selection(
                    repo, project, "dev", replace(impact, modules=None),
                    (box, assembly), **args)
                self.assertIsNone(result)
                self.assertEqual(reason, "not-model-only")
                result, reason = reviewed_target_selection(
                    repo, project, "dev", impact, (box, assembly),
                    **{**args, "paths": (*args["paths"], "ci.yml")})
                self.assertIsNone(result)
                self.assertEqual(reason, "not-model-only")
                config.write_text(raw.replace("[box, assembly]", "[box]"))
                result, reason = reviewed_target_selection(
                    repo, project, "dev", impact, (box, assembly), **args)
                self.assertIsNone(result)
                self.assertEqual(reason, "affected-owner-not-covered")
                config.write_text(raw)
                proof.return_value = None
                result, reason = reviewed_target_selection(
                    repo, project, "dev", impact, (box, assembly), **args)
                self.assertIsNone(result)
                self.assertEqual(reason, "unproved-accepted-merge")

    def test_exact_merge_proof_and_rejections(self):
        pr = {"merged": True, "merged_at": MERGED, "merge_commit_sha": MERGE,
              "base": {"ref": "dev", "repo": {"full_name": REPO}},
              "head": {"ref": BRANCH, "sha": HEAD, "repo": {"full_name": REPO}},
              "merged_by": {"login": "github-actions[bot]"}}
        run = {"head_sha": HEAD, "head_branch": BRANCH, "path": ".github/workflows/ci.yml",
               "event": "pull_request", "display_title": "CI 8/merge",
               "repository": {"full_name": REPO}, "head_repository": {"full_name": REPO},
               "status": "completed", "conclusion": "success", "run_number": 10,
               "created_at": "2026-12-20T12:00:00Z", "updated_at": "2026-12-20T12:05:00Z"}
        comment = {"user": {"login": "owner"}, "body": "/merge",
                   "created_at": "2026-12-20T12:09:00Z"}
        for label in ("valid", "stale-base", "tree-mismatch", "unaccepted", "failed-ci", "shared-repo"):
            with self.subTest(label=label):
                responses = [[{"number": 8}], {**pr}, {"sha": HEAD, "tree": {"sha": TREE}},
                             [comment], {"workflow_runs": [run]}]
                parent = BASE
                if label == "stale-base":
                    parent = HEAD
                if label == "tree-mismatch":
                    responses[2] = {"sha": HEAD, "tree": {"sha": BASE}}
                if label == "unaccepted":
                    responses[3] = []
                if label == "failed-ci":
                    responses[4] = {"workflow_runs": [{**run, "conclusion": "failure"}]}
                if label == "shared-repo":
                    responses[1]["head"] = {**pr["head"], "repo": {"full_name": "other/repo"}}
                with patch("cad_model_ci.history.subprocess.check_output",
                           side_effect=[MERGE, f"{MERGE} {parent}", TREE]), \
                     patch("cad_model_ci.history._json", side_effect=responses):
                    result = reviewed_merge_head(Path("."), BASE, MERGE, repository=REPO,
                                                 branch="dev", token="token", request_branch=BRANCH)
                self.assertEqual(result, (HEAD, 8) if label == "valid" else None)


if __name__ == "__main__":
    unittest.main()
