import os
from pathlib import Path
import unittest
from unittest.mock import patch

from cad_model_ci.__main__ import qualification_selection, model_selection, verification_mode
from cad_model_build.config import ForgePin, ProjectConfig, SolidCraftPin
from cad_model_ci.history import successful_qualification_shas
from cad_model_ci.items import discover_models, discover_modules
from cad_model_ci.config import load_project
from test_selection import MODULES, MODELS


class QualificationSelectionTests(unittest.TestCase):
    project = ProjectConfig("main", "dev", "build", ForgePin("owner/repo", "pin", "step0107"),
                            SolidCraftPin("example/runtime:v1", "0.57.0"), Path("models"), Path("build"))
    context = {"GH_TOKEN": "token", "GITHUB_REPOSITORY": "owner/repo", "GITHUB_RUN_ID": "9"}

    def choose(self, scope="impacted"):
        selection, baseline, reason = qualification_selection(
            Path("."), self.project, "dev", MODULES, MODELS, scope=scope, source_sha="c" * 40)
        return model_selection(self.project, "dev", selection, MODELS, qualification=True), baseline, reason

    @patch.dict(os.environ, context, clear=True)
    @patch("cad_model_ci.__main__.successful_qualification_shas", return_value=("a" * 40,))
    @patch("cad_model_ci.__main__.changed_paths", return_value=(
        ".github/workflows/test-publication.yml",
        "modules/test-publication/tests/test_workflow.py",
    ))
    def test_isolated_publication_selects_no_cad_in_independent_check(self, diff, history):
        repo = Path(__file__).resolve().parents[3]
        project = load_project(repo)
        modules, models = discover_modules(repo, project), discover_models(repo, project)
        selection, baseline, reason = qualification_selection(
            repo, project, "dev", modules, models, scope="impacted", source_sha="c" * 40)
        selection = model_selection(project, "dev", selection, models, qualification=True)
        self.assertEqual(selection.modules, ("test-publication",))
        self.assertEqual(selection.models, ())
        self.assertEqual(baseline, "a" * 40)
        self.assertEqual(reason, "changed-impact")

    @patch.dict(os.environ, context, clear=True)
    @patch("cad_model_ci.__main__.successful_qualification_shas", return_value=("b" * 40, "a" * 40))
    @patch("cad_model_ci.__main__.changed_paths", side_effect=[None, ("models/box/model.py",)])
    def test_selects_affected_consumers_from_valid_ancestor(self, diff, history):
        selection, baseline, reason = self.choose()
        self.assertEqual(selection.models, ("box", "screen", "case"))
        self.assertEqual(selection.full_models, ("box",))
        self.assertEqual(verification_mode(self.project, "dev", selection, qualification=True),
                         "regression")
        self.assertEqual(baseline, "a" * 40)
        self.assertEqual(reason, "changed-impact")
        self.assertEqual(diff.call_args.args[-1], "c" * 40)

    @patch.dict(os.environ, context, clear=True)
    @patch("cad_model_ci.__main__.successful_qualification_shas", return_value=("a" * 40,))
    @patch("cad_model_ci.__main__.changed_paths", return_value=("models/box/cbpf/model.expected.json",))
    def test_model_test_only_qualifies_owner_not_consumers(self, diff, history):
        selection, baseline, _ = self.choose()
        self.assertEqual(selection.models, ("box",))
        self.assertEqual(verification_mode(self.project, "dev", selection, qualification=True),
                         "full")
        self.assertEqual(baseline, "a" * 40)

    @patch.dict(os.environ, context, clear=True)
    @patch("cad_model_ci.__main__.successful_qualification_shas", return_value=("a" * 40,))
    @patch("cad_model_ci.__main__.changed_paths", return_value=("ci.yml",))
    @patch("cad_model_ci.__main__.toolchain_pin_update", return_value=False)
    def test_other_project_config_changes_qualify_all(self, pins, diff, history):
        selection, baseline, _ = self.choose()
        self.assertIsNone(selection.models)
        self.assertEqual(verification_mode(self.project, "dev", selection, qualification=True),
                         "full")
        self.assertEqual(baseline, "a" * 40)

    @patch.dict(os.environ, context, clear=True)
    @patch("cad_model_ci.__main__.successful_qualification_shas", return_value=("a" * 40,))
    @patch("cad_model_ci.__main__.changed_paths", return_value=("ci.yml", "docs/change.md"))
    @patch("cad_model_ci.__main__.toolchain_pin_update", return_value=True)
    def test_pin_only_update_runs_catalog_regression(self, pins, diff, history):
        selection, baseline, reason = self.choose()
        self.assertIsNone(selection.models)
        self.assertEqual(selection.full_models, ())
        self.assertEqual(reason, "toolchain-regression")
        self.assertEqual(verification_mode(self.project, "dev", selection, qualification=True),
                         "regression")
        self.assertEqual(self.choose("full")[0].verification, None)

    @patch.dict(os.environ, context, clear=True)
    @patch("cad_model_ci.__main__.successful_qualification_shas", return_value=("a" * 40,))
    @patch("cad_model_ci.__main__.changed_paths", return_value=("modules/build/src/build.py",))
    def test_shared_build_qualifies_all_active_models(self, diff, history):
        selection, _, _ = self.choose()
        self.assertEqual(set(selection.models), {"box", "screen", "case", "plate"})
        self.assertEqual(verification_mode(self.project, "dev", selection, qualification=True),
                         "full")

    @patch.dict(os.environ, context, clear=True)
    @patch("cad_model_ci.__main__.successful_qualification_shas", return_value=("a" * 40,))
    @patch("cad_model_ci.__main__.changed_paths", return_value=("docs/manual.md",))
    def test_docs_only_no_native_models(self, diff, history):
        selection, _, _ = self.choose()
        self.assertEqual(selection.models, ())
        self.assertEqual(selection.modules, ())

    @patch.dict(os.environ, context, clear=True)
    @patch("cad_model_ci.__main__.successful_qualification_shas", return_value=())
    def test_no_successful_ancestor_falls_back_to_full(self, history):
        selection, baseline, reason = self.choose()
        self.assertIsNone(selection.models)
        self.assertIsNone(baseline)
        self.assertEqual(reason, "no-qualified-ancestor")

    @patch.dict(os.environ, context, clear=True)
    @patch("cad_model_ci.__main__.successful_qualification_shas", side_effect=OSError("unavailable"))
    def test_history_unavailable_falls_back_to_full(self, history):
        self.assertEqual(self.choose()[2], "history-unavailable")

    @patch.dict(os.environ, {}, clear=True)
    def test_missing_context_and_explicit_manual_full(self):
        self.assertEqual(self.choose()[2], "missing-history-context")
        selection, baseline, reason = self.choose("full")
        self.assertIsNone(selection.models)
        self.assertIsNone(baseline)
        self.assertEqual(reason, "explicit-full")

    @patch("cad_model_ci.history._json")
    def test_history_only_uses_successful_immutable_qualification_titles(self, get):
        common = dict(event="workflow_dispatch", status="completed", conclusion="success",
                      head_sha="d" * 40)
        get.return_value = {"workflow_runs": [
            dict(common, id=1, display_title="CI dev"),
            dict(common, id=2, display_title="Catalog qualification " + "b" * 40,
                 conclusion="failure"),
            dict(common, id=3, display_title="Catalog qualification " + "c" * 40,
                 conclusion="cancelled"),
            dict(common, id=9, display_title="Catalog qualification " + "e" * 40),
            dict(common, id=4, display_title="Catalog qualification " + "a" * 40),
            dict(common, id=5, display_title="Catalog qualification " + "a" * 40),
            dict(common, id=6, display_title="Catalog qualification malformed"),
        ]}
        self.assertEqual(successful_qualification_shas(
            repository="owner/repo", branch="dev", token="token", current_run_id=9), ("a" * 40,))


if __name__ == "__main__":
    unittest.main()
