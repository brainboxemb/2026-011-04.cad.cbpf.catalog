from pathlib import Path
import unittest

import yaml

from cad_model_pages.verify import (
    MODEL_MATURITIES, MODEL_STATUSES, PagesVerificationError,
    _extra_source_files, _metadata_for_variant,
)


ROOT = Path(__file__).resolve().parents[3]
SITE = ROOT / "site"


class SiteContractTests(unittest.TestCase):
    def test_site_mounts_source_metadata_and_stable_build_scope(self):
        mounts = (SITE / "config/_default/module.toml").read_text(
            encoding="utf-8"
        )
        self.assertIn('source = "../models"', mounts)
        self.assertIn('target = "assets/cad-source"', mounts)
        self.assertNotIn('prepared-build', mounts)
        self.assertNotIn('pages-input', mounts)

    def test_adapter_joins_model_ci_build_plan_and_catalog_without_model_names(self):
        adapter = (SITE / "content/models/_content.gotmpl").read_text(
            encoding="utf-8"
        )
        self.assertIn('resources.Match "cad-source/**/model.yml"', adapter)
        self.assertIn('resources.Get (printf "cad-source/%s/ci.yml"', adapter)
        self.assertIn('resources.Get "build/build-plan.json"', adapter)
        self.assertIn('index $ci "variants"', adapter)
        self.assertIn('if isset $ci "process"', adapter)
        self.assertIn('$process = index $ci "process"', adapter)
        self.assertIn('if not $process', adapter)
        self.assertIn('{{ continue }}', adapter)
        self.assertLess(
            adapter.index('if isset $ci "process"'),
            adapter.index('index $ci "variants"'),
        )
        self.assertIn('where $rows "id" $slug', adapter)
        self.assertIn("hugo.Data.cad.model_history", adapter)
        self.assertIn("hugo.Data.cad.catalog", adapter)
        self.assertIn('"dates" (dict "lastmod" $lastmod)', adapter)
        self.assertIn('"cadGroup" $group', adapter)
        self.assertIn('unknown catalog section', adapter)
        self.assertIn('unknown catalog group', adapter)
        self.assertNotIn('dict "source" (printf "build/models/', adapter)
        self.assertNotIn('kind "build"', adapter)
        self.assertNotIn("simple-box", adapter)
        self.assertNotIn("simple-mft", adapter)

    def test_shared_layout_supports_model_owned_context_and_extra_views(self):
        page = (SITE / "layouts/models/single.html").read_text(encoding="utf-8")
        self.assertIn('.Resources.Get "page.md"', page)
        self.assertIn('index $m "extra_views"', page)
        self.assertIn('eq $kind "url"', page)
        self.assertIn('eq $kind "asset"', page)
        self.assertNotIn('image_url', page)
        self.assertIn('.Resources.Get "cbpf-source.py"', page)
        self.assertIn('resources.Get (printf "build/%s" $commandsPath)', page)
        self.assertIn("raw.githubusercontent.com", page)
        self.assertIn("blob/%s/%s/", page)
        self.assertIn("site.Params.buildRef", page)
        self.assertIn("View STL on GitHub", page)
        self.assertIn('/actions/runs/{{ int (index . "id") }}/attempts/{{ int (index . "attempt") }}">Original CAD build and verification', page)
        self.assertIn("cad-drawings-panel", page)
        self.assertIn("Drawing sheet", page)
        self.assertIn("Download PDF", page)
        self.assertIn('index $build "drawings"', page)
        self.assertNotIn("simple-box", page)
        self.assertNotIn("simple-mft", page)

    def test_catalog_metadata_and_supplementary_sources(self):
        # Parked owners retain public presentation metadata for later activation.
        # Internal qualification cases never need public metadata.
        for ci_path in sorted((ROOT / "models").rglob("ci.yml")):
            ci = yaml.safe_load(ci_path.read_text(encoding="utf-8"))
            if not isinstance(ci, dict) or ci.get("kind") == "group":
                continue
            model_path = ci_path.with_name("model.yml")
            root = yaml.safe_load(model_path.read_text(encoding="utf-8"))
            self.assertIn(root.get("status"), MODEL_STATUSES)
            self.assertIn(root.get("maturity"), MODEL_MATURITIES)
            for entry in ci.get("variants", [{"id": ci["id"]}]):
                variant_id = entry["id"]
                with self.subTest(model=ci_path.parent.name, variant=variant_id):
                    variant = _metadata_for_variant(root, variant_id, model_path)
                    for key in ("title", "parameters"):
                        self.assertIsInstance(variant.get(key), str)
                        self.assertTrue(variant[key].strip(), f"missing {key}")
                    # Titles are engineering labels, not Python class identifiers.
                    self.assertNotRegex(variant["title"], r"[a-z][A-Z]")
                    _extra_source_files(model_path, root, variant, variant_id)

    def test_variant_presentation_adapter_preserves_explicit_values(self):
        adapter = (SITE / "content/models/_content.gotmpl").read_text(
            encoding="utf-8"
        )
        self.assertIn('slice "title" "tagline" "description" "parameters" "stages" "status" "maturity"', adapter)
        self.assertIn('not (isset $variantMeta $key)', adapter)
        self.assertIn('isset $rootMeta $key', adapter)
        self.assertIn('merge (dict $key (index $rootMeta $key)) $meta', adapter)

    def test_classification_inheritance_and_override(self):
        path = Path("model.yml")
        root = {"status": "concept", "maturity": "low", "variants": {
            "standard": {}, "printed": {"status": "printed"},
            "refined": {"maturity": "high"},
        }}
        for variant, status, maturity in (
            ("standard", "concept", "low"), ("printed", "printed", "low"),
            ("refined", "concept", "high"),
        ):
            metadata = _metadata_for_variant(root, variant, path)
            self.assertEqual((metadata["status"], metadata["maturity"]), (status, maturity))

    def test_classification_rejects_invalid_values_and_allows_legacy_absence(self):
        path = Path("model.yml")
        for status in MODEL_STATUSES:
            for maturity in MODEL_MATURITIES:
                _metadata_for_variant({"status": status, "maturity": maturity}, "model", path)
        for root in (
            {"status": "built", "maturity": "low"},
            {"status": "concept", "maturity": "complete"},
            {"status": "concept"},
            {"status": "wip", "maturity": "low", "variants": {"model": {"status": None}}},
        ):
            with self.subTest(root=root), self.assertRaises(PagesVerificationError):
                _metadata_for_variant(root, "model", path)
        self.assertEqual(_metadata_for_variant({"title": "Legacy"}, "model", path),
                         {"title": "Legacy"})

    def test_classification_is_rendered_separately_from_build_state(self):
        partial = (SITE / "layouts/partials/cad/model-classification.html").read_text(
            encoding="utf-8"
        )
        self.assertIn("data-cad-model-status", partial)
        self.assertIn("data-cad-model-maturity", partial)
        for template in ("layouts/partials/cad/model-card.html", "layouts/models/single.html"):
            self.assertIn('partial "cad/model-classification.html"',
                          (SITE / template).read_text(encoding="utf-8"))

    def test_model_card_has_generation_dot_instead_of_badges(self):
        card = (SITE / "layouts/partials/cad/model-card.html").read_text(encoding="utf-8")
        self.assertIn("data-cad-generation", card)
        self.assertIn("cad-generation-dot", card)
        self.assertIn('aria-label="{{ $generationLabel }}"', card)
        self.assertIn('title="{{ $generationLabel }}"', card)
        self.assertNotIn("cad-card-state", card)
        self.assertIn('{{ if $isOwner }}<span class="cad-status cad-card-family"', card)
        self.assertIn(">Family</span>", card)
        self.assertNotIn("verification_status", card)
        self.assertIn('Params.cadVariant', card)

    def test_supplementary_sources_are_metadata_driven(self):
        adapter = (SITE / "content/models/_content.gotmpl").read_text(
            encoding="utf-8"
        )
        page = (SITE / "layouts/models/single.html").read_text(encoding="utf-8")
        self.assertIn('index $meta "source_files"', adapter)
        self.assertIn('"sourceFiles" $sourceFiles', adapter)
        self.assertIn('ne $file $sourcePath', adapter)
        self.assertIn('missing supplementary source file', adapter)
        self.assertIn('range $file := .Params.sourceFiles', page)
        self.assertIn('data-cad-source-file="{{ $file }}"', page)
        self.assertIn('"content" .Content "label" $file', page)

    def test_rich_text_links_are_visually_distinct(self):
        css = (SITE / "assets/css/custom.css").read_text(encoding="utf-8")
        self.assertIn(".cad-rich-text a {", css)
        self.assertIn("text-decoration: underline;", css)
        self.assertIn("text-underline-offset:", css)
        self.assertIn(".cad-rich-text a:hover", css)
        self.assertIn(".cad-rich-text a:focus-visible", css)

    def test_catalog_layout_uses_configured_sections_groups_and_navigation(self):
        home = (SITE / "layouts/home.html").read_text(encoding="utf-8")
        catalog = (SITE / "layouts/models/list.html").read_text(encoding="utf-8")
        category = (SITE / "layouts/models/single.html").read_text(encoding="utf-8")
        groups = (SITE / "layouts/partials/cad/model-groups.html").read_text(
            encoding="utf-8"
        )
        card = (SITE / "layouts/partials/cad/model-card.html").read_text(
            encoding="utf-8"
        )
        menu = (SITE / "config/_default/menus.en.toml").read_text(
            encoding="utf-8"
        )
        taxonomy = (SITE / "data/cad/catalog.yml").read_text(encoding="utf-8")

        self.assertIn("Recently updated models", home)
        self.assertIn("ByLastmod.Reverse", home)
        self.assertIn("showUpdated", home)
        self.assertIn("hugo.Data.cad.catalog", catalog)
        self.assertIn('partial "cad/model-groups.html"', catalog)
        self.assertIn('partial "cad/model-groups.html"', category)
        self.assertIn("hugo.Data.cad.catalog", groups)
        self.assertIn("Params.cadGroup", groups)
        self.assertIn("cad-catalog-group", groups)
        self.assertIn("data-cad-group", groups)
        self.assertIn("hugo.Data.cad.catalog", card)
        self.assertIn("cadGroup", card)

        for section in ("basic", "components", "subassemblies", "assemblies"):
            self.assertIn(f"id: {section}", taxonomy)
        for group in ("display", "mft"):
            self.assertIn(f"id: {group}", taxonomy)
        for name in (
            "Models",
            "Basic",
            "Components",
            "Sub Assemblies",
            "Assemblies",
        ):
            self.assertIn(f'name = "{name}"', menu)
        self.assertNotIn('name = "Advanced"', menu)
        self.assertIn("Updated {{ $page.Lastmod.Format", card)

    def test_owner_first_variant_navigation_preserves_catalog_taxonomy(self):
        adapter = (SITE / "content/models/_content.gotmpl").read_text(
            encoding="utf-8"
        )
        catalog = (SITE / "layouts/models/list.html").read_text(
            encoding="utf-8"
        )
        category = (SITE / "layouts/models/single.html").read_text(
            encoding="utf-8"
        )
        home = (SITE / "layouts/home.html").read_text(encoding="utf-8")
        groups = (SITE / "layouts/partials/cad/model-groups.html").read_text(
            encoding="utf-8"
        )
        card = (SITE / "layouts/partials/cad/model-card.html").read_text(
            encoding="utf-8"
        )

        self.assertIn('"cadOwnerIndex" true', adapter)
        self.assertIn('"catalogEntry" true', adapter)
        self.assertIn('"catalogEntry" (not $hasOwnerPage)', adapter)
        self.assertIn('"ownerVariantIds" $variantIds', adapter)
        self.assertIn('index $rootMeta "variant_groups"', adapter)
        self.assertIn('printf "owners/%s" $modelRoot', adapter)
        self.assertIn('"cadOwnerPath" $ownerPath', adapter)
        self.assertIn('"cadOwnerTitle" $ownerTitle', adapter)
        self.assertIn('"cadVariant" true', adapter)
        self.assertIn('"cadGroup" $group', adapter)

        self.assertIn('"Params.catalogEntry" true', catalog)
        self.assertIn('"Params.catalogEntry" true', home)
        self.assertIn(".Params.cadOwnerIndex", category)
        self.assertIn(".Params.ownerVariantIds", category)
        self.assertIn(".Params.variantGroups", category)
        self.assertIn(".Params.cadOwnerPath", category)
        self.assertIn("Other variants", category)
        self.assertIn("Physical owner", category)
        self.assertIn('"Params.cadPriority"', groups)
        self.assertIn("$page.Params.cadOwnerIndex", card)
        self.assertIn("$page.Params.ownerVariantIds", card)

        for shared in (adapter, catalog, category, home, groups, card):
            self.assertNotIn("hub75", shared.lower())

    def test_explicit_target_review_keeps_owner_and_filters_variant_groups(self):
        adapter = (SITE / "content/models/_content.gotmpl").read_text(
            encoding="utf-8"
        )
        self.assertIn('if isset $plan "selected_targets"', adapter)
        self.assertIn('$entries = $selectedEntries', adapter)
        self.assertIn('else if ne (len $selectedEntries) (len $entries)', adapter)
        self.assertLess(adapter.index('$hasOwnerPage := gt (len $entries) 1'),
                        adapter.index('$entries = $selectedEntries'))
        self.assertIn('in $allVariantIds $groupVariant', adapter)
        self.assertIn('intersect $groupVariants $variantIds', adapter)
        self.assertIn('"variantGroups" $visibleGroups', adapter)

    def test_pages_verifier_understands_owner_first_variant_catalogs(self):
        verify_source = (
            ROOT / "modules/pages/src/cad_model_pages/verify.py"
        ).read_text(encoding="utf-8")
        self.assertIn("source_ids_by_path", verify_source)
        self.assertIn('f"/models/owners/{owner_rel.as_posix()}/"', verify_source)
        self.assertIn("expected_catalog_href = owner_href", verify_source)
        self.assertIn("missing variant link for", verify_source)
        self.assertIn("missing physical-owner back link", verify_source)

    def test_model_page_exposes_source_and_qualification_evidence(self):
        adapter = (SITE / "content/models/_content.gotmpl").read_text(
            encoding="utf-8"
        )
        page = (SITE / "layouts/models/single.html").read_text(
            encoding="utf-8"
        )
        self.assertIn('index $plan "source_ref"', adapter)
        self.assertIn('index $plan "source_sha"', adapter)
        self.assertIn('index $plan "namespace"', adapter)
        self.assertIn("Source branch", page)
        self.assertIn("Source SHA", page)
        self.assertIn("Displayed source", page)
        self.assertIn("Build revision", page)
        self.assertIn("CBPF baseline", page)
        self.assertIn("CBPF snapshot", page)
        self.assertIn("TEST review", page)
        self.assertIn("Preview from an earlier source", page)
        self.assertIn("Reused CAD preview: only presentation changed.", page)
        self.assertIn("Original CAD build and verification", page)
        self.assertIn("No model preview has been generated", page)
        self.assertIn('index $forge "qualification_ref"', page)

    def test_pages_build_passes_durable_scope_to_hugo(self):
        build = (ROOT / "modules/pages/src/cad_model_pages/build.py").read_text(
            encoding="utf-8"
        )
        self.assertIn('env["HUGO_PARAMS_BUILDSCOPE"] = build_namespace', build)
        self.assertIn("_build_inputs(build_scope, plan)", build)
        self.assertIn('{"source": str(build_scope), "target": "assets/build", "files": paths}', build)
        self.assertIn("build_scope=build_scope,", build)
        self.assertIn(
            'env["HUGO_PARAMS_CADSOURCEREPOSITORY"] = source_repository',
            build,
        )
        verify = (ROOT / "modules/pages/src/cad_model_pages/verify.py").read_text(
            encoding="utf-8"
        )
        self.assertIn(
            "source_repository or _repository_name(renderer_root)",
            verify,
        )

    @unittest.skipUnless((ROOT / ".github/workflows/pages.yml").exists(), "Production Pages workflow is absent on EXP")
    def test_pages_workflow_renders_only_its_own_scope(self):
        workflow = (ROOT / ".github/workflows/pages.yml").read_text(encoding="utf-8")
        jobs = yaml.safe_load(workflow)["jobs"]
        steps = jobs["render"]["steps"]
        checkouts = [s for s in steps if s.get("uses") == "actions/checkout@v7"]
        self.assertEqual(len(checkouts), 2)
        self.assertEqual(checkouts[0]["with"]["ref"], "${{ github.sha }}")
        self.assertEqual(checkouts[0]["with"]["fetch-depth"], 1)
        self.assertFalse(checkouts[0]["with"]["fetch-tags"])
        self.assertFalse(checkouts[0]["with"]["persist-credentials"])
        self.assertEqual(checkouts[1]["with"]["path"], "build/generated")
        self.assertEqual(checkouts[1]["with"]["ref"], "build")
        self.assertEqual(checkouts[1]["with"]["sparse-checkout"], "${{ github.ref_name }}")
        commands = [s.get("run", "") for s in steps]
        render = [run for run in commands if "cad_model_pages.scope_render" in run]
        self.assertEqual(len(render), 1)
        self.assertIn("--build-root build/generated", render[0])
        self.assertIn("--destination build/pages/package", render[0])
        self.assertIn('--scope "$GITHUB_REF_NAME"', render[0])
        self.assertIn('--renderer "$GITHUB_SHA"', render[0])
        self.assertIn('--source-repository "${{ github.repository }}"', render[0])
        self.assertNotIn("cad_model_pages.publish", workflow)
        self.assertNotIn("contents: write", workflow)
        self.assertNotIn("python - <<", workflow)

    @unittest.skipUnless((ROOT / ".github/workflows/pages.yml").exists(), "Production Pages workflow is absent on EXP")
    def test_pages_pr_verifies_matching_durable_scope(self):
        workflow = (ROOT / ".github/workflows/pages.yml").read_text(
            encoding="utf-8"
        )
        self.assertNotIn('"${{ github.base_ref }}" = "exp"', workflow)
        self.assertNotIn("prepared-build/exp/build-plan.json", workflow)
        self.assertIn("cad_model_ci.workflow pages-route", workflow)
        checkout = next(s["with"] for s in yaml.safe_load(workflow)["jobs"]["verify"]["steps"]
                        if s.get("uses") == "actions/checkout@v7")
        self.assertEqual(checkout["fetch-depth"], 1)
        self.assertFalse(checkout["fetch-tags"])
        self.assertIn(' --scope "${{ steps.candidate.outputs.scope }}"', 
                      next(s["run"] for s in yaml.safe_load(workflow)["jobs"]["verify"]["steps"]
                           if s.get("name") == "Verify matching durable scope"))
        self.assertIn("--destination build/pages/preview", workflow)
        self.assertIn("PYTHONPATH: modules/ci/src:modules/build/src", workflow)
        self.assertIn("ref: ${{ github.event.pull_request.head.sha }}", workflow)
        self.assertEqual(yaml.safe_load(workflow)["permissions"], {"contents": "read"})
        self.assertNotIn("cad_model_pages.publish",
                         str(yaml.safe_load(workflow)["jobs"]["verify"]["steps"]))
        self.assertNotIn('"models/**/model.yml"', workflow)
        self.assertNotIn('"models/**/page.md"', workflow)

    @unittest.skipUnless((ROOT / ".github/workflows/pages.yml").exists(), "Production Pages workflow is absent on EXP")
    def test_rolling_candidate_uses_exact_published_pages_scope(self):
        workflow = (ROOT / ".github/workflows/pages.yml").read_text(
            encoding="utf-8"
        )
        self.assertIn("cad_model_ci.workflow pages-route", workflow)
        self.assertIn("PR_HEAD_REPO:", workflow)
        steps = {step.get("name"): step for step in yaml.safe_load(workflow)["jobs"]["verify"]["steps"]}
        self.assertEqual(steps["Record deferred rolling review"]["if"],
                         "steps.candidate.outputs.rolling == 'true'")
        self.assertEqual(steps["Render independent DEV candidate package"]["if"],
                         "steps.candidate.outputs.package == 'true'")
        self.assertEqual(steps["Verify matching durable scope"]["if"],
                         "steps.candidate.outputs.package != 'true' && steps.candidate.outputs.rolling != 'true'")
        self.assertIn("Requested TEST packages are rendered by the exact PR CI review job.", workflow)
        self.assertNotIn("steps.test.outputs.source_sha", workflow)

    @unittest.skipUnless((ROOT / ".github/workflows/pages.yml").exists(), "Production Pages workflow is absent on EXP")
    def test_one_read_only_pages_candidate_job_keeps_package_and_hugo_checks(self):
        workflow = yaml.safe_load((ROOT / ".github/workflows/pages.yml").read_text())
        self.assertFalse((ROOT / ".github/workflows/pages-independent-candidate.yml").exists())
        self.assertEqual(workflow["permissions"], {"contents": "read"})
        verify = workflow["jobs"]["verify"]
        self.assertEqual(verify["if"], "github.event_name == 'pull_request'")
        self.assertEqual(verify.get("permissions", workflow["permissions"]), {"contents": "read"})
        steps = {s.get("name"): s for s in verify["steps"]}
        checkouts = [s for s in verify["steps"] if s.get("uses") == "actions/checkout@v7"]
        self.assertEqual(len(checkouts), 2)
        self.assertEqual(checkouts[0]["with"]["ref"], "${{ github.event.pull_request.head.sha }}")
        self.assertEqual(checkouts[1]["with"]["sparse-checkout"], "${{ steps.candidate.outputs.scope }}")
        self.assertEqual(checkouts[1]["if"],
                         "steps.candidate.outputs.package == 'true' || steps.candidate.outputs.rolling != 'true'")
        for checkout in checkouts:
            self.assertFalse(checkout["with"]["persist-credentials"])
        for name in ("Test release navigation with Hugo", "Test model license presentation with Hugo"):
            self.assertIn(name, steps)
            self.assertNotIn("if", steps[name])
        package = steps["Render independent DEV candidate package"]
        preview = steps["Verify matching durable scope"]
        self.assertEqual(package["if"], "steps.candidate.outputs.package == 'true'")
        self.assertEqual(preview["if"],
                         "steps.candidate.outputs.package != 'true' && steps.candidate.outputs.rolling != 'true'")
        self.assertEqual(package["env"]["RENDERER"], "${{ github.event.pull_request.head.sha }}")
        self.assertIn("cad_model_pages.scope_render", package["run"])
        self.assertIn(' --scope "${{ steps.candidate.outputs.scope }}"', package["run"])
        self.assertIn(' --renderer "$RENDERER"', package["run"])
        self.assertIn("cad_model_pages.assemble", preview["run"])
        artifact = steps["Retain static candidate package"]
        self.assertEqual(artifact["if"], package["if"])
        self.assertTrue(artifact["with"]["include-hidden-files"])
        self.assertTrue(artifact["with"]["name"].startswith("independent-dev-candidate-"))
        self.assertNotIn("cad-pages-v1-", str(verify))
        self.assertNotIn("gh workflow run", str(verify))

    @unittest.skipUnless((ROOT / ".github/workflows/pages.yml").exists(), "Production Pages workflow is absent on EXP")
    def test_permanent_render_jobs_are_read_only(self):
        workflow = (ROOT / ".github/workflows/pages.yml").read_text(encoding="utf-8")
        self.assertIn("workflow_dispatch:", workflow)
        self.assertNotIn("workflow_run:", workflow)
        jobs = yaml.safe_load(workflow)["jobs"]
        self.assertEqual(jobs["render"]["name"], "pages-render")
        for branch in ("main", "dev", "exp"):
            self.assertIn(f"github.ref_name == '{branch}'", jobs["render"]["if"])
        self.assertEqual(jobs["verify"]["if"], "github.event_name == 'pull_request'")
        self.assertNotIn("permissions", jobs["render"])
        self.assertEqual(yaml.safe_load(workflow)["permissions"], {"contents": "read"})

    def test_permanent_delivery_notifier_has_no_contents_permission(self):
        workflow = yaml.safe_load((ROOT / ".github/workflows/pages.yml").read_text())
        notify = workflow["jobs"]["notify-publisher"]
        self.assertEqual(notify["needs"], "render")
        self.assertIn("github.event_name == 'workflow_dispatch'", notify["if"])
        self.assertEqual(notify["permissions"], {"actions": "write"})
        self.assertEqual(len(notify["steps"]), 1)
        command = notify["steps"][0]["run"]
        self.assertIn("gh workflow run pages-publish.yml", command)
        self.assertIn('--ref main', command)
        for arg in ('run="$GITHUB_RUN_ID"', 'attempt="$GITHUB_RUN_ATTEMPT"',
                    'renderer="$GITHUB_SHA"'):
            self.assertIn(arg, command)
        self.assertNotIn("uses", notify["steps"][0])

    @unittest.skipUnless((ROOT / ".github/workflows/pages-publish.yml").exists(), "Publisher absent on EXP")
    def test_only_trusted_publisher_can_write_pages(self):
        workflow = (ROOT / ".github/workflows/pages-publish.yml").read_text(encoding="utf-8")
        config = (ROOT / "ci.yml").read_text(encoding="utf-8")
        self.assertIn("pages_branch: gh-pages", config)
        jobs = yaml.safe_load(workflow)["jobs"]
        self.assertEqual(set(jobs), {"publish", "reconcile"})
        for job in jobs.values():
            self.assertIn("github.ref == 'refs/heads/main'", job["if"])
            self.assertEqual(job["permissions"]["contents"], "write")
            checkout = next(s for s in job["steps"] if s.get("uses") == "actions/checkout@v7")
            self.assertEqual(checkout["with"]["ref"], "${{ github.sha }}")
            self.assertFalse(checkout["with"]["persist-credentials"])
        self.assertIn("cad_model_pages.scope_publish", workflow)
        self.assertIn("--execute completed-run", workflow)
        self.assertIn("--wait-for-completion", workflow)
        self.assertIn("github.actor == 'github-actions[bot]'", jobs["publish"]["if"])
        self.assertIn("github.event.workflow_run.path == '.github/workflows/ci.yml'", jobs["publish"]["if"])
        self.assertIn("--execute reconcile-test", workflow)
        self.assertNotIn("cad_model_pages.assemble", workflow)
        self.assertNotIn("cad_model_pages.scope_render", workflow)
        self.assertNotIn("cad_model_build", workflow)
        self.assertNotIn("actions-hugo", workflow)
        self.assertNotIn("actions/deploy-pages", workflow)

    @unittest.skipIf((ROOT / ".github/workflows/pages.yml").exists(), "EXP only")
    def test_experiment_pages_render_without_publishing(self):
        workflow = yaml.safe_load((ROOT / ".github/workflows/ci.yml").read_text())
        self.assertEqual(workflow["permissions"], {"contents": "read"})
        self.assertEqual(set(workflow["jobs"]), {"verify"})
        steps = workflow["jobs"]["verify"]["steps"]
        render = next(step for step in steps if step.get("name") == "Verify local EXP Pages")
        self.assertIn("python -m cad_model_pages.build", render["run"])
        self.assertIn("--build-scope build/exp", render["run"])
        self.assertIn("--destination build/pages/exp", render["run"])
        self.assertIn("--source-ref", render["run"])
        self.assertFalse(any("cad_model_pages.publish" in step.get("run", "") for step in steps))

    def test_site_defaults_use_canonical_repository_name(self):
        config = (SITE / "config/_default/hugo.toml").read_text(
            encoding="utf-8"
        )
        self.assertIn(
            "brainboxemb/catalog.cad.cbpf",
            config,
        )
        self.assertIn(\'baseURL = "https://brainboxemb.github.io/catalog.cad.cbpf/"\', config)
        self.assertNotIn("2026-011-04.cad.cbpf.catalog", config)
        self.assertNotIn("2026-011-02.cad.solidcraft.NEW", config)
        self.assertIn('title = "CBPF / SolidCraft Catalog"', config)
        home = (SITE / "layouts/home.html").read_text(encoding="utf-8")
        self.assertIn("CBPF / SolidCraft Catalog", home)
        listing = (SITE / "layouts/models/list.html").read_text(encoding="utf-8")
        self.assertIn("{{ site.Title }}", listing)
        self.assertNotIn(">SolidCraft CAD<", listing)
        self.assertIn("brainboxemb/lib.py.cad.cbpf", home)
        self.assertNotIn("SCPF CAD models", home)

    def test_catalog_card_images_are_lazy_and_async_decoded(self):
        card = (SITE / "layouts/partials/cad/model-card.html").read_text(
            encoding="utf-8"
        )
        self.assertIn('loading="lazy"', card)
        self.assertIn('decoding="async"', card)

    def test_site_uses_accepted_hextra_version(self):
        go_mod = (SITE / "go.mod").read_text(encoding="utf-8")
        self.assertIn("github.com/imfing/hextra v0.13.0", go_mod)


if __name__ == "__main__":
    unittest.main()
