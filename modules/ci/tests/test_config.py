from pathlib import Path
import os
import tempfile
import unittest
from unittest.mock import patch

from cad_model_ci.config import current_branch, load_build, load_project


class ConfigTests(unittest.TestCase):
    def test_project_reads_forge_pin_and_roots(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            (repo / "ci.yml").write_text(
                "schema: 1\n"
                "branches: {stable: main, development: dev, experimental: exp}\n"
                "generated: {build_branch: build}\n"
                "dependencies:\n"
                "  solidcraft: {image: ghcr.io/brainboxemb/cad-solidcraft:v0.3.13, version: 0.57.0}\n"
                "  forge:\n"
                "    repository: brainboxemb/lib.py.cad.cbpf\n"
                "    version: aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa\n"
                "    snapshot: step0121\n"
                "roots: {modules: modules, models: models, output: build}\n",
                encoding="utf-8",
            )
            config = load_project(repo)
            self.assertEqual(config.development_branch, "dev")
            self.assertEqual(config.experimental_branch, "exp")
            self.assertEqual(config.forge.version, "a" * 40)
            self.assertEqual(config.modules_root, Path("modules"))
            self.assertEqual(config.solidcraft.version, "0.57.0")
            self.assertEqual(config.build_branch, "build")
            self.assertEqual(config.output_root, Path("build"))

    def test_renamed_repository_accepts_only_immutable_snapshot_pin(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            path = repo / "ci.yml"
            raw = (
                "schema: 1\n"
                "branches: {stable: main, development: dev}\n"
                "generated: {build_branch: build}\n"
                "dependencies:\n"
                "  solidcraft: {image: ghcr.io/brainboxemb/cad-solidcraft:v0.3.13, version: 0.57.0}\n"
                "  forge:\n"
                "    repository: brainboxemb/lib.py.cad.cbpf\n"
                "    version: " + "a" * 40 + "\n"
                "    snapshot: step0100\n"
                "roots: {modules: modules, models: models, output: build}\n"
            )
            path.write_text(raw, encoding="utf-8")
            self.assertEqual(load_project(repo).forge.repository, "brainboxemb/lib.py.cad.cbpf")
            for invalid in (
                raw.replace("lib.py.cad.cbpf", "lib.py.cad.forge.DEV"),
                raw.replace("a" * 40, "dev"),
            ):
                path.write_text(invalid, encoding="utf-8")
                with self.assertRaisesRegex(ValueError, "exact snapshot and commit SHA"):
                    load_project(repo)

    def test_matching_build_yml_is_used(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            (repo / "build.yml").write_text(
                "schema: 1\nbranch: issue/1-a\nmodules: [ci]\nmodels: []\ntasks: [test]\n",
                encoding="utf-8",
            )
            selection = load_build(repo, "issue/1-a")
            self.assertEqual(selection.modules, ("ci",))
            self.assertEqual(selection.tasks, ("test",))

    def test_explicit_target_request(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            path = repo / "build.yml"
            raw = ("schema: 1\nbranch: issue/targets\nmodules: []\nmodels: []\n"
                   "targets: [box-part]\ntasks: [build]\nverification: full\n")
            path.write_text(raw)
            selection = load_build(repo, "issue/targets")
            self.assertEqual(selection.targets, ("box-part",))
            self.assertEqual(selection.models, ())
            for bad in (
                raw.replace("[box-part]", "[]"),
                raw.replace("[box-part]", "all"),
                raw.replace("[box-part]", "[box-part, box-part]"),
                raw.replace("models: []", "models: all"),
                raw.replace("models: []", "models: [box]"),
                raw.replace("tasks: [build]", "tasks: [test]"),
            ):
                with self.subTest(bad=bad):
                    path.write_text(bad)
                    with self.assertRaises(ValueError):
                        load_build(repo, "issue/targets")

    def test_duplicate_selections_are_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            raw = ("schema: 1\nbranch: exp\nmodules: [ci]\nmodels: [box]\n"
                   "tasks: [test, build]\nverification: full\n")
            for bad in (raw.replace("[ci]", "[ci, ci]"),
                        raw.replace("[box]", "[box, box]"),
                        raw.replace("[test, build]", "[test, test, build]")):
                (repo / "build.yml").write_text(bad)
                with self.assertRaisesRegex(ValueError, "duplicate"):
                    load_build(repo, "exp")

    def test_matching_build_yml_rejects_all_qualification_pin_overrides(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            for ref in ("a" * 40, "exp"):
                for tasks in ("[build]", "[test]"):
                    with self.subTest(ref=ref, tasks=tasks):
                        (repo / "build.yml").write_text(
                            "schema: 1\nbranch: chore/forge-candidate\n"
                            "modules: [build]\nmodels: all\n"
                            f"tasks: {tasks}\nqualification:\n  forge:\n    ref: {ref}\n",
                            encoding="utf-8",
                        )
                        with self.assertRaisesRegex(ValueError, "pin CBPF in ci.yml"):
                            load_build(repo, "chore/forge-candidate")

    def test_matching_build_yml_can_request_rolling_test_output(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            (repo / "build.yml").write_text(
                "schema: 1\n"
                "branch: chore/review-output\n"
                "modules: [build]\n"
                "models: all\n"
                "tasks: [build]\n"
                "output:\n"
                "  scope: test\n",
                encoding="utf-8",
            )

            selection = load_build(repo, "chore/review-output")

            self.assertEqual(selection.output_scope, "test")

    def test_rolling_test_output_requires_build_task(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            (repo / "build.yml").write_text(
                "schema: 1\n"
                "branch: chore/review-output\n"
                "modules: [ci]\n"
                "models: []\n"
                "tasks: [test]\n"
                "output:\n"
                "  scope: test\n",
                encoding="utf-8",
            )

            with self.assertRaisesRegex(ValueError, "requires the build task"):
                load_build(repo, "chore/review-output")

    def test_mismatched_build_yml_is_ignored(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            (repo / "build.yml").write_text(
                "schema: 1\n"
                "branch: issue/1-a\n"
                "modules: [build]\n"
                "models: all\n"
                "tasks: [build]\n"
                "qualification:\n"
                "  forge:\n"
                f"    ref: {'c' * 40}\n",
                encoding="utf-8",
            )
            self.assertIsNone(load_build(repo, "dev"))

    @patch.dict(os.environ, {"GITHUB_HEAD_REF": "issue/15-work"}, clear=False)
    def test_github_head_ref_is_the_work_branch(self):
        self.assertEqual(current_branch(Path(".")), "issue/15-work")


if __name__ == "__main__":
    unittest.main()
