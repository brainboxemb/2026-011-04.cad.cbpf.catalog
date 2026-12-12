"""Exercise the input comparison using real Git commits."""

from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

from cad_model_ci.promotion_inputs import check_published_main_inputs, unchanged_cad_inputs


REPORT = "docs/dhf/changes/0152-example.md"


class PromotionInputTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.repo = Path(directory.name)
        self.git("init", "-q")
        self.git("config", "user.email", "test@example.invalid")
        self.git("config", "user.name", "Test")
        self.git("config", "core.filemode", "true")
        self.write("models/example/cbpf/model.py", "model")
        self.write(REPORT, "original")
        self.base = self.commit()

    def git(self, *args):
        return subprocess.check_output(
            ["git", "-C", str(self.repo), *args], text=True).strip()

    def write(self, name, content):
        path = self.repo / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
        return path

    def commit(self):
        self.git("add", "-A")
        self.git("commit", "-qm", "test change")
        return self.git("rev-parse", "HEAD")

    def test_identical_and_report_only_changes(self):
        self.assertTrue(unchanged_cad_inputs(self.repo, self.base, self.base))
        self.write(REPORT, "edited")
        self.write("docs/dhf/changes/0153-new.md", "new")
        edited = self.commit()
        self.assertTrue(unchanged_cad_inputs(self.repo, self.base, edited))
        (self.repo / REPORT).unlink()
        deleted = self.commit()
        self.assertTrue(unchanged_cad_inputs(self.repo, edited, deleted))
        self.assertTrue(unchanged_cad_inputs(self.repo, self.base, deleted))

    def test_report_index_and_work_request_are_permitted(self):
        self.write("docs/dhf/changes/README.md", "updated index")
        self.write("build.yml", "branch: docs/report")
        self.assertTrue(unchanged_cad_inputs(self.repo, self.base, self.commit()))

    def test_other_inputs_are_not_excluded(self):
        for path in (
            "models/example/cbpf/model.py",
            "models/example/verify/model.expected.yml",
            "models/example/reference/model.step",
            "ci.yml",
            "modules/ci/src/selection.py",
            "modules/build/src/build.py",
            ".github/workflows/ci.yml",
            "docs/dhf/changes/0153-script.py",
            "docs/unknown.md",
            "unknown",
        ):
            with self.subTest(path=path):
                self.git("reset", "--hard", self.base)
                self.write(REPORT, "edited")
                self.write(path, "changed")
                self.assertFalse(unchanged_cad_inputs(self.repo, self.base, self.commit()))

    def test_rename_cannot_hide_input_removal(self):
        self.git("mv", "models/example/cbpf/model.py", "docs/dhf/changes/0153-moved.md")
        self.assertFalse(unchanged_cad_inputs(self.repo, self.base, self.commit()))

    def test_executable_report_is_rejected(self):
        self.git("update-index", "--chmod=+x", REPORT)
        self.git("commit", "-qm", "mode change")
        self.assertFalse(unchanged_cad_inputs(self.repo, self.base, self.git("rev-parse", "HEAD")))

    def test_symlink_report_is_rejected(self):
        self.git("update-index", "--force-remove", REPORT)
        blob = self.git("rev-parse", self.base + ":" + REPORT)
        self.git("update-index", "--add", "--cacheinfo", "120000", blob, REPORT)
        self.git("commit", "-qm", "symlink")
        self.assertFalse(unchanged_cad_inputs(self.repo, self.base, self.git("rev-parse", "HEAD")))

    def test_missing_and_unrelated_history_are_rejected(self):
        self.assertFalse(unchanged_cad_inputs(self.repo, "f" * 40, self.base))
        self.assertFalse(unchanged_cad_inputs(self.repo, "HEAD", self.base))
        self.assertFalse(unchanged_cad_inputs(self.repo, None, self.base))
        self.write(REPORT, "first")
        first = self.commit()
        self.git("reset", "--hard", self.base)
        self.write(REPORT, "second")
        second = self.commit()
        self.assertFalse(unchanged_cad_inputs(self.repo, first, second))
        self.assertFalse(unchanged_cad_inputs(self.repo, first, self.base))

    def test_git_config_cannot_hide_a_changed_submodule(self):
        self.git("config", "diff.ignoreSubmodules", "all")
        self.git("update-index", "--add", "--cacheinfo", "160000", self.base,
                 "models/external")
        self.git("commit", "-qm", "external model")
        self.assertFalse(unchanged_cad_inputs(self.repo, self.base, self.git("rev-parse", "HEAD")))

    def test_published_main_diagnostic_requires_valid_scope_and_unchanged_history(self):
        self.write(REPORT, "report update")
        current = self.commit()
        self.assertNotEqual(current, self.base)
        completed = {"source_sha": self.base}
        scope = self.repo / "unused-scope"
        with patch("cad_model_ci.promotion_inputs.validate_complete_main_scope",
                   return_value=completed) as validate:
            self.assertEqual(check_published_main_inputs(self.repo, scope, None, ()),
                             (completed, "published-main-inputs-unchanged"))
            validate.assert_called_once_with(self.repo, scope, None, ())
        self.write("models/example/cbpf/model.py", "changed geometry")
        self.commit()
        with patch("cad_model_ci.promotion_inputs.validate_complete_main_scope",
                   return_value=completed):
            self.assertEqual(check_published_main_inputs(self.repo, scope, None, ()),
                             (None, "published-main-inputs-changed-or-unavailable"))
        with patch("cad_model_ci.promotion_inputs.validate_complete_main_scope",
                   side_effect=ValueError("incomplete scope")):
            self.assertEqual(check_published_main_inputs(self.repo, scope, None, ()),
                             (None, "published-main-evidence-unavailable"))
        with patch("cad_model_ci.promotion_inputs.validate_complete_main_scope",
                   return_value={"source_sha": "f" * 40}):
            self.assertEqual(check_published_main_inputs(self.repo, scope, None, ()),
                             (None, "published-main-inputs-changed-or-unavailable"))

    def test_ambiguous_raw_records_are_rejected(self):
        for raw in (b"bad", b"bad\0", b"bad\0path\0", b"\0"):
            with self.subTest(raw=raw):
                with patch("cad_model_ci.promotion_inputs.subprocess.check_output",
                           side_effect=[b"", raw]):
                    self.assertFalse(unchanged_cad_inputs(self.repo, self.base, self.base))


if __name__ == "__main__":
    unittest.main()
