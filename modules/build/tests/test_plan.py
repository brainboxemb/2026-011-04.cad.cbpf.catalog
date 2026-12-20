from pathlib import Path
from dataclasses import replace
import tempfile
import unittest
from unittest.mock import patch

from cad_model_build.config import (
    BuildConfigError,
    ForgePin,
    ModelConfig,
    ModelVariant,
    ProjectConfig,
    SnapshotSpec,
    SolidCraftPin,
)
from cad_model_build.plan import resolve_plan


class BuildPlanTests(unittest.TestCase):
    def project(self):
        return ProjectConfig(
            stable_branch="main",
            development_branch="dev",
            build_branch="build",
            forge=ForgePin("brainboxemb/lib.py.cad.cbpf", "a" * 40, "step0121"),
            solidcraft=SolidCraftPin(
                "ghcr.io/brainboxemb/cad-solidcraft:v0.3.5",
                "0.48.1",
            ),
            models_root=Path("models"),
            output_root=Path("build"),
        )

    @patch("cad_model_build.plan.source_sha", return_value="b" * 40)
    def test_experiment_output_is_isolated(self, _source_sha):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            model = ModelConfig(
                id="box", root=repo / "models/box",
                variants=(ModelVariant("box", Path("cbpf/model.py")),),
                artifacts=(), snapshots=(),
            )
            kwargs = dict(repo=repo, project=self.project(), models=(model,),
                          selected_ids=("box",))
            plan = resolve_plan(**kwargs, namespace="exp", source_ref="exp")
            self.assertEqual((plan["namespace"], plan["source_ref"]), ("exp", "exp"))
            with self.assertRaisesRegex(BuildConfigError, "only active models"):
                resolve_plan(**{**kwargs, "models": (replace(model, process=False),)},
                             namespace="exp", source_ref="exp")
            for namespace, source in (("dev", "exp"), ("main", "exp"),
                                      ("exp", "dev"), ("exp", None)):
                with self.subTest(namespace=namespace, source=source):
                    with self.assertRaisesRegex(BuildConfigError, "experiment"):
                        resolve_plan(**kwargs, namespace=namespace, source_ref=source)

    @patch("cad_model_build.plan.source_sha", return_value="b" * 40)
    def test_experiment_pr_plan_preserves_temporary_source(self, _source_sha):
        model = ModelConfig(
            "box", Path("models/box"),
            (ModelVariant("box", Path("cbpf/model.py")),), (), ())
        kwargs = dict(repo=Path("."), project=self.project(), models=(model,),
                      selected_ids=("box",), namespace="exp",
                      source_ref="issue/383-experiment", verification="full")
        plan = resolve_plan(**kwargs, source_base_ref="exp")
        self.assertEqual(plan["namespace"], "exp")
        self.assertEqual(plan["source_ref"], "issue/383-experiment")
        self.assertEqual(plan["source_sha"], "b" * 40)
        self.assertEqual(plan["models"][0]["built_source_sha"], "b" * 40)
        for override in (
            {}, {"source_base_ref": "dev"}, {"source_base_ref": "main"},
            {"source_base_ref": "exp", "source_ref": "dev"},
            {"source_base_ref": "exp", "source_ref": "main"},
            {"source_base_ref": "exp", "source_ref": "build"},
            {"source_base_ref": "exp", "source_ref": "exp"},
            {"source_base_ref": "exp", "source_ref": None},
            {"source_base_ref": "exp", "namespace": "dev"},
            {"source_base_ref": "exp", "namespace": "test"},
        ):
            with self.subTest(override=override), self.assertRaisesRegex(BuildConfigError, "experiment"):
                resolve_plan(**{**kwargs, **override})

    @patch("cad_model_build.plan.source_sha", return_value="b" * 40)
    def test_exp_regression_uses_same_isolated_namespace(self, _source_sha):
        project = replace(self.project(), forge=ForgePin(
            "brainboxemb/lib.py.cad.cbpf", "a" * 40, "step0121"))
        kwargs = dict(repo=Path("."), project=project, models=(), selected_ids=(),
                      namespace="exp", source_ref="exp", verification="regression")
        result = resolve_plan(**kwargs)
        self.assertEqual(result["verification"], "regression")
        for namespace, source in (("main", "main"), ("test", "issue/review"), ("dev", "exp")):
            with self.subTest(namespace=namespace), self.assertRaises(BuildConfigError):
                resolve_plan(**{**kwargs, "namespace": namespace, "source_ref": source})

    @patch("cad_model_build.plan.source_sha", return_value="b" * 40)
    def test_model_test_groups_are_retained_in_plan(self, _source_sha):
        model = ModelConfig(
            id="box", root=Path("models/box"),
            variants=(ModelVariant("box", Path("cbpf/model.py")),),
            artifacts=(), snapshots=(),
            verification={"model": ("test_one", "test_two"), "regression": ("test_two",)},
        )
        plan = resolve_plan(repo=Path("."), project=self.project(), models=(model,),
                            selected_ids=("box",), namespace="dev")
        self.assertEqual(plan["models"][0]["model_tests"],
                         {"model": ["test_one", "test_two"], "regression": ["test_two"]})

    @patch("cad_model_build.plan.source_sha", return_value="b" * 40)
    def test_variant_exports_and_views_override_owner_defaults(self, _source_sha):
        model = ModelConfig(
            id="box", root=Path("models/box"),
            variants=(
                ModelVariant("box", Path("cbpf/model.py"), artifacts=()),
                ModelVariant("box-part", Path("cbpf/part.py"),
                             artifacts=("stl",), stl_chord_mm=.1, snapshots=()),
                ModelVariant("box-inherited", Path("cbpf/inherited.py")),
            ),
            artifacts=("stl",), stl_quality="fine",
            snapshots=(SnapshotSpec("exploded.png", {}, "Review"),),
        )
        plan = resolve_plan(repo=Path("."), project=self.project(),
                            models=(model,), selected_ids=("box",), namespace="dev")
        rows = {r["id"]: r for r in plan["models"]}
        self.assertIsNone(rows["box"]["native"]["stl"])
        self.assertEqual(rows["box"]["artifact_options"], {})
        self.assertEqual(rows["box"]["snapshots"][0]["exploded_view"], "Review")
        self.assertEqual(rows["box-part"]["native"]["stl"], "models/box-part/model.stl")
        self.assertEqual(rows["box-part"]["artifact_options"], {"stl": {"chord_mm": .1}})
        self.assertEqual(rows["box-part"]["snapshots"], [])
        self.assertEqual(rows["box-inherited"]["artifact_options"], {"stl": {"quality": "fine"}})
        self.assertEqual(len(rows["box-inherited"]["snapshots"]), 1)

    @patch("cad_model_build.plan.source_sha", return_value="b" * 40)
    def test_single_source_owner_keeps_existing_output_shape(self, _source_sha):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            root = repo / "models" / "box"
            model = ModelConfig(
                id="box",
                root=root,
                variants=(ModelVariant("box", Path("cbpf/model.py")),),
                artifacts=("stl",),
                snapshots=(
                    SnapshotSpec(
                        "top.png",
                        {"pitch": -1.55},
                        exploded_view="Assembly review",
                    ),
                ),
                snapshot_camera={"yaw": -0.4},
            )
            plan = resolve_plan(
                repo=repo,
                project=self.project(),
                models=(model,),
                selected_ids=("box",),
                namespace="dev",
            )
            row = plan["models"][0]
            self.assertEqual(row["id"], "box")
            self.assertEqual(row["owner"], "box")
            self.assertEqual(row["commands"], "models/box/solidcraft.json")
            self.assertEqual(row["snapshot"]["camera"], {"yaw": -0.4})
            self.assertEqual(row["native"]["stl"], "models/box/model.stl")
            self.assertEqual(row["artifact_options"], {})
            self.assertEqual(row["drawings"], [])
            self.assertEqual(row["snapshots"][0]["path"], "models/box/top.png")
            self.assertEqual(
                row["snapshots"][0]["exploded_view"],
                "Assembly review",
            )

    @patch("cad_model_build.plan.source_sha", return_value="b" * 40)
    def test_independent_qualification_omits_only_publication_previews(self, _source_sha):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            model = ModelConfig(
                id="box", root=repo / "models/box",
                variants=(ModelVariant("box", Path("cbpf/model.py")),),
                artifacts=("stl",),
                snapshots=(SnapshotSpec("top.png", {"pitch": 1}),
                           SnapshotSpec("exploded.png", {}, exploded_view="Assembly review"),
                           SnapshotSpec("open.png", configuration="Open")),
            )
            project = replace(self.project(), forge=ForgePin(
                "brainboxemb/lib.py.cad.cbpf", "a" * 40, "step0121"))
            kwargs = dict(repo=repo, project=project, models=(model,),
                          selected_ids=("box",), namespace="dev")
            ordinary = resolve_plan(**kwargs)
            qualification = resolve_plan(**kwargs, qualification=True)
            self.assertIs(qualification["publication_previews"], False)
            self.assertNotIn("publication_previews", ordinary)
            expected = ordinary["models"][0]
            actual = qualification["models"][0]
            self.assertEqual(actual, {**expected,
                "native": {**expected["native"], "png": None},
                "snapshots": expected["snapshots"][1:]})
            self.assertEqual(actual["snapshots"][1]["configuration"], "Open")
            self.assertEqual(actual["verification"], "full")
            for changes in ({"namespace": "main"}, {"verification": "baseline"},
                            {"project": replace(self.project(), forge=ForgePin(
                                "brainboxemb/lib.py.solidcraft.forge", "v0.14.0"))}, {"source_ref": "feature/test"}):
                with self.subTest(changes=changes), self.assertRaisesRegex(
                        BuildConfigError, "full CBPF DEV verification"):
                    resolve_plan(**{**kwargs, **changes}, qualification=True)
            consumer = replace(model, id="assembly", root=repo / "models/assembly",
                               variants=(ModelVariant("assembly", Path("cbpf/model.py")),),
                               dependencies=("box",))
            with_dependency = resolve_plan(**{**kwargs, "models": (model, consumer),
                "selected_ids": ("box", "assembly")}, qualification=True)
            self.assertEqual(with_dependency["models"][0]["native"]["png"],
                             "models/box/model.png")
            self.assertIsNone(with_dependency["models"][1]["native"]["png"])
            source_only = replace(consumer, execution_dependencies=())
            source_plan = resolve_plan(**{**kwargs, "models": (model, source_only),
                "selected_ids": ("box", "assembly")}, qualification=True)
            self.assertIsNone(source_plan["models"][0]["native"]["png"])
            mixed = resolve_plan(**{**kwargs, "models": (model, consumer),
                "selected_ids": ("box", "assembly"), "verification": "regression"},
                qualification=True, full_models=("box",))
            self.assertEqual(mixed["verification"], "regression")
            self.assertEqual([(row["owner"], row["verification"]) for row in mixed["models"]],
                             [("box", "full"), ("assembly", "regression")])
            self.assertIs(mixed["publication_previews"], False)
            for owners in (("missing",), ("box", "box")):
                with self.assertRaisesRegex(BuildConfigError, "full-model overrides"):
                    resolve_plan(**kwargs, verification="regression", full_models=owners)
            with self.assertRaisesRegex(BuildConfigError, "full-model overrides"):
                resolve_plan(**kwargs, full_models=("box",))

    @patch("cad_model_build.plan.source_sha", return_value="b" * 40)
    def test_s110_import_paths_are_recorded_in_plan(self, _source_sha):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            model = ModelConfig(
                id="box", root=repo / "models" / "box",
                variants=(ModelVariant("box", Path("cbpf/model.py")),),
                artifacts=(), snapshots=(),
            )
            project = replace(
                self.project(),
                forge=ForgePin("brainboxemb/lib.py.cad.cbpf", "a" * 40, "step0110"),
                native_workers=3,
                import_paths=("models/components/*/cbpf", "models/**/cbpf"),
            )
            plan = resolve_plan(repo=repo, project=project, models=(model,),
                                selected_ids=("box",), namespace="dev")
            self.assertEqual(plan["execution"], {
                "native_workers": 3,
                "import_paths": ["models/components/*/cbpf", "models/**/cbpf"],
            })

    @patch("cad_model_build.plan.source_sha", return_value="b" * 40)
    def test_explicit_stl_quality_is_preserved_as_artifact_intent(self, _source_sha):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            root = repo / "models" / "box"
            model = ModelConfig(
                id="box",
                root=root,
                variants=(ModelVariant("box", Path("cbpf/model.py")),),
                artifacts=("stl",),
                snapshots=(),
                stl_quality="fine",
            )
            plan = resolve_plan(
                repo=repo,
                project=self.project(),
                models=(model,),
                selected_ids=("box",),
                namespace="dev",
            )

            self.assertEqual(
                plan["models"][0]["artifact_options"],
                {"stl": {"quality": "fine"}},
            )

    @patch("cad_model_build.plan.source_sha", return_value="b" * 40)
    def test_explicit_stl_chord_is_preserved_as_artifact_intent(self, _source_sha):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            model = ModelConfig(
                id="box", root=repo / "models" / "box",
                variants=(ModelVariant("box", Path("cbpf/model.py")),),
                artifacts=("stl",), snapshots=(), stl_chord_mm=0.04,
            )
            plan = resolve_plan(repo=repo, project=self.project(), models=(model,),
                                selected_ids=("box",), source_ref="dev", namespace="dev")
            self.assertEqual(plan["models"][0]["artifact_options"],
                             {"stl": {"chord_mm": 0.04}})

    @patch("cad_model_build.plan.source_sha", return_value="b" * 40)
    def test_select_individual_target_and_existing_generated_inputs(self, _source_sha):
        owner = ModelConfig(
            "box", Path("models/box"),
            tuple(ModelVariant(f"box-{i}", Path("cbpf/model.py")) for i in range(22)),
            (), ())
        consumer = replace(
            owner, id="assembly", root=Path("models/assembly"),
            variants=(ModelVariant("assembly", Path("cbpf/model.py")),),
            dependencies=("box",), execution_dependencies=())
        kwargs = dict(repo=Path("."), project=self.project(),
                      models=(owner, consumer), selected_ids=("box",), namespace="dev")
        plan = resolve_plan(**kwargs, selected_targets=("box-1",))
        self.assertEqual([row["id"] for row in plan["models"]], ["box-1"])
        for bad in ((), ("missing",), ("box-1", "box-1"), ("assembly",)):
            with self.subTest(bad=bad), self.assertRaises(BuildConfigError):
                resolve_plan(**kwargs, selected_targets=bad)
        plan = resolve_plan(**{**kwargs, "selected_ids": ("assembly",)},
                            selected_targets=("assembly",))
        self.assertEqual([row["id"] for row in plan["models"]], ["assembly"])
        generated = replace(consumer, execution_dependencies=("box",))
        plan = resolve_plan(**{**kwargs, "models": (owner, generated),
                               "selected_ids": ("box", "assembly")},
                            selected_targets=("assembly",))
        self.assertEqual(len(plan["models"]), 23)

    @patch("cad_model_build.plan.source_sha", return_value="b" * 40)
    def test_selected_owner_expands_all_variants_deterministically(self, _source_sha):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            root = repo / "models" / "guide-rail"
            model = ModelConfig(
                id="guide-rail",
                root=root,
                variants=(
                    ModelVariant("guide-rail-makita", Path("cbpf/makita.py")),
                    ModelVariant("guide-rail", Path("cbpf/model.py")),
                ),
                artifacts=(),
                snapshots=(),
            )
            plan = resolve_plan(
                repo=repo,
                project=self.project(),
                models=(model,),
                selected_ids=("guide-rail",),
                namespace="dev",
            )
            self.assertEqual(
                [row["id"] for row in plan["models"]],
                ["guide-rail", "guide-rail-makita"],
            )
            self.assertTrue(all(row["owner"] == "guide-rail" for row in plan["models"]))
            self.assertEqual(
                plan["models"][1]["source"],
                "models/guide-rail/cbpf/makita.py",
            )


    @patch("cad_model_build.plan.source_sha", return_value="b" * 40)
    def test_qualification_case_is_built_in_the_normal_plan(self, _source_sha):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            owner = ModelConfig(
                id="box", root=repo / "models" / "box",
                variants=(ModelVariant("box", Path("forge/model.py")),
                          ModelVariant("box-marked-check", Path("forge/marked.py"),
                                       qualification_only=True)),
                artifacts=(), snapshots=(),
            )
            plan = resolve_plan(repo=repo, project=self.project(), models=(owner,),
                                selected_ids=("box",), namespace="dev")
            self.assertEqual([r["id"] for r in plan["models"]], ["box", "box-marked-check"])
            self.assertNotIn("qualification_only", plan["models"][0])
            self.assertIs(plan["models"][1]["qualification_only"], True)
            self.assertEqual(plan["models"][1]["native"]["sc"],
                             "models/box-marked-check/model.sc")

    @patch("cad_model_build.plan.source_sha", return_value="b" * 40)
    def test_variant_camera_overrides_owner_camera(self, _source_sha):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            model = ModelConfig(
                id="panel", root=repo / "models" / "panel",
                variants=(
                    ModelVariant("panel-detail", Path("forge/detail.py"), {"target": [0, 0, 7.25]}),
                    ModelVariant("panel-basic", Path("forge/basic.py")),
                ),
                artifacts=(), snapshots=(), snapshot_camera={"target": [0, 0, 160]},
            )
            plan = resolve_plan(repo=repo, project=self.project(), models=(model,),
                                selected_ids=("panel",), namespace="dev")
            self.assertEqual(
                {row["id"]: row["snapshot"]["camera"] for row in plan["models"]},
                {"panel-basic": {"target": [0, 0, 160]}, "panel-detail": {"target": [0, 0, 7.25]}},
            )

    @patch("cad_model_build.plan.source_sha", return_value="b" * 40)
    def test_selected_owners_are_ordered_by_priority_then_id(self, _source_sha):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            models_root = repo / "models"
            first = ModelConfig(
                id="advanced",
                root=models_root / "advanced",
                variants=(ModelVariant("advanced", Path("cbpf/model.py")),),
                artifacts=(),
                snapshots=(),
                priority=30,
            )
            second = ModelConfig(
                id="component-b",
                root=models_root / "component-b",
                variants=(ModelVariant("component-b", Path("cbpf/model.py")),),
                artifacts=(),
                snapshots=(),
                priority=20,
            )
            third = ModelConfig(
                id="component-a",
                root=models_root / "component-a",
                variants=(ModelVariant("component-a", Path("cbpf/model.py")),),
                artifacts=(),
                snapshots=(),
                priority=20,
            )
            plan = resolve_plan(
                repo=repo,
                project=self.project(),
                models=(first, second, third),
                selected_ids=("advanced", "component-b", "component-a"),
                namespace="dev",
            )

            self.assertEqual(
                [row["id"] for row in plan["models"]],
                ["component-a", "component-b", "advanced"],
            )
            self.assertEqual(
                [row["priority"] for row in plan["models"]],
                [20, 20, 30],
            )

    @patch("cad_model_build.plan.source_sha", return_value="b" * 40)
    def test_dependency_precedes_consumer_even_when_priority_would_not(self, _source_sha):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            root = repo / "models"
            dependency = ModelConfig(
                id="component",
                root=root / "component",
                variants=(ModelVariant("component", Path("cbpf/model.py")),),
                artifacts=(),
                snapshots=(),
                priority=50,
            )
            consumer = ModelConfig(
                id="assembly",
                root=root / "assembly",
                variants=(ModelVariant("assembly", Path("cbpf/model.py")),),
                artifacts=(),
                snapshots=(),
                priority=10,
                dependencies=("component",),
                execution_dependencies=(),
            )
            plan = resolve_plan(
                repo=repo,
                project=self.project(),
                models=(consumer, dependency),
                selected_ids=("assembly", "component"),
                namespace="dev",
            )
            self.assertEqual(
                [row["id"] for row in plan["models"]],
                ["component", "assembly"],
            )
            self.assertEqual(
                plan["models"][1]["dependencies"],
                ["component"],
            )
            self.assertEqual(plan["models"][1]["execution_dependencies"], [])

    @patch("cad_model_build.plan.source_sha", return_value="b" * 40)
    def test_current_plan_records_only_root_cbpf_pin(self, _source_sha):
        with tempfile.TemporaryDirectory() as tmp:
            plan = resolve_plan(
                repo=Path(tmp), project=self.project(), models=(),
                selected_ids=(), namespace="dev",
            )
            self.assertEqual(plan["forge"], {
                "repository": "brainboxemb/lib.py.cad.cbpf",
                "version": "a" * 40,
                "snapshot": "step0121",
            })

    @patch("cad_model_build.plan.source_sha", return_value="b" * 40)
    def test_unknown_namespace_is_rejected_and_test_is_valid(self, _source_sha):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            with self.assertRaisesRegex(BuildConfigError, "output namespace"):
                resolve_plan(
                    repo=repo,
                    project=self.project(),
                    models=(),
                    selected_ids=(),
                    namespace="unknown",
                    source_ref="unknown",
                )
            test = resolve_plan(
                repo=repo,
                project=self.project(),
                models=(),
                selected_ids=(),
                namespace="test",
                source_ref="chore/review",
            )

            self.assertEqual(test["namespace"], "test")
            self.assertEqual(test["source_ref"], "chore/review")
            self.assertEqual(test["source_sha"], "b" * 40)

    @patch("cad_model_build.plan.source_sha", return_value="b" * 40)
    def test_main_is_a_valid_output_namespace(self, _source_sha):
        with tempfile.TemporaryDirectory() as tmp:
            plan = resolve_plan(
                repo=Path(tmp),
                project=self.project(),
                models=(),
                selected_ids=(),
                namespace="main",
            )
            self.assertEqual(plan["namespace"], "main")
            self.assertEqual(plan["models"], [])


if __name__ == "__main__":
    unittest.main()
