from pathlib import Path
import tempfile
import unittest

from cad_model_build.config import (
    active_variant_ids,
    BuildConfigError,
    discover_models,
    load_project,
)


PROJECT = """schema: 1
branches:
  stable: main
  development: dev
generated:
  build_branch: build
dependencies:
  forge:
    repository: brainboxemb/lib.py.cad.cbpf
    version: aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa
    snapshot: step0109
  solidcraft:
    image: ghcr.io/brainboxemb/cad-solidcraft:v0.3.5
    version: 0.48.1
roots:
  modules: modules
  models: models
  output: build
"""


def write_project(repo: Path) -> None:
    (repo / "ci.yml").write_text(PROJECT, encoding="utf-8")


def write_source(model: Path, relative: str) -> None:
    source = model / relative
    source.parent.mkdir(parents=True, exist_ok=True)
    source.write_text("object()\n", encoding="utf-8")


class BuildConfigTests(unittest.TestCase):
    def test_generated_branch_must_not_alias_a_source_or_review_scope(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            for name in ("main", "dev", "exp", "test"):
                (repo / "ci.yml").write_text(PROJECT.replace("build_branch: build", f"build_branch: {name}"))
                with self.subTest(name=name), self.assertRaisesRegex(BuildConfigError, "distinct generated branch"):
                    load_project(repo)

    def test_inventory_reads_each_owner_and_group_once(self):
        from unittest.mock import patch
        from cad_model_build import config
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            write_project(repo)
            group = repo / "models/basic"
            group.mkdir(parents=True, exist_ok=True)
            group_file = group / "ci.yml"
            group_file.write_text("schema: 1\nkind: group\npriority: 10\n")
            for name in ("active", "parked"):
                model = group / name
                write_source(model, "cbpf/model.py")
                (model / "ci.yml").write_text(
                    f"schema: 1\nid: {name}\nbuilder: forge\nsource: cbpf/model.py\n"
                    f"process: {'true' if name == 'active' else 'false'}\n")
            project = load_project(repo)
            with patch.object(config, "_mapping", wraps=config._mapping) as read:
                inventory = config.read_models(repo, project.models_root)
            self.assertCountEqual([call.args[0] for call in read.call_args_list],
                                  [group_file, group / "active/ci.yml", group / "parked/ci.yml"])
            self.assertEqual([(model.id, model.priority, model.process) for model in inventory],
                             [("active", 10, True), ("parked", 10, False)])
            self.assertIn("models/basic/ci.yml", inventory[0].watch)
            self.assertEqual([m.id for m in discover_models(repo, project)], ["active"])

    def test_explicit_model_test_groups(self):
        import yaml
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            write_project(repo)
            model = repo / "models/box"
            write_source(model, "cbpf/model.py")
            path = model / "ci.yml"
            config = {"schema": 1, "id": "box", "builder": "forge",
                      "source": "cbpf/model.py"}
            groups = {"model": ["test_one", "test_two"], "regression": ["test_two"]}
            path.write_text(yaml.safe_dump({**config, "verification": groups}))
            result = discover_models(repo, load_project(repo))[0]
            self.assertEqual(result.verification,
                             {"model": ("test_one", "test_two"), "regression": ("test_two",)})
            for invalid in (None, {}, {"model": ["test_one"]},
                            {"model": ["test_one"], "regression": ["test_two"]},
                            {"model": ["test_one", "test_one"], "regression": ["test_one"]},
                            {"model": ["bad"], "regression": ["bad"]},
                            {"model": ["test_one"], "regression": []}):
                path.write_text(yaml.safe_dump({**config, "verification": invalid}))
                with self.subTest(invalid=invalid), self.assertRaises(BuildConfigError):
                    discover_models(repo, load_project(repo))

    def test_released_scpf_and_mutable_cbpf_pins_are_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            config = repo / "ci.yml"
            legacy = PROJECT.replace("brainboxemb/lib.py.cad.cbpf",
                                     "brainboxemb/lib.py.solidcraft.forge").replace(
                "version: " + "a" * 40 + "\n    snapshot: step0109", "version: v0.14.0")
            for bad in (legacy, PROJECT.replace("a" * 40, "dev"),
                        PROJECT.replace("    snapshot: step0109\n", "")):
                config.write_text(bad, encoding="utf-8")
                with self.assertRaisesRegex(BuildConfigError, "exact snapshot and commit SHA"):
                    load_project(repo)

    def test_native_workers_are_explicit_and_bounded(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            config = repo / "ci.yml"
            config.write_text(PROJECT, encoding="utf-8")
            self.assertEqual(load_project(repo).native_workers, 1)
            for workers in (1, 2, 3, 4):
                config.write_text(PROJECT + f"\nexecution:\n  native_workers: {workers}\n", encoding="utf-8")
                self.assertEqual(load_project(repo).native_workers, workers)
            for value in ("0", "5", "true", "'3'", "2.5"):
                config.write_text(PROJECT + f"\nexecution:\n  native_workers: {value}\n", encoding="utf-8")
                with self.assertRaisesRegex(BuildConfigError, "native_workers"):
                    load_project(repo)

    def test_import_paths_are_ordered_repository_relative_patterns(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            config = repo / "ci.yml"
            accepted = PROJECT.replace("step0109", "step0110")
            config.write_text(accepted, encoding="utf-8")
            self.assertEqual(load_project(repo).import_paths, ())
            suffix = "\nexecution:\n  import_paths: ['models/components/*/cbpf', 'models/**/cbpf']\n"
            config.write_text(accepted + suffix, encoding="utf-8")
            self.assertEqual(load_project(repo).import_paths,
                             ("models/components/*/cbpf", "models/**/cbpf"))
            for invalid in ("null", "models", "[true]", "['']", "['../outside']", "['/tmp']"):
                config.write_text(accepted + f"\nexecution:\n  import_paths: {invalid}\n", encoding="utf-8")
                with self.assertRaisesRegex(BuildConfigError, "import_paths"):
                    load_project(repo)
            config.write_text(PROJECT + suffix, encoding="utf-8")
            with self.assertRaisesRegex(BuildConfigError, "S110"):
                load_project(repo)
            config.write_text(accepted.replace("step0110", "step0109") + suffix, encoding="utf-8")
            with self.assertRaisesRegex(BuildConfigError, "S110"):
                load_project(repo)

    def test_single_source_is_one_variant_with_owner_id(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            write_project(repo)
            model = repo / "models" / "components" / "box"
            write_source(model, "cbpf/model.py")
            (model / "ci.yml").write_text(
                """schema: 1
id: box
builder: forge
source: cbpf/model.py
artifacts: [stl]
snapshot:
  camera:
    yaw: -0.4
snapshots:
  - name: top.png
    camera:
      pitch: -1.55
""",
                encoding="utf-8",
            )

            project = load_project(repo)
            models = discover_models(repo, project)
            self.assertEqual(project.build_branch, "build")
            self.assertEqual(project.development_branch, "dev")
            self.assertEqual(project.forge.version, "a" * 40)
            self.assertEqual(len(models), 1)
            self.assertEqual(models[0].id, "box")
            self.assertEqual(models[0].variants[0].id, "box")
            self.assertEqual(models[0].variants[0].source, Path("cbpf/model.py"))
            self.assertEqual(models[0].artifacts, ("stl",))
            self.assertIsNone(models[0].stl_quality)
            self.assertEqual(models[0].snapshot_camera, {"yaw": -0.4})
            self.assertEqual(models[0].snapshots[0].name, "top.png")
            self.assertIsNone(models[0].snapshots[0].exploded_view)

    def test_artifacts_can_define_explicit_stl_quality(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            write_project(repo)
            model = repo / "models" / "box"
            write_source(model, "cbpf/model.py")
            (model / "ci.yml").write_text(
                """schema: 1
id: box
builder: forge
source: cbpf/model.py
artifacts:
  stl:
    quality: fine
""",
                encoding="utf-8",
            )

            models = discover_models(repo, load_project(repo))

            self.assertEqual(models[0].artifacts, ("stl",))
            self.assertEqual(models[0].stl_quality, "fine")

    def test_invalid_stl_quality_shape_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            write_project(repo)
            model = repo / "models" / "box"
            write_source(model, "cbpf/model.py")
            (model / "ci.yml").write_text(
                """schema: 1
id: box
builder: forge
source: cbpf/model.py
artifacts:
  stl:
    quality: ""
""",
                encoding="utf-8",
            )

            with self.assertRaisesRegex(
                BuildConfigError,
                "artifacts.stl.quality",
            ):
                discover_models(repo, load_project(repo))

    def test_explicit_stl_chord_and_invalid_values(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            write_project(repo)
            model = repo / "models" / "box"
            write_source(model, "cbpf/model.py")
            prefix = "schema: 1\nid: box\nbuilder: forge\nsource: cbpf/model.py\nartifacts:\n  stl:\n"
            path = model / "ci.yml"
            path.write_text(prefix + "    chord_mm: 0.04\n", encoding="utf-8")
            (result,) = discover_models(repo, load_project(repo))
            self.assertEqual(result.stl_chord_mm, 0.04)
            self.assertIsNone(result.stl_quality)
            for value in ("0", "-1", "true", "'0.04'", ".nan", ".inf"):
                with self.subTest(value=value):
                    path.write_text(prefix + f"    chord_mm: {value}\n", encoding="utf-8")
                    with self.assertRaisesRegex(BuildConfigError, "chord_mm"):
                        discover_models(repo, load_project(repo))
            path.write_text(prefix + "    quality: fine\n    chord_mm: 0.04\n", encoding="utf-8")
            with self.assertRaisesRegex(BuildConfigError, "mutually exclusive"):
                discover_models(repo, load_project(repo))

    def test_multi_variant_owner_expands_sources(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            write_project(repo)
            model = repo / "models" / "components" / "rail"
            write_source(model, "cbpf/model.py")
            write_source(model, "cbpf/makita.py")
            (model / "ci.yml").write_text(
                """schema: 1
id: guide-rail
builder: forge
variants:
  - id: guide-rail
    source: cbpf/model.py
  - id: guide-rail-makita
    source: cbpf/makita.py
""",
                encoding="utf-8",
            )

            models = discover_models(repo, load_project(repo))
            self.assertEqual(
                [(item.id, item.source) for item in models[0].variants],
                [
                    ("guide-rail", Path("cbpf/model.py")),
                    ("guide-rail-makita", Path("cbpf/makita.py")),
                ],
            )
            self.assertEqual(
                active_variant_ids(models),
                {"guide-rail", "guide-rail-makita"},
            )

    def test_qualification_sources_are_not_public_variant_ids(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            write_project(repo)
            model = repo / "models" / "box"
            write_source(model, "cbpf/model.py")
            write_source(model, "cbpf/marked.py")
            path = model / "ci.yml"
            raw = """schema: 1
id: box
builder: forge
source: cbpf/model.py
qualifications:
  - id: box-marked-check
    source: cbpf/marked.py
"""
            path.write_text(raw, encoding="utf-8")
            (owner,) = discover_models(repo, load_project(repo))
            self.assertEqual([(v.id, v.qualification_only) for v in owner.variants],
                             [("box", False), ("box-marked-check", True)])
            self.assertEqual(active_variant_ids((owner,)), {"box"})
            for bad in (raw.replace("box-marked-check", "box"),
                        raw.replace("cbpf/marked.py", "cbpf/missing.py"),
                        raw.split("qualifications:")[0] + "qualifications: []\n"):
                path.write_text(bad, encoding="utf-8")
                with self.assertRaises(BuildConfigError):
                    discover_models(repo, load_project(repo))

    def test_variant_artifact_and_snapshot_overrides(self):
        import yaml
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            write_project(repo)
            root = repo / "models/box"
            for name in ("model", "part", "inherited"):
                write_source(root, f"cbpf/{name}.py")
            data = {
                "schema": 1, "id": "box", "builder": "forge",
                "artifacts": {"stl": {"quality": "fine"}},
                "snapshots": [{"name": "exploded.png", "exploded_view": "Review"}],
                "variants": [
                    {"id": "box", "source": "cbpf/model.py", "artifacts": []},
                    {"id": "box-part", "source": "cbpf/part.py",
                     "artifacts": {"stl": {"chord_mm": .1}}, "snapshots": []},
                    {"id": "box-inherited", "source": "cbpf/inherited.py"},
                ],
            }
            path = root / "ci.yml"
            path.write_text(yaml.safe_dump(data))
            a, b, c = discover_models(repo, load_project(repo))[0].variants
            self.assertEqual(a.artifacts, ())
            self.assertIsNone(a.snapshots)
            self.assertEqual(b.artifacts, ("stl",))
            self.assertEqual(b.stl_chord_mm, .1)
            self.assertEqual(b.snapshots, ())
            self.assertIsNone(c.artifacts)
            self.assertIsNone(c.snapshots)
            for key, value in (("artifacts", ["unknown"]),
                               ("snapshots", [{"name": "model.png"}])):
                data["variants"][1][key] = value
                path.write_text(yaml.safe_dump(data))
                with self.assertRaises(BuildConfigError):
                    discover_models(repo, load_project(repo))
                data["variants"][1].pop(key)

    def test_variant_snapshot_camera_is_optional(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            write_project(repo)
            model = repo / "models" / "panel"
            write_source(model, "cbpf/model.py")
            config = model / "ci.yml"
            raw = """schema: 1
id: panel
builder: forge
variants:
  - id: panel-detail
    source: cbpf/model.py
    snapshot:
      camera:
        target: [0, 0, 7.25]
  - id: panel-basic
    source: cbpf/model.py
snapshot:
  camera:
    target: [0, 0, 160]
"""
            config.write_text(raw, encoding="utf-8")
            (owner,) = discover_models(repo, load_project(repo))
            self.assertEqual(owner.variants[0].snapshot_camera, {"target": [0, 0, 7.25]})
            self.assertIsNone(owner.variants[1].snapshot_camera)
            config.write_text(raw.replace("[0, 0, 7.25]", "[0, 0]"), encoding="utf-8")
            with self.assertRaises(BuildConfigError):
                discover_models(repo, load_project(repo))

    def test_source_and_variants_are_mutually_exclusive(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            write_project(repo)
            model = repo / "models" / "box"
            write_source(model, "cbpf/model.py")
            (model / "ci.yml").write_text(
                """schema: 1
id: box
builder: forge
source: cbpf/model.py
variants:
  - id: box-alt
    source: cbpf/model.py
""",
                encoding="utf-8",
            )
            with self.assertRaisesRegex(
                BuildConfigError,
                "exactly one of source or variants",
            ):
                discover_models(repo, load_project(repo))

    def test_variant_ids_are_globally_unique(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            write_project(repo)
            first = repo / "models" / "first"
            second = repo / "models" / "second"
            write_source(first, "cbpf/a.py")
            write_source(second, "cbpf/b.py")
            (first / "ci.yml").write_text(
                """schema: 1
id: first
builder: forge
variants:
  - id: shared
    source: cbpf/a.py
""",
                encoding="utf-8",
            )
            (second / "ci.yml").write_text(
                """schema: 1
id: second
builder: forge
variants:
  - id: shared
    source: cbpf/b.py
""",
                encoding="utf-8",
            )
            with self.assertRaisesRegex(BuildConfigError, "duplicate build variant id"):
                discover_models(repo, load_project(repo))


    def test_nearest_group_priority_is_inherited(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            write_project(repo)
            (repo / "models").mkdir()
            (repo / "models/ci.yml").write_text(
                "schema: 1\nkind: group\npriority: 100\n",
                encoding="utf-8",
            )
            components = repo / "models/components"
            components.mkdir()
            (components / "ci.yml").write_text(
                "schema: 1\nkind: group\npriority: 20\n",
                encoding="utf-8",
            )
            model = components / "box"
            write_source(model, "cbpf/model.py")
            (model / "ci.yml").write_text(
                "schema: 1\nid: box\nbuilder: forge\nsource: cbpf/model.py\n",
                encoding="utf-8",
            )

            models = discover_models(repo, load_project(repo))

            self.assertEqual(len(models), 1)
            self.assertEqual(models[0].priority, 20)

    def test_group_config_is_not_a_model(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            write_project(repo)
            group = repo / "models/components"
            group.mkdir(parents=True)
            (group / "ci.yml").write_text(
                "schema: 1\nkind: group\npriority: 20\n",
                encoding="utf-8",
            )
            model = group / "box"
            write_source(model, "cbpf/model.py")
            (model / "ci.yml").write_text(
                "schema: 1\nid: box\nbuilder: forge\nsource: cbpf/model.py\n",
                encoding="utf-8",
            )

            models = discover_models(repo, load_project(repo))

            self.assertEqual([model.id for model in models], ["box"])

    def test_invalid_group_priority_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            write_project(repo)
            group = repo / "models/components"
            group.mkdir(parents=True)
            (group / "ci.yml").write_text(
                "schema: 1\nkind: group\npriority: -1\n",
                encoding="utf-8",
            )

            with self.assertRaisesRegex(
                BuildConfigError,
                "group priority must be a non-negative integer",
            ):
                discover_models(repo, load_project(repo))

    def test_dependencies_are_discovered_and_validated(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            write_project(repo)
            component = repo / "models" / "panel"
            assembly = repo / "models" / "screen"
            write_source(component, "cbpf/model.py")
            write_source(assembly, "cbpf/model.py")
            (component / "ci.yml").write_text(
                "schema: 1\nid: panel\nbuilder: forge\nsource: cbpf/model.py\n",
                encoding="utf-8",
            )
            (assembly / "ci.yml").write_text(
                "schema: 1\nid: screen\nbuilder: forge\nsource: cbpf/model.py\n"
                "dependencies: [panel]\n"
                "execution_dependencies: []\n",
                encoding="utf-8",
            )

            models = discover_models(repo, load_project(repo))
            by_id = {model.id: model for model in models}
            self.assertEqual(by_id["screen"].dependencies, ("panel",))
            self.assertEqual(by_id["screen"].execution_dependencies, ())
            self.assertIsNone(by_id["panel"].execution_dependencies)
            with (assembly / "ci.yml").open("a", encoding="utf-8") as stream:
                stream.write("execution_dependencies: [missing]\n")
            with self.assertRaisesRegex(BuildConfigError, "subset"):
                discover_models(repo, load_project(repo))

    def test_unknown_dependency_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            write_project(repo)
            model = repo / "models" / "screen"
            write_source(model, "cbpf/model.py")
            (model / "ci.yml").write_text(
                "schema: 1\nid: screen\nbuilder: forge\nsource: cbpf/model.py\n"
                "dependencies: [missing]\n",
                encoding="utf-8",
            )
            with self.assertRaisesRegex(BuildConfigError, "unknown model dependency"):
                discover_models(repo, load_project(repo))

    def test_dependency_cycle_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            write_project(repo)
            for model_id, dependency in (("a", "b"), ("b", "a")):
                model = repo / "models" / model_id
                write_source(model, "cbpf/model.py")
                (model / "ci.yml").write_text(
                    f"schema: 1\nid: {model_id}\nbuilder: forge\n"
                    "source: cbpf/model.py\n"
                    f"dependencies: [{dependency}]\n",
                    encoding="utf-8",
                )
            with self.assertRaisesRegex(BuildConfigError, "cyclic model dependency"):
                discover_models(repo, load_project(repo))

    def test_snapshots_are_optional(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            write_project(repo)
            model = repo / "models" / "box"
            write_source(model, "cbpf/model.py")
            (model / "ci.yml").write_text(
                "schema: 1\nid: box\nbuilder: forge\nsource: cbpf/model.py\n",
                encoding="utf-8",
            )
            models = discover_models(repo, load_project(repo))
            self.assertEqual(models[0].snapshots, ())


    def test_snapshot_can_select_named_exploded_view(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            write_project(repo)
            model = repo / "models" / "assembly"
            write_source(model, "cbpf/model.py")
            (model / "ci.yml").write_text(
                """schema: 1
id: assembly
builder: forge
source: cbpf/model.py
snapshots:
  - name: exploded.png
    exploded_view: Assembly review
    camera:
      yaw: -0.5
""",
                encoding="utf-8",
            )

            models = discover_models(repo, load_project(repo))

            self.assertEqual(
                models[0].snapshots[0].exploded_view,
                "Assembly review",
            )
            self.assertEqual(
                models[0].snapshots[0].camera,
                {"yaw": -0.5},
            )

    def test_snapshot_can_select_named_configuration(self):
        from cad_model_build.config import _snapshots

        path = Path("ci.yml")
        spec, = _snapshots({"snapshots": [{"name": "open.png", "configuration": "Open"}]}, path)
        self.assertEqual(spec.configuration, "Open")
        self.assertIsNone(spec.exploded_view)
        for extra in ({"configuration": ""}, {"configuration": 1},
                      {"configuration": "Open", "exploded_view": "Review"}):
            with self.subTest(extra=extra), self.assertRaises(BuildConfigError):
                _snapshots({"snapshots": [{"name": "open.png", **extra}]}, path)

    def test_blank_snapshot_exploded_view_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            write_project(repo)
            model = repo / "models" / "assembly"
            write_source(model, "cbpf/model.py")
            (model / "ci.yml").write_text(
                """schema: 1
id: assembly
builder: forge
source: cbpf/model.py
snapshots:
  - name: exploded.png
    exploded_view: "   "
""",
                encoding="utf-8",
            )

            with self.assertRaisesRegex(
                BuildConfigError,
                "exploded_view must be non-empty text",
            ):
                discover_models(repo, load_project(repo))

    def test_process_false_model_is_not_discovered(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            write_project(repo)
            model = repo / "models" / "box"
            write_source(model, "cbpf/model.py")
            (model / "ci.yml").write_text(
                "schema: 1\nid: box\nbuilder: forge\n"
                "source: cbpf/model.py\nprocess: false\n",
                encoding="utf-8",
            )
            self.assertEqual(discover_models(repo, load_project(repo)), ())
            parked = discover_models(repo, load_project(repo), include_disabled=True)
            self.assertEqual([model.id for model in parked], ["box"])
            self.assertFalse(parked[0].process)


class SolidCraftPathPolicyTests(unittest.TestCase):
    def test_only_managed_font_directory_is_allowed(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            config = repo / "ci.yml"
            base = PROJECT.replace("step0109", "step0115")
            for paths in ("[]", "[/usr/share/fonts]"):
                config.write_text(base.replace("version: 0.48.1",
                    "version: 0.57.0\n    allowed_paths: " + paths), encoding="utf-8")
                self.assertEqual(load_project(repo).solidcraft.allowed_paths,
                                 () if paths == "[]" else ("/usr/share/fonts",))
            for paths in ("[/]", "[/tmp]", "[/usr/share/fonts, /tmp]", "'/usr/share/fonts'", "null"):
                config.write_text(base.replace("version: 0.48.1",
                    "version: 0.57.0\n    allowed_paths: " + paths), encoding="utf-8")
                with self.assertRaisesRegex(BuildConfigError, "allowed_paths"):
                    load_project(repo)


if __name__ == "__main__":
    unittest.main()
