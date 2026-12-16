from pathlib import Path
import json
import tempfile
import unittest

from cad_model_pages.verify import (
    PagesVerificationError, _verify_no_family_variant_cards, _extra_source_files, _metadata_for_variant, _source_metadata_by_id, read_build_plan, verify,
)


class PagesVerifyTests(unittest.TestCase):
    def test_family_variants_do_not_leak_into_top_level_catalogs(self):
        html = ('<a class=cad-model-card href=/dev/models/owners/assemblies/mft/>MFT</a>'
                '<a class=cad-model-card href=/dev/models/mounting-rail/>Generic rail</a>'
                '<a href=/dev/models/fence/>Ordinary link</a>')
        _verify_no_family_variant_cards(html, {"fence", "fence-stop"}, "components")
        leaked = html + '<a class="cad-model-card" href="/dev/models/fence-stop/">Stop</a>'
        with self.assertRaisesRegex(PagesVerificationError, "family child 'fence-stop'"):
            _verify_no_family_variant_cards(leaked, {"fence", "fence-stop"}, "components")

    def test_pages_plan_accepts_each_public_scope_but_not_qualification(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            path = root / "build-plan.json"
            base = {"schema": 1, "namespace": "exp", "models": [{"id": "box"}]}
            for namespace in ("main", "dev", "exp", "test"):
                plan = {**base, "namespace": namespace}
                path.write_text(json.dumps(plan))
                self.assertEqual(read_build_plan(root), plan)
            for changes in ({"namespace": "../dev"}, {"schema": 2}, {"models": []},
                            {"publication_previews": False},
                            {"models": [{"id": "box-check", "qualification_only": True}]}):
                path.write_text(json.dumps({**base, **changes}))
                with self.subTest(changes=changes), self.assertRaises(PagesVerificationError):
                    read_build_plan(root)

    def test_qualification_only_sources_do_not_become_catalog_ids(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            model = repo / "models" / "box"
            model.mkdir(parents=True)
            (model / "model.yml").write_text("title: Box\n", encoding="utf-8")
            (model / "ci.yml").write_text(
                "schema: 1\nid: box\nbuilder: forge\n"
                "source: cbpf/model.py\nqualifications:\n"
                "  - id: box-marked-check\n    source: cbpf/marked.py\n",
                encoding="utf-8")
            self.assertEqual(set(_source_metadata_by_id(repo)), {"box"})

    def test_verifies_durable_build_links_without_page_copies(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            repo = root / "repo"
            site = root / "site"
            build = root / "dev"
            model = repo / "models" / "component-a"
            page = site / "models" / "variant-a"
            model.mkdir(parents=True)
            page.mkdir(parents=True)
            build.mkdir(parents=True)
            config = repo / "site/config/_default"
            config.mkdir(parents=True)
            (config / "hugo.toml").write_text(
                '[params]\ncadSourceRepository = "example/cad"\n',
                encoding="utf-8",
            )
            catalog = repo / "site/data/cad"
            catalog.mkdir(parents=True)
            (catalog / "catalog.yml").write_text(
                """sections:
  - id: basic
    title: Basic
  - id: components
    title: Components
  - id: subassemblies
    title: Sub Assemblies
  - id: assemblies
    title: Assemblies
groups:
  - id: display
    title: Display
  - id: mft
    title: MFT
""",
                encoding="utf-8",
            )

            (site / "index.html").write_text(
                "home · Recently updated models",
                encoding="utf-8",
            )
            (site / "models/index.html").write_text(
                "Basic · Components · Sub Assemblies · Assemblies",
                encoding="utf-8",
            )
            for category in ("basic", "components", "subassemblies", "assemblies"):
                category_page = site / "models" / category
                category_page.mkdir(parents=True)
                link = (
                    '<section class="cad-catalog-group" data-cad-group="mft">'
                    '<h2>MFT</h2><div class="cad-model-grid">'
                    '<a class="cad-model-card" data-cad-generation="passed" href="/models/variant-a/">Variant A</a>'
                    '</div></section>'
                    if category == "components"
                    else '<div class="cad-model-grid"></div>'
                )
                (category_page / "index.html").write_text(
                    f'<main class="cad-category-page">{link}</main>',
                    encoding="utf-8",
                )

            (model / "model.yml").write_text(
                "section: components\ngroup: mft\ntitle: Variant A\n"
                "parameters: 10 × 20 mm\nsource_files: [scpf/geometry.py]\naliases: [old-variant-a]\n",
                encoding="utf-8",
            )
            (model / "ci.yml").write_text(
                "schema: 1\nid: variant-a\nbuilder: forge\nsource: scpf/model.py\n",
                encoding="utf-8",
            )

            geometry = model / "scpf/geometry.py"
            geometry.parent.mkdir()
            geometry.write_text("class Geometry: pass\n", encoding="utf-8")

            native = {
                "png": "models/variant-a/model.png",
                "sc": "models/variant-a/model.sc",
                "step": "models/variant-a/model.step",
                "stl": "models/variant-a/model.stl",
            }
            commands = "models/variant-a/solidcraft.json"
            snapshot = "models/variant-a/top.png"
            plan = {
                "schema": 1,
                "namespace": "dev",
                "source_sha": "a" * 40,
                "solidcraft": {"version": "0.48.1"},
                "models": [
                    {
                        "id": "variant-a",
                        "built_source_sha": "a" * 40,
                        "root": "models/component-a",
                        "commands": commands,
                        "native": native,
                        "drawings": [
                            {
                                "name": "Variant A",
                                "drawing": "$drawing_1",
                                "sheet": "$drawing_1_sheet",
                                "orientation": "$drawing_1_orientation",
                                "path": "models/variant-a/drawings/Variant-A.pdf",
                                "preview": "models/variant-a/drawings/Variant-A.png",
                                "inspect": "models/variant-a/drawings/Variant-A.json",
                            }
                        ],
                        "snapshots": [{"name": "top.png", "path": snapshot}],
                    }
                ],
            }
            (build / "build-plan.json").write_text(
                json.dumps(plan),
                encoding="utf-8",
            )
            for path in native.values():
                target = build / path
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(b"x")
            snapshot_path = build / snapshot
            snapshot_path.parent.mkdir(parents=True, exist_ok=True)
            snapshot_path.write_bytes(b"x")
            command_path = build / commands
            command_path.write_text(
                json.dumps(
                    {
                        "commands": [{"command": "Part::Box"}],
                        "artifacts": {
                            "drawings": [
                                {
                                    "name": "Variant A",
                                    "drawing": "$drawing_1",
                                    "sheet": "$drawing_1_sheet",
                                    "orientation": "$drawing_1_orientation",
                                    "pdf": "drawings/Variant-A.pdf",
                                    "png": "drawings/Variant-A.png",
                                    "inspect": "drawings/Variant-A.json",
                                    "expected": {},
                                }
                            ]
                        },
                    }
                ),
                encoding="utf-8",
            )
            drawing = build / "models/variant-a/drawings/Variant-A.pdf"
            drawing.parent.mkdir(parents=True, exist_ok=True)
            drawing.write_bytes(b"%PDF-1.7\n")
            drawing.with_suffix(".png").write_bytes(b"\x89PNG\r\n\x1a\npreview")
            drawing.with_suffix(".json").write_text(
                json.dumps({"name": "Variant A"}),
                encoding="utf-8",
            )

            for name in ("cbpf-source.py", "model.yml", "ci.yml"):
                (page / name).write_text("source", encoding="utf-8")

            blob = "https://github.com/example/cad/blob/build/dev/"
            raw = "https://raw.githubusercontent.com/example/cad/build/dev/"
            (page / "index.html").write_text(
                "Variant A · 10 × 20 mm · Built in SolidCraft 0.48.1 · "
                '<code>dev</code> · <div data-cad-source-file="scpf/geometry.py"></div> · '
                f"{blob}{commands} · "
                f"{raw}{native['png']} · "
                f"{blob}{native['sc']} · "
                f"{blob}{native['step']} · "
                f"{blob}{native['stl']} · "
                f"{blob}models/variant-a/drawings/Variant-A.pdf · "
                f"{raw}models/variant-a/drawings/Variant-A.pdf · "
                f"{raw}models/variant-a/drawings/Variant-A.png",
                encoding="utf-8",
            )

            alias = site / "models" / "old-variant-a" / "index.html"
            with self.assertRaisesRegex(PagesVerificationError, "missing file"):
                verify(repo=repo, site=site, build_scope=build)
            alias.parent.mkdir()
            alias.write_text(
                '<meta http-equiv=refresh content="0; url=https://example.test/test/models/wrong/">',
                encoding="utf-8",
            )
            with self.assertRaisesRegex(PagesVerificationError, "expected redirect"):
                verify(repo=repo, site=site, build_scope=build)
            alias.write_text(
                '<meta http-equiv=refresh content="0; url=https://example.test/test/models/variant-a/">',
                encoding="utf-8",
            )
            verify(repo=repo, site=site, build_scope=build)

            # The batch runtime must not be shown as the runtime of inherited geometry.
            row = plan["models"][0]
            detail = page / "index.html"
            original_html = detail.read_text()
            row["built_source_sha"] = "b" * 40
            row["built_toolchain"] = {"forge": {"version": "old"},
                                      "solidcraft": {"version": "0.47.0"}}
            (build / "build-plan.json").write_text(json.dumps(plan))
            with self.assertRaisesRegex(PagesVerificationError, "Built in SolidCraft 0.47.0"):
                verify(repo=repo, site=site, build_scope=build)
            detail.write_text(original_html.replace("Built in SolidCraft 0.48.1", "Built in SolidCraft 0.47.0"))
            verify(repo=repo, site=site, build_scope=build)
            row.pop("built_toolchain")
            (build / "build-plan.json").write_text(json.dumps(plan))
            detail.write_text(original_html.replace("Built in SolidCraft 0.48.1", "Build runtime not recorded"))
            verify(repo=repo, site=site, build_scope=build)
            row["built_source_sha"] = plan["source_sha"]
            (build / "build-plan.json").write_text(json.dumps(plan))
            detail.write_text(original_html)

            # CBPF exports an observed drawing, not a replayable $variable.
            record = plan["models"][0]["drawings"][0]
            for key in ("drawing", "sheet", "orientation"):
                record.pop(key)
            record["origin"] = "cbpf-native"
            (build / "build-plan.json").write_text(json.dumps(plan), encoding="utf-8")
            inspection = drawing.with_suffix(".json")
            inspection.write_text(json.dumps({"name": "Variant A", "sheets": [{"name": "Sheet 1"}]}),
                                  encoding="utf-8")
            verify(repo=repo, site=site, build_scope=build)
            inspection.write_text("{}", encoding="utf-8")
            with self.assertRaisesRegex(PagesVerificationError, "no sheets"):
                verify(repo=repo, site=site, build_scope=build)
            inspection.write_text(json.dumps({"sheets": [{"name": "Sheet 1"}]}),
                                  encoding="utf-8")

            detail = page / "index.html"
            full_html = detail.read_text(encoding="utf-8")
            detail.write_text(
                full_html.replace('data-cad-source-file="scpf/geometry.py"', ""),
                encoding="utf-8",
            )
            with self.assertRaisesRegex(
                PagesVerificationError, "missing rendered supplementary source file"
            ):
                verify(repo=repo, site=site, build_scope=build)
            detail.write_text(full_html, encoding="utf-8")

            component_index = site / "models" / "components" / "index.html"
            grouped_html = component_index.read_text(encoding="utf-8")
            component_index.write_text(
                grouped_html.replace(' data-cad-group="mft"', ""),
                encoding="utf-8",
            )
            with self.assertRaisesRegex(
                PagesVerificationError,
                "missing structural group",
            ):
                verify(repo=repo, site=site, build_scope=build)
            component_index.write_text(grouped_html, encoding="utf-8")

            (page / "model.stl").write_bytes(b"duplicate")
            with self.assertRaisesRegex(
                PagesVerificationError,
                "generated artifact duplicated in Pages",
            ):
                verify(repo=repo, site=site, build_scope=build)


            # TEST pages preserve the current model even when verification fails.
            (page / "model.stl").unlink()
            plan["namespace"] = "test"
            row["review"] = {
                "source_sha": plan["source_sha"], "preview": "current",
                "build_status": "passed", "verification_status": "failed",
            }
            test_html = full_html.replace("/dev/", "/test/").replace("<code>dev</code>", "<code>test</code>")
            status_html = "TEST review · Build: passed · Verification: failed"
            (build / "build-plan.json").write_text(json.dumps(plan))
            detail.write_text(test_html)
            with self.assertRaisesRegex(PagesVerificationError, "missing TEST review status"):
                verify(repo=repo, site=site, build_scope=build)
            detail.write_text(test_html + status_html)
            verify(repo=repo, site=site, build_scope=build)

            # Ordered reviews link to the exact run attempt, not a mutable latest run.
            plan["review_run"] = {"id": 123456789, "number": 42, "attempt": 2}
            (build / "build-plan.json").write_text(json.dumps(plan))
            with self.assertRaisesRegex(PagesVerificationError, "missing exact TEST CI run link"):
                verify(repo=repo, site=site, build_scope=build)
            review_link = '<a href="https://github.com/example/cad/actions/runs/123456789/attempts/2">CI run 42 · attempt 2</a>'
            detail.write_text(test_html + status_html + review_link)
            verify(repo=repo, site=site, build_scope=build)
            detail.write_text(test_html + status_html + review_link.replace('"', ''))
            verify(repo=repo, site=site, build_scope=build)
            detail.write_text(test_html + status_html + review_link.replace("/attempts/2", "/attempts/1"))
            with self.assertRaisesRegex(PagesVerificationError, "missing exact TEST CI run link"):
                verify(repo=repo, site=site, build_scope=build)

            # A failed build may show an earlier preview, never as current output.
            row["built_source_sha"] = "b" * 40
            row["built_toolchain"] = {"forge": {"version": "old"},
                                      "solidcraft": {"version": "0.48.1"}}
            row["review"].update(preview="stale", build_status="failed",
                                 verification_status="not_run")
            (build / "build-plan.json").write_text(json.dumps(plan))
            component_index.write_text(grouped_html.replace('data-cad-generation="passed"', 'data-cad-generation="failed"'), encoding="utf-8")
            stale_html = test_html + "TEST review · Build: failed · Verification: not_run" + review_link
            detail.write_text(stale_html)
            with self.assertRaisesRegex(PagesVerificationError, "stale preview has no provenance"):
                verify(repo=repo, site=site, build_scope=build)
            detail.write_text(stale_html + " · Preview from an earlier source")
            verify(repo=repo, site=site, build_scope=build)

            # A first failed build must not claim any generated artifacts.
            row.update(commands=None, built_source_sha=None, built_toolchain=None,
                       native={key: None for key in native}, drawings=[], snapshots=[])
            row["review"]["preview"] = "unavailable"
            (build / "build-plan.json").write_text(json.dumps(plan))
            unavailable = ('Variant A · 10 × 20 mm · Build runtime not recorded · '
                           '<code>test</code> · <div data-cad-source-file="scpf/geometry.py"></div> · '
                           'TEST review · Build: failed · Verification: not_run · '
                           'No durable model preview is available.')
            detail.write_text(unavailable + review_link)
            verify(repo=repo, site=site, build_scope=build)
            row["native"]["png"] = native["png"]
            (build / "build-plan.json").write_text(json.dumps(plan))
            with self.assertRaisesRegex(PagesVerificationError, "unavailable preview claims artifacts"):
                verify(repo=repo, site=site, build_scope=build)


    def test_variant_presentation_has_its_own_required_parameters(self):
        # Explicit variant presentation takes precedence over owner defaults.
        root = {
            "parameters": "owner-only dimensions",
            "variants": {"basic": {"title": "Basic", "parameters": "Fixed envelope"}},
        }
        selected = _metadata_for_variant(root, "basic", Path("model.yml"))
        self.assertEqual(selected["parameters"], "Fixed envelope")
        self.assertEqual(selected["title"], "Basic")

    def test_variant_presentation_inherits_only_missing_owner_fields(self):
        root = {
            "title": "Shared title",
            "tagline": "Shared tagline",
            "description": "Shared description",
            "parameters": "Shared dimensions",
            "stages": ["Shared stage"],
            "aliases": ["owner-only"],
            "source_files": ["cbpf/shared.py"],
            "extra_views": {"items": []},
            "variants": {
                "inherited": {"title": "Variant title", "stages": []},
                "empty": {},
                "override": {"parameters": "", "description": None},
            },
        }
        selected = _metadata_for_variant(root, "inherited", Path("model.yml"))
        self.assertEqual(selected, {
            "title": "Variant title",
            "tagline": "Shared tagline",
            "description": "Shared description",
            "parameters": "Shared dimensions",
            "stages": [],
        })
        empty = _metadata_for_variant(root, "empty", Path("model.yml"))
        self.assertEqual(empty["title"], "Shared title")
        self.assertEqual(empty["stages"], ["Shared stage"])
        override = _metadata_for_variant(root, "override", Path("model.yml"))
        self.assertEqual(override["parameters"], "")
        self.assertIsNone(override["description"])
        self.assertNotIn("aliases", empty)
        self.assertNotIn("source_files", empty)
        self.assertNotIn("extra_views", empty)
        with self.assertRaises(PagesVerificationError):
            _metadata_for_variant(root, "missing", Path("model.yml"))
        self.assertEqual(root["variants"]["inherited"],
                         {"title": "Variant title", "stages": []})

    def test_extra_sources_combine_shared_and_variant_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            model = root / "model.yml"
            (root / "ci.yml").write_text(
                "variants:\n  - id: sharp\n    source: cbpf/sharp.py\n",
                encoding="utf-8",
            )
            (root / "cbpf").mkdir()
            for name in ("geometry.py", "helpers.py"):
                (root / "cbpf" / name).write_text("# source\n", encoding="utf-8")
            shared = {"source_files": ["cbpf/geometry.py", "cbpf/sharp.py"]}
            variant = {"source_files": ["cbpf/geometry.py", "cbpf/helpers.py"]}
            self.assertEqual(
                _extra_source_files(model, shared, variant, "sharp"),
                ("cbpf/geometry.py", "cbpf/helpers.py"),
            )
            for invalid in ("../outside.py", "/absolute.py", "missing.py", 42):
                with self.subTest(invalid=invalid), self.assertRaises(
                    PagesVerificationError
                ):
                    _extra_source_files(model, {"source_files": [invalid]}, {}, "sharp")
            with self.assertRaisesRegex(PagesVerificationError, "must be a list"):
                _extra_source_files(model, {"source_files": "cbpf/geometry.py"}, {}, "sharp")

    def test_accepts_public_namespaces_and_pinned_build_links(self):
        for namespace in ("main", "dev", "exp", "test"):
            with self.subTest(namespace=namespace), tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp)
                repo = root / "repo"
                site = root / "site"
                build = root / namespace
                model = repo / "models" / "component-a"
                page = site / "models" / "variant-a"
                model.mkdir(parents=True)
                page.mkdir(parents=True)
                build.mkdir(parents=True)

                config = repo / "site/config/_default"
                config.mkdir(parents=True)
                (config / "hugo.toml").write_text(
                    '[params]\ncadSourceRepository = "example/cad"\n',
                    encoding="utf-8",
                )
                catalog = repo / "site/data/cad"
                catalog.mkdir(parents=True)
                (catalog / "catalog.yml").write_text(
                    """sections:
  - id: basic
    title: Basic
  - id: components
    title: Components
  - id: subassemblies
    title: Sub Assemblies
  - id: assemblies
    title: Assemblies
groups:
  - id: mft
    title: MFT
""",
                    encoding="utf-8",
                )

                (site / "index.html").write_text(
                    "home · Recently updated models",
                    encoding="utf-8",
                )
                (site / "models/index.html").write_text(
                    "Basic · Components · Sub Assemblies · Assemblies",
                    encoding="utf-8",
                )
                for category in ("basic", "components", "subassemblies", "assemblies"):
                    category_page = site / "models" / category
                    category_page.mkdir(parents=True)
                    link = (
                        '<section class="cad-catalog-group" data-cad-group="mft">'
                        '<h2>MFT</h2><div class="cad-model-grid">'
                        '<a class="cad-model-card" data-cad-generation="passed" href="/models/variant-a/">Variant A</a>'
                        '</div></section>'
                        if category == "components"
                        else '<div class="cad-model-grid"></div>'
                    )
                    (category_page / "index.html").write_text(
                        f'<main class="cad-category-page">{link}</main>',
                        encoding="utf-8",
                    )

                (model / "model.yml").write_text(
                    "section: components\ngroup: mft\ntitle: Variant A\nparameters: 10 mm\n",
                    encoding="utf-8",
                )
                (model / "ci.yml").write_text(
                    "schema: 1\nid: variant-a\nbuilder: forge\nsource: scpf/model.py\n",
                    encoding="utf-8",
                )

                native = {
                    "png": "models/variant-a/model.png",
                    "sc": "models/variant-a/model.sc",
                    "step": "models/variant-a/model.step",
                }
                commands = "models/variant-a/solidcraft.json"
                plan = {
                    "schema": 1,
                    "namespace": namespace,
                    "source_ref": "issue/review" if namespace == "test" else "main",
                    "source_sha": "a" * 40,
                    "solidcraft": {"version": "0.50.0"},
                    "models": [{
                        "id": "variant-a",
                        "built_source_sha": "a" * 40,
                        "root": "models/component-a",
                        "commands": commands,
                        "native": native,
                        "drawings": [],
                        "snapshots": [],
                    }],
                }
                (build / "build-plan.json").write_text(
                    json.dumps(plan),
                    encoding="utf-8",
                )
                for native_path in native.values():
                    target = build / native_path
                    target.parent.mkdir(parents=True, exist_ok=True)
                    target.write_bytes(b"x")
                (build / commands).write_text(
                    json.dumps({"commands": [{"command": "Part::Box"}]}),
                    encoding="utf-8",
                )
                for name in ("cbpf-source.py", "model.yml", "ci.yml"):
                    (page / name).write_text("source", encoding="utf-8")

                build_ref = "b" * 40
                source_commit = "c" * 40
                blob = f"https://github.com/example/cad/blob/{build_ref}/{namespace}/"
                raw = f"https://raw.githubusercontent.com/example/cad/{build_ref}/{namespace}/"
                (page / "index.html").write_text(
                    "Variant A · 10 mm · Built in SolidCraft 0.50.0 · "
                    f"<code>{namespace}</code> · <code>{build_ref}</code> · <code>{source_commit}</code> · "
                    f"https://github.com/example/cad/blob/{source_commit}/models/component-a/model.yml · "
                    f"{blob}{commands} · "
                    f"{raw}{native['png']} · "
                    f"{blob}{native['sc']} · "
                    f"{blob}{native['step']}",
                    encoding="utf-8",
                )

                verify(repo=repo, site=site, build_scope=build,
                       build_ref=build_ref, source_commit=source_commit)
                with self.assertRaisesRegex(PagesVerificationError, "displayed source"):
                    verify(repo=repo, site=site, build_scope=build,
                           build_ref=build_ref, source_commit="d" * 40)
                with self.assertRaisesRegex(PagesVerificationError, "build revision"):
                    verify(repo=repo, site=site, build_scope=build,
                           build_ref="d" * 40, source_commit=source_commit)


if __name__ == "__main__":
    unittest.main()
