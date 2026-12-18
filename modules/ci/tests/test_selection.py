from dataclasses import replace
from pathlib import Path
import unittest

from cad_model_build.config import ModelConfig
from cad_model_ci.items import PythonModule, discover_models, discover_modules, select
from cad_model_ci.config import BuildSelection, ConfigError, load_project
from cad_model_ci.selection import changed_selection, expand_model_dependents


MODULES = (
    PythonModule("ci", Path("modules/ci"), impact="full", watch=("modules/ci/**",)),
    PythonModule("build", Path("modules/build"), impact="models", watch=("modules/build/**",)),
    PythonModule("merge-policy", Path("modules/merge-policy"), watch=("modules/merge-policy/**",)),
)
MODELS = (
    ModelConfig(
        "box",
        Path("models/box"),
        (), (), (),
        watch=("models/box/**", "models/components/ci.yml"),
    ),
    ModelConfig(
        "plate",
        Path("models/plate"),
        (), (), (),
        watch=("models/plate/**",),
    ),
    ModelConfig(
        "screen",
        Path("models/screen"),
        (), (), (),
        watch=("models/screen/**",),
        dependencies=("box",),
    ),
    ModelConfig(
        "case",
        Path("models/case"),
        (), (), (),
        watch=("models/case/**",),
        dependencies=("screen",),
    ),
    ModelConfig(
        "parked",
        Path("models/parked"),
        (), (), (),
        watch=("models/parked/**",),
        process=False,
    ),
    ModelConfig(
        "parked-dependent",
        Path("models/parked-dependent"),
        (), (), (),
        watch=("models/parked-dependent/**",),
        dependencies=("box",),
        process=False,
    ),
)


