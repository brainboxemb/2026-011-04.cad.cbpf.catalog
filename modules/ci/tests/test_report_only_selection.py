"""Exercise report-only candidate selection using exact local Git revisions."""

import json
import os
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

from cad_model_ci.__main__ import _selection
from cad_model_ci.history import exact_pr_changes
from cad_model_ci.items import PythonModule
from cad_model_build.config import ForgePin, ModelConfig, ProjectConfig, SolidCraftPin


class ReportOnlySelectionTests(unittest.TestCase):
    branch = "docs/final-review"
    report = "docs/dhf/history/reviews/change0230-final.md"
    repository = "owner/catalog"

    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        root = Path(temporary.name)
        self.repo = root / "repo"
        self.repo.mkdir()
        self.event_path = root / "event.json"
        self.git("init", "-q")
        self.git("config", "user.email", "test@example.invalid")
        self.git("config", "user.name", "Test")
        self.write("build.yml", "schema: 1\nbranch: old-branch\nmodules: [ci]\n"
                   "models: []\ntasks: [test]\n")
        self.write("models/box/model.py", "old code\n")
        self.write(self.report, "old review\n")
        self.base = self.commit()
        self.project = ProjectConfig(
            "main", "dev", "build", ForgePin("owner/forge", "pin", "step0185"),
            SolidCraftPin("example/runtime:v1", "0.61.0"), Path("models"), Path("build"))
        self.modules = (PythonModule("ci", Path("modules/ci")),
                        PythonModule("pages", Path("modules/pages")))
        self.models = ()

    def git(self, *args):
        return subprocess.check_output(
            ["git", "-C", str(self.repo), *args], text=True,
            stderr=subprocess.PIPE).strip()

    def write(self, name, content):
        path = self.repo / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
        return path

    def commit(self):
        self.git("add", "-A")
        self.git("commit", "-qm", "test revision")
        return self.git("rev-parse", "HEAD")

    def choose(self, *, head=None, base=None, branch=None, target="dev",
               head_repo=None, event_path=None):
        branch = self.branch if branch is None else branch
        payload = {"pull_request": {
            "head": {"sha": head or self.git("rev-parse", "HEAD"),
                     "ref": branch, "repo": {"full_name": head_repo or self.repository}},
            "base": {"sha": base or self.base, "ref": target,
                     "repo": {"full_name": self.repository}},
        }}
        self.event_path.write_text(json.dumps(payload), encoding="utf-8")
        with patch.dict(os.environ, {
            "GITHUB_EVENT_NAME": "pull_request", "GITHUB_BASE_REF": target,
            "GITHUB_REPOSITORY": self.repository,
            "GITHUB_EVENT_PATH": str(event_path or self.event_path),
        }, clear=True):
            return _selection(self.repo, self.project, branch, self.modules, self.models)

    def assert_full(self, selection):
        self.assertIsNone(selection.modules)
        self.assertIsNone(selection.models)
        self.assertEqual(selection.tasks, ("test", "build"))

    def test_report_add_modify_delete_and_plan_select_documentation_checks(self):
        (self.repo / self.report).unlink()
        self.write("docs/dhf/history/reviews/change0230-delivery.md", "review\n")
        self.write("docs/dhf/changes/0230-report-only-ci.md", "change\n")
        self.write("docs/dhf/changes/README.md", "index\n")
        self.write("docs/notes/plan.md", "plan\n")
        self.commit()
        self.write("docs/notes/plan.md", "updated plan\n")
        self.commit()
        selection = self.choose()
        self.assertEqual(selection.modules, ("ci",))
        self.assertEqual(selection.reason, "report-only")
        self.assertEqual(selection.models, ())
        self.assertEqual(selection.tasks, ("test",))

    def test_mixed_change_falls_back_to_full(self):
        self.write(self.report, "new review\n")
        self.write("models/box/model.py", "new code\n")
        self.commit()
        self.assert_full(self.choose())

    def test_rename_from_model_to_report_falls_back(self):
        (self.repo / "models/box/model.py").rename(self.repo / "docs/dhf/history/reviews/moved.md")
        self.commit()
        self.assert_full(self.choose())

    def test_executable_or_symlink_report_falls_back(self):
        report = self.repo / self.report
        report.chmod(0o755)
        self.commit()
        self.assert_full(self.choose())
        self.git("reset", "--hard", self.base)
        report.unlink()
        report.symlink_to("../../../../models/box/model.py")
        self.commit()
        self.assert_full(self.choose())

    def test_unfamiliar_markdown_and_empty_diff_fall_back(self):
        self.assert_full(self.choose())
        self.write("docs/dhf/architecture/manual.md", "unfamiliar\n")
        self.commit()
        self.assert_full(self.choose())

    def test_wrong_event_head_fork_missing_context_and_non_ancestor_base(self):
        self.write(self.report, "new review\n")
        head = self.commit()
        self.assert_full(self.choose(head=self.base))
        self.assert_full(self.choose(head_repo="fork/catalog"))
        self.assert_full(self.choose(event_path=self.repo / "missing.json"))
        self.assert_full(self.choose(branch="issue/123"))
        self.assert_full(self.choose(target="main"))
        self.git("reset", "--hard", self.base)
        self.write("models/box/model.py", "base advanced\n")
        other = self.commit()
        self.git("reset", "--hard", head)
        self.assert_full(self.choose(base=other))

    def test_explicit_work_request_keeps_existing_selection(self):
        self.write("build.yml", f"schema: 1\nbranch: {self.branch}\n"
                   "modules: [ci]\nmodels: []\ntasks: [test]\n")
        self.write(self.report, "new review\n")
        self.commit()
        selection = self.choose()
        self.assertEqual(selection.modules, ("ci",))
        self.assertEqual(selection.models, ())
        self.assertEqual(selection.tasks, ("test",))

    def test_declared_dependency_refuses_report_shortcut(self):
        self.write(self.report, "new review\n")
        self.commit()
        self.models = (ModelConfig("box", Path("models/box"), (), (),
                                   (), watch=("models/box/**", self.report)),)
        self.assert_full(self.choose())
        self.models = ()
        self.modules += (PythonModule("other", Path("modules/other"),
                                      watch=(self.report,)),)
        self.assert_full(self.choose())

    def test_shallow_checkout_restores_exact_ancestry(self):
        self.write(self.report, "new review\n")
        self.commit()
        remote = self.repo
        self.repo = remote.parent / "shallow"
        subprocess.run(["git", "clone", "-q", "--depth", "1",
                        remote.as_uri(), str(self.repo)], check=True)
        self.assertEqual(self.git("rev-parse", "--is-shallow-repository"), "true")
        selected = self.choose()
        self.assertEqual(selected.models, ())
        self.assertEqual(selected.modules, ("ci",))
        self.assertEqual(selected.reason, "report-only")
        self.assertEqual(self.git("rev-parse", "--is-shallow-repository"), "false")

    def test_unavailable_history_keeps_full_selection(self):
        self.write(self.report, "new review\n")
        self.commit()
        from cad_model_ci.history import HistoryError
        with patch("cad_model_ci.history.require_exact_history",
                   side_effect=HistoryError("unavailable")):
            self.assert_full(self.choose())

    def test_dirty_checkout_and_bad_event_refuse_exact_proof(self):
        self.write(self.report, "committed review\n")
        self.commit()
        self.write(self.report, "uncommitted review\n")
        self.assert_full(self.choose())
        self.event_path.write_text("[]", encoding="utf-8")
        self.assertIsNone(exact_pr_changes(
            self.repo, branch=self.branch, base="dev",
            repository=self.repository, event_path=str(self.event_path)))


if __name__ == "__main__":
    unittest.main()
