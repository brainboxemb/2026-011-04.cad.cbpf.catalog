from pathlib import Path
import tempfile
import json
import subprocess
from types import SimpleNamespace
from unittest.mock import patch
import unittest

from cad_model_pages.build import (
    _build_inputs, _hugo_config, build, build_checkout_commit, require_clean_input,
)
from cad_model_pages.verify import PagesVerificationError


class PagesBuildTests(unittest.TestCase):
    def test_durable_checkout_is_identified_and_dirty_output_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            scope = root / "dev"
            scope.mkdir()
            plan = scope / "build-plan.json"
            plan.write_text("{}")
            def git(*args):
                return subprocess.run(["git", *args], cwd=root, check=True,
                                      capture_output=True, text=True).stdout.strip()
            self.assertIsNone(build_checkout_commit(scope))
            git("init")
            git("config", "user.name", "Local Test")
            git("config", "user.email", "test@example.invalid")
            git("add", ".")
            git("commit", "-m", "generated")
            self.assertEqual(build_checkout_commit(scope), git("rev-parse", "HEAD"))
            plan.write_text('{"changed": true}')
            with self.assertRaisesRegex(PagesVerificationError, "not clean"):
                build_checkout_commit(scope)

    def test_source_inputs_must_match_clean_git_revision(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            def git(*args):
                return subprocess.run(["git", *args], cwd=repo, check=True,
                                      capture_output=True, text=True).stdout.strip()
            git("init")
            git("config", "user.name", "Local Test")
            git("config", "user.email", "test@example.invalid")
            (repo / "site").mkdir()
            (repo / "site/layout.html").write_text("template")
            git("add", ".")
            git("commit", "-m", "renderer")
            sha = git("rev-parse", "HEAD")
            require_clean_input(repo, sha, "site")
            (repo / "unrelated.txt").write_text("not renderer input")
            require_clean_input(repo, sha, "site")
            (repo / "site/new.html").write_text("untracked template")
            with self.assertRaisesRegex(PagesVerificationError, "not clean"):
                require_clean_input(repo, sha, "site")
            (repo / "site/new.html").unlink()
            (repo / "site/layout.html").write_text("modified")
            with self.assertRaisesRegex(PagesVerificationError, "not clean"):
                require_clean_input(repo, sha, "site")
            git("add", "site")
            git("commit", "-m", "updated")
            with self.assertRaisesRegex(PagesVerificationError, "moved"):
                require_clean_input(repo, sha, "site")

    def test_render_uses_actual_checkout_revisions_and_retains_evidence(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source, scope, dest = root / "source", root / "generated/dev", root / "pages"
            (source / "site").mkdir(parents=True)
            scope.mkdir(parents=True)
            plan = {"schema": 1, "namespace": "dev", "source_sha": "a" * 40,
                    "models": [{"id": "box"}]}
            (scope / "build-plan.json").write_text(json.dumps(plan))
            with (patch("cad_model_pages.build.git_head", return_value="b" * 40),
                  patch("cad_model_pages.build.build_checkout_commit", return_value="c" * 40),
                  patch("cad_model_pages.build.require_clean_input"),
                  patch("cad_model_pages.build._build_inputs", return_value=["build-plan.json"]),
                  patch("cad_model_pages.build.build_manifest"),
                  patch("cad_model_pages.build._hugo_config", return_value=root / "config"),
                  patch("cad_model_pages.build.subprocess.run", return_value=SimpleNamespace(
                      stdout="github.com/imfing/hextra@v0.13.0")) as hugo,
                  patch("cad_model_pages.build.verify") as verify):
                dest.mkdir()
                # Hugo creates the output directory, including in the real CLI.
                def render(*args, **kwargs):
                    dest.mkdir(exist_ok=True)
                    return SimpleNamespace(stdout="github.com/imfing/hextra@v0.13.0")
                hugo.side_effect = render
                build(source_root=source, build_scope=scope, destination=dest,
                      base_url="https://example.test/dev/", source_ref="dev")
                env = hugo.call_args.kwargs["env"]
                self.assertEqual(env["HUGO_PARAMS_SOURCEREF"], "b" * 40)
                self.assertEqual(env["HUGO_PARAMS_BUILDREF"], "c" * 40)
                self.assertEqual(verify.call_args.kwargs["build_scope"], scope)
                self.assertEqual(verify.call_args.kwargs["build_ref"], "c" * 40)
                evidence = json.loads((dest / "pages-build.json").read_text())
                self.assertEqual(evidence["source_commit"], "b" * 40)
                self.assertEqual(evidence["renderer_commit"], "b" * 40)
                self.assertEqual(evidence["plan_source_sha"], "a" * 40)
                self.assertEqual(evidence["build_commit"], "c" * 40)
                self.assertEqual(evidence["namespace"], "dev")

    def test_exp_build_requires_matching_source_before_staging_or_rendering(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            scope = root / "exp"
            scope.mkdir()
            destination = root / "generated"
            destination.mkdir()
            (destination / "keep").touch()
            plan = {"schema": 1, "namespace": "exp", "source_ref": "exp",
                    "source_sha": "a" * 40, "models": [{"id": "box"}]}
            path = scope / "build-plan.json"
            with (patch("cad_model_pages.build.git_head", return_value="a" * 40),
                  patch("cad_model_pages.build._build_inputs") as stage,
                  patch("cad_model_pages.build.subprocess.run") as render):
                for changes, ref in (({"source_sha": "b" * 40}, "exp"),
                                     ({"source_ref": "dev"}, "exp"),
                                     ({}, "main"),
                                     ({"namespace": "main"}, "exp"),
                                     ({"publication_previews": False}, "exp")):
                    path.write_text(json.dumps({**plan, **changes}))
                    with self.subTest(changes=changes, ref=ref), self.assertRaises(PagesVerificationError):
                        build(source_root=root, build_scope=scope, destination=destination,
                              base_url="https://example.test/exp/", source_ref=ref)
                    stage.assert_not_called()
                    render.assert_not_called()
                    self.assertTrue((destination / "keep").exists())

    def test_hugo_mounts_exact_inputs_without_copying_model_or_native_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            renderer, source, scope, temporary = (root / n for n in ("renderer", "source", "dev", "temp"))
            config = renderer / "site/config/_default"
            config.mkdir(parents=True)
            module = config / "module.toml"
            module.write_text('[[mounts]]\nsource = "../models"\ntarget = "assets/cad-source"\n'
                              'files = ["**/model.yml"]\n')
            (config / "hugo.toml").write_text('title = "Catalog"')
            (source / "models").mkdir(parents=True)
            subprocess.run(["git", "init"], cwd=source, check=True, capture_output=True)
            subprocess.run(["git", "-c", "user.name=Test", "-c", "user.email=test@example.invalid",
                            "commit", "--allow-empty", "-m", "historical source"],
                           cwd=source, check=True, capture_output=True)
            model = scope / "models/box"
            model.mkdir(parents=True)
            (scope / "build-plan.json").write_text("{}")
            (model / "solidcraft.json").write_text("{}")
            (model / "model.sc").write_text("native")
            temporary.mkdir()
            plan = {"models": [{"id": "box", "commands": "models/box/solidcraft.json"}]}
            paths = _build_inputs(scope, plan)
            result = _hugo_config(temporary=temporary, site_root=renderer / "site",
                                  source_root=source, build_scope=scope, paths=paths,
                                  manifest={"roots": {}})
            mounts = {m["target"]: m for m in json.loads(
                (result / "_default/module.json").read_text())["mounts"]}
            self.assertEqual(mounts["assets/build"], {"source": str(scope),
                "target": "assets/build", "files": ["build-plan.json", "models/box/solidcraft.json"]})
            self.assertEqual(mounts["assets/cad-source"]["source"], str(source / "models"))
            self.assertEqual(mounts["assets/cad-source"]["files"], ["**/model.yml"])
            self.assertTrue(module.is_file())
            self.assertFalse((source / "site").exists())
            self.assertFalse(list(temporary.rglob("model.sc")))
            self.assertTrue((model / "model.sc").is_file())
            self.assertEqual(json.loads((temporary / "history/model_history.json").read_text()), {"roots": {}})
            self.assertEqual(json.loads((temporary / "history/license_policy.json").read_text()), {})

    def test_separate_renderer_revision_is_recorded(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source, renderer, scope, dest = (root / n for n in ("source", "renderer", "main", "pages"))
            (renderer / "site").mkdir(parents=True)
            scope.mkdir()
            plan = {"schema": 1, "namespace": "main", "source_sha": "a" * 40,
                    "models": [{"id": "box"}]}
            (scope / "build-plan.json").write_text(json.dumps(plan))
            with (patch("cad_model_pages.build.git_head", side_effect=["a" * 40, "b" * 40]),
                  patch("cad_model_pages.build.build_checkout_commit", return_value=None),
                  patch("cad_model_pages.build.require_clean_input"),
                  patch("cad_model_pages.build._build_inputs", return_value=["build-plan.json"]),
                  patch("cad_model_pages.build.build_manifest"),
                  patch("cad_model_pages.build._hugo_config", return_value=root / "config"),
                  patch("cad_model_pages.build.subprocess.run") as hugo,
                  patch("cad_model_pages.build.verify") as verify):
                def render(*args, **kwargs):
                    dest.mkdir(exist_ok=True)
                    return SimpleNamespace(stdout="github.com/imfing/hextra@v0.13.0")
                hugo.side_effect = render
                build(source_root=source, renderer_root=renderer, build_scope=scope,
                      destination=dest, base_url="https://example.test/", source_ref="a" * 40)
                evidence = json.loads((dest / "pages-build.json").read_text())
                self.assertEqual(evidence["source_commit"], "a" * 40)
                self.assertEqual(evidence["renderer_commit"], "b" * 40)
                self.assertEqual(hugo.call_args.kwargs["cwd"], renderer / "site")
                self.assertEqual(verify.call_args.kwargs["renderer_root"], renderer)

    def test_destination_cannot_replace_source_or_generated_checkout(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source, scope = root / "source", root / "generated/dev"
            (source / "site").mkdir(parents=True)
            scope.mkdir(parents=True)
            (scope / "build-plan.json").write_text(json.dumps({
                "schema": 1, "namespace": "dev", "models": [{"id": "box"}],
            }))
            with (patch("cad_model_pages.build.git_head", return_value="b" * 40),
                  patch("cad_model_pages.build.build_checkout_commit", return_value="c" * 40),
                  patch("cad_model_pages.build._build_inputs") as stage,
                  patch("cad_model_pages.build.subprocess.run") as render):
                for dest in (source / ".git", source / "modules",
                             source / "site", scope.parent / "main"):
                    dest.mkdir(parents=True, exist_ok=True)
                    (dest / "keep").touch()
                    with self.subTest(dest=dest), self.assertRaisesRegex(
                            PagesVerificationError, "overlaps"):
                        build(source_root=source, build_scope=scope, destination=dest,
                              base_url="https://example.test/dev/", source_ref="dev")
                    self.assertTrue((dest / "keep").exists())
                stage.assert_not_called()
                render.assert_not_called()

    def test_invalid_or_missing_command_paths_are_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            scope = Path(tmp)
            (scope / "build-plan.json").write_text("{}")
            for command in ("../outside.json", "models/other/solidcraft.json", "models/box/solidcraft.json"):
                with self.subTest(command=command), self.assertRaises(PagesVerificationError):
                    _build_inputs(scope, {"models": [{"id": "box", "commands": command}]})
            self.assertTrue((scope / "build-plan.json").is_file())


if __name__ == "__main__":
    unittest.main()