class SelectionTests(unittest.TestCase):
    def test_isolated_policy_paths_select_only_the_owning_module(self):
        repo = Path(__file__).resolve().parents[3]
        project = load_project(repo)
        modules = discover_modules(repo, project)
        models = discover_models(repo, project)
        publication = ".github/workflows/test-publication.yml"
        contract = "modules/test-publication/tests/test_workflow.py"
        policy = "modules/test-publication/src/cad_model_test_publication/policy.py"
        cases = (
            ((publication,), ("test-publication",)),
            ((contract,), ("test-publication",)),
            ((policy,), ("test-publication",)),
            ((publication, contract, policy), ("test-publication",)),
            ((".github/workflows/merge-policy.yml",), ("merge-policy",)),
            (("modules/merge-policy/src/cad_model_merge_policy/policy.py",), ("merge-policy",)),
            ((".github/workflows/branch-cleanup.yml",), ("branch-cleanup",)),
            (("modules/branch-cleanup/src/cad_model_branch_cleanup/policy.py",), ("branch-cleanup",)),
            ((".github/workflows/pages.yml",), ("pages",)),
            ((publication, ".github/workflows/pages.yml"), ("pages", "test-publication")),
            (("docs/manual.md",), ()),
        )
        for paths, expected in cases:
            with self.subTest(paths=paths):
                result = changed_selection(branch="dev", paths=paths,
                                           modules=modules, models=models)
                self.assertEqual(result.modules, expected)
                self.assertEqual(result.models, ())
        for shared in (".github/workflows/ci.yml", "ci.yml",
                       "modules/ci/src/cad_model_ci/selection.py",
                       "modules/test-publication/ci.yml",
                       "modules/test-publication/pyproject.toml"):
            with self.subTest(shared=shared):
                result = changed_selection(branch="dev", paths=(publication, shared),
                                           modules=modules, models=models)
                self.assertIsNone(result.modules)
                self.assertIsNone(result.models)
        # Deleting the module configuration must not silently unown the policy.
        without_publication = tuple(m for m in modules if m.id != "test-publication")
        removed = changed_selection(branch="dev", paths=("modules/test-publication/ci.yml",),
                                    modules=without_publication, models=models)
        self.assertIsNone(removed.modules)
        self.assertIsNone(removed.models)
        result = changed_selection(
            branch="dev", paths=(publication, "modules/build/src/cad_model_build/publish.py"),
            modules=modules, models=models)
        self.assertEqual(result.modules, ("build", "test-publication"))
        self.assertEqual(set(result.models), {model.id for model in models if model.process})

    def test_changed_model_selects_only_that_model(self):
        result = changed_selection(
            branch="dev",
            paths=("models/box/cbpf/model.py",),
            modules=MODULES,
            models=MODELS,
        )
        self.assertEqual(result.modules, ())
        self.assertEqual(result.models, ("box",))


    def test_model_presentation_is_not_a_cad_input_unless_explicitly_watched(self):
        repo = Path(__file__).resolve().parents[3]
        project = load_project(repo)
        pages = next(item for item in discover_modules(repo, project) if item.id == "pages")
        for path in ("models/box/model.yml", "models/box/page.md"):
            with self.subTest(path=path):
                direct = changed_selection(
                    branch="dev", paths=(path,), modules=(*MODULES, pages), models=MODELS,
                )
                self.assertEqual(direct.modules, ("pages",))
                self.assertEqual(direct.models, ())
                watched = tuple(replace(model, watch=(*model.watch, path))
                                if model.id == "box" else model for model in MODELS)
                direct = changed_selection(
                    branch="dev", paths=(path,), modules=(*MODULES, pages), models=watched,
                )
                self.assertEqual(expand_model_dependents(direct, watched).models,
                                 ("box", "screen", "case"))

    def test_owner_local_verification_does_not_expand_to_consumers(self):
        for path in ("models/box/verify/model.expected.yml",
                     "models/box/verify/model.expected.json",
                     "models/box/verify/variants/sharp.verify.py",
                     "models/box/verify/verification.py",
                     "models/box/verify/qualification.md",
                     "models/box/cbpf/model.expected.json",
                     "models/box/cbpf/model.verify.py",
                     "models/box/cbpf/verification.md",
                     "models/box/cbpf/qualification.md"):
            with self.subTest(path=path):
                direct = changed_selection(branch="dev", paths=(path,),
                                           modules=MODULES, models=MODELS)
                self.assertEqual(direct.models, ("box",))
                self.assertEqual(expand_model_dependents(direct, MODELS).models, ("box",))

    def test_source_and_test_changes_still_expand_transitively(self):
        direct = changed_selection(
            branch="dev", paths=("models/box/cbpf/model.py",
                                 "models/screen/cbpf/model.verify.py"),
            modules=MODULES, models=MODELS)
        self.assertEqual(direct.models, ("box", "screen"))
        self.assertEqual(expand_model_dependents(direct, MODELS).models,
                         ("box", "screen", "case"))

    def test_external_watches_and_unclassified_inputs_remain_conservative(self):
        for path in ("models/box/cbpf/production-reference.step",
                     "models/box/cbpf/lookup.json", "models/box/ci.yml"):
            with self.subTest(path=path):
                direct = changed_selection(branch="dev", paths=(path,),
                                           modules=MODULES, models=MODELS)
                self.assertEqual(expand_model_dependents(direct, MODELS).models,
                                 ("box", "screen", "case"))
        watched = tuple(replace(model, watch=(*model.watch, "shared/model.expected.json"))
                        if model.id == "box" else model for model in MODELS)
        direct = changed_selection(branch="dev", paths=("shared/model.expected.json",),
                                   modules=MODULES, models=watched)
        self.assertEqual(expand_model_dependents(direct, watched).models,
                         ("box", "screen", "case"))

    def test_real_catalog_persistence_contract_change_replay(self):
        # Reproduce the exact model-local change set of PR #57 against the
        # discovered catalog, not a synthetic dependency graph.
        repo = Path(__file__).resolve().parents[3]
        project = load_project(repo)
        modules = discover_modules(repo, project)
        # Replay against the real dependency graph with the production
        # participants enabled, regardless of the experiment's process flags.
        replay_owners = {"hub75-panel", "benchdog-clamp", "wood-leddisplay-v1",
                         "wood-leddisplay-v2", "hub75-display-frame-2panel",
                         "hub75-screen", "hub75-screen-2panel"}
        models = tuple(replace(model, process=True) if model.id in replay_owners
                       else model for model in discover_models(repo, project))
        paths = (
            "models/components/hub75_panel/cbpf/detailed.expected.json",
            "models/components/hub75_panel/cbpf/verification.md",
            "models/subassemblies/benchdog_clamp/cbpf/model.expected.json",
            "models/subassemblies/benchdog_clamp/cbpf/qualification.md",
            "build.yml",
        )
        result = expand_model_dependents(changed_selection(
            branch="dev", paths=paths, modules=modules, models=models), models)
        self.assertEqual(set(result.models), {"hub75-panel", "benchdog-clamp"})
        self.assertEqual(result.modules, ())
        source_change = expand_model_dependents(changed_selection(
            branch="dev", paths=("models/components/hub75_panel/cbpf/hub75_panel.py",),
            modules=modules, models=models), models)
        self.assertEqual(set(source_change.models), {
            "hub75-panel", "wood-leddisplay-v1", "wood-leddisplay-v2",
            "hub75-display-frame-2panel", "hub75-screen", "hub75-screen-2panel",
        })
        local_change = expand_model_dependents(changed_selection(
            branch="dev", paths=("models/assemblies/wood_leddisplay_v1/cbpf/wood_display_v1_assemblies.py",),
            modules=modules, models=models), models)
        self.assertIn("wood-leddisplay-v1", local_change.models)
        self.assertNotIn("wood-leddisplay-v2", local_change.models)

    def test_selected_component_expands_to_transitive_dependents(self):
        selection = BuildSelection(
            branch="dev",
            modules=(),
            models=("box",),
            tasks=("test", "build"),
        )
        result = expand_model_dependents(selection, MODELS)
        self.assertEqual(result.models, ("box", "screen", "case"))

    def test_unknown_selected_model_is_not_silently_discarded(self):
        selection = BuildSelection("dev", (), ("missing",), ("build",))
        with self.assertRaisesRegex(ConfigError, "unknown model"):
            expand_model_dependents(selection, MODELS)

    def test_dependent_expansion_preserves_build_overrides(self):
        selection = BuildSelection(
            branch="issue/review",
            modules=(),
            models=("box",),
            tasks=("test", "build"),
            verification="regression",
            output_scope="test",
        )
        result = expand_model_dependents(selection, MODELS)

        self.assertEqual(result.verification, "regression")
        self.assertEqual(result.output_scope, "test")
        self.assertEqual(result.models, ("box", "screen", "case"))

    def test_changed_process_false_model_is_not_selected_automatically(self):
        result = changed_selection(
            branch="dev",
            paths=("models/parked/model.yml",),
            modules=MODULES,
            models=MODELS,
        )
        self.assertEqual(result.modules, ())
        self.assertEqual(result.models, ())

    def test_parked_owner_configuration_refreshes_active_inventory(self):
        result = changed_selection(
            branch="dev",
            paths=("models/parked/ci.yml",),
            modules=MODULES,
            models=MODELS,
        )
        self.assertIsNone(result.models)
        self.assertIsNone(result.modules)
        self.assertIn("build", result.tasks)
        self.assertEqual(
            {model.id for model in select(MODELS, result.models)},
            {"box", "plate", "screen", "case"},
        )

    def test_parked_geometry_and_verification_still_skip(self):
        result = changed_selection(
            branch="dev",
            paths=("models/parked/cbpf/model.py",
                   "models/parked/verify/model.expected.yml"),
            modules=MODULES,
            models=MODELS,
        )
        self.assertEqual(result.models, ())
        self.assertEqual(result.modules, ())

    def test_model_impact_module_excludes_process_false_models(self):
        result = changed_selection(
            branch="dev",
            paths=("modules/build/src/build.py",),
            modules=MODULES,
            models=MODELS,
        )
        self.assertEqual(result.modules, ("build",))
        self.assertEqual(result.models, ("box", "case", "plate", "screen"))

    def test_dependent_expansion_does_not_auto_add_process_false_models(self):
        selection = BuildSelection(
            branch="dev",
            modules=(),
            models=("box",),
            tasks=("test", "build"),
        )
        result = expand_model_dependents(selection, MODELS)
        self.assertEqual(result.models, ("box", "screen", "case"))

    def test_changed_group_config_selects_models_in_that_group(self):
        result = changed_selection(
            branch="dev",
            paths=("models/components/ci.yml",),
            modules=MODULES,
            models=MODELS,
        )
        self.assertEqual(result.modules, ())
        self.assertEqual(result.models, ("box",))

    def test_changed_merge_policy_selects_only_itself(self):
        result = changed_selection(
            branch="dev",
            paths=("modules/merge-policy/src/policy.py",),
            modules=MODULES,
            models=MODELS,
        )
        self.assertEqual(result.modules, ("merge-policy",))
        self.assertEqual(result.models, ())

    def test_changed_build_module_adds_all_models(self):
        result = changed_selection(
            branch="dev",
            paths=("modules/build/src/build.py",),
            modules=MODULES,
            models=MODELS,
        )
        self.assertEqual(result.modules, ("build",))
        self.assertEqual(result.models, ("box", "case", "plate", "screen"))

    def test_changed_ci_module_is_full(self):
        result = changed_selection(
            branch="dev",
            paths=("modules/ci/src/selection.py",),
            modules=MODULES,
            models=MODELS,
        )
        self.assertIsNone(result.modules)
        self.assertIsNone(result.models)

    def test_root_ci_change_is_full(self):
        result = changed_selection(
            branch="dev",
            paths=("ci.yml",),
            modules=MODULES,
            models=MODELS,
        )
        self.assertIsNone(result.modules)
        self.assertIsNone(result.models)

    def test_docs_and_build_yml_have_no_dev_build_impact(self):
        result = changed_selection(
            branch="dev",
            paths=("docs/manual.md", "build.yml"),
            modules=MODULES,
            models=MODELS,
        )
        self.assertEqual(result.modules, ())
        self.assertEqual(result.models, ())


if __name__ == "__main__":
    unittest.main()
