from pathlib import Path
import unittest


class WorkflowBoundaryTests(unittest.TestCase):
    def test_ci_workflow_runs_internal_modules_from_source(self):
        text = Path(".github/workflows/ci.yml").read_text(encoding="utf-8")
        self.assertIn("PYTHONPATH: modules/ci/src", text)
        self.assertIn("python -m cad_model_ci", text)
        self.assertNotIn("pip install -e modules/ci", text)
        self.assertNotIn("simple-box", text)
        self.assertNotIn("lib.py.solidcraft.forge", text)
        self.assertNotIn("python -m scpf", text)

    def test_stable_pages_activation_keeps_test_publication_frozen(self):
        import yaml
        jobs = yaml.safe_load(Path(".github/workflows/ci.yml").read_text())["jobs"]
        self.assertIn("false &&", jobs["publish-test"]["if"])
        dispatch = next(s for s in jobs["publish-test"]["steps"] if s.get("name") == "Dispatch Pages")
        self.assertEqual(dispatch["if"], "${{ false }}")
        dispatch = next(s for s in jobs["build"]["steps"] if s.get("name") == "Dispatch Pages")
        self.assertEqual(dispatch["if"], "success()")
        self.assertEqual(dispatch["run"], "python -m cad_model_ci.workflow dispatch-pages")
        self.assertIn("github.event_name != 'pull_request'", jobs["build"]["if"])
        self.assertIn("inputs.mode != 'qualification'", jobs["build"]["if"])
        for branch in ("main", "dev", "exp"):
            self.assertIn(f"github.ref_name == '{branch}'", jobs["build"]["if"])
        self.assertFalse(any(s.get("name") == "Dispatch Pages"
                             for s in jobs["qualification"]["steps"]))
        publish = next(s for s in jobs["build"]["steps"] if s.get("name") == "Publish build scope")
        self.assertEqual(publish["if"], "success()")
        self.assertFalse(any(s.get("name", "").startswith("Refuse stable promotion")
                             for s in jobs["verify"]["steps"]))
        pages = yaml.safe_load(Path(".github/workflows/pages.yml").read_text())
        self.assertEqual(pages["jobs"]["render"]["if"],
                         "github.event_name == 'workflow_dispatch' && github.ref_name == 'exp'")
        self.assertEqual(pages["jobs"]["render"]["name"], "pages-render")
        self.assertNotIn("permissions", pages["jobs"]["render"])
        self.assertEqual(pages["jobs"]["verify"]["if"], "github.event_name == 'pull_request'")
        self.assertEqual(pages["jobs"]["verify"].get("permissions", pages["permissions"]),
                         {"contents": "read"})

    def test_permanent_source_is_checked_before_work_and_dispatch(self):
        import yaml
        jobs = yaml.safe_load(Path(".github/workflows/ci.yml").read_text())["jobs"]
        steps = jobs["build"]["steps"]
        guard = next(s for s in steps if s.get("name") == "Require exact permanent source")
        run = next(s for s in steps if s.get("name") == "Run selected project items")
        self.assertLess(steps.index(guard), steps.index(run))
        self.assertEqual(guard["env"]["REQUESTED_SOURCE_SHA"], "${{ inputs.source_sha }}")
        self.assertIn("permanent-source", guard["run"])
        schedule = jobs["schedule-qualification"]["steps"]
        self.assertEqual(schedule[0]["env"]["SOURCE_SHA"], "${{ inputs.source_sha || github.sha }}")
        self.assertIn('test "$SOURCE_SHA" = "$GITHUB_SHA"', schedule[0]["run"])
        self.assertEqual(schedule[1]["env"]["SOURCE_SHA"], schedule[0]["env"]["SOURCE_SHA"])

    def test_pr_verify_is_read_only_and_publish_jobs_are_explicit(self):
        text = Path(".github/workflows/ci.yml").read_text(encoding="utf-8")
        self.assertIn("if: github.event_name == 'pull_request'", text)
        self.assertIn("contents: read", text)
        self.assertIn(
            "if: inputs.mode != 'qualification' && github.event_name != 'pull_request' && (github.ref_name == 'dev' || github.ref_name == 'main' || github.ref_name == 'exp')",
            text,
        )
        self.assertIn("publish-test:", text)
        self.assertIn("group: cad-test-output", text)
        self.assertIn("cad_model_ci.workflow test-output", text)
        self.assertNotIn("python - <<", text)
        self.assertIn("actions/upload-artifact@v7", text)
        self.assertIn("actions/download-artifact@v7", text)
        self.assertIn("--namespace test", text)
        self.assertIn("--full", text)
        self.assertIn("contents: write", text)
        self.assertIn("python -m cad_model_build.publish", text)
        self.assertIn("PYTHONPATH: modules/build/src", text)
        self.assertNotIn("cad_model_pages", text)
        self.assertNotIn("actions-hugo", text)
        self.assertNotIn("deploy-pages", text)

    def test_test_publication_is_separate_from_pr_execution(self):
        import yaml
        jobs = yaml.safe_load(Path(".github/workflows/ci.yml").read_text())["jobs"]
        job = jobs["publish-test"]
        self.assertIn("false &&", job["if"])
        self.assertIn("github.event_name == 'workflow_dispatch'", job["if"])
        self.assertIn("github.ref == 'refs/heads/main'", job["if"])
        self.assertIn("inputs.mode == 'publish-test'", job["if"])
        self.assertNotIn("needs", job)
        self.assertEqual(jobs["verify"]["permissions"], {"contents": "read", "actions": "read"})
        for name in ("build", "schedule-qualification"):
            self.assertIn("inputs.mode != 'publish-test'", jobs[name]["if"])
        steps = job["steps"]
        checkouts = [s["with"] for s in steps if s.get("uses") == "actions/checkout@v7"]
        self.assertEqual(checkouts[0]["ref"], "${{ github.sha }}")
        self.assertEqual(checkouts[1]["ref"], "${{ steps.review.outputs.source_sha }}")
        self.assertFalse(checkouts[1]["persist-credentials"])
        for name in ("Resolve approved TEST request", "Validate and stage the candidate",
                     "Publish rolling test scope"):
            self.assertEqual(next(s for s in steps if s.get("name") == name)["working-directory"],
                             "source-main")
        upload = next(s for s in jobs["verify"]["steps"]
                      if s.get("name") == "Upload rolling test candidate")
        self.assertEqual(upload["with"]["name"],
                         "cad-test-output-pr-${{ github.event.pull_request.number }}-${{ github.run_id }}-${{ github.run_attempt }}")
        download = next(s for s in steps if s.get("uses") == "actions/download-artifact@v7")
        self.assertEqual(download["with"]["artifact-ids"], "${{ steps.review.outputs.artifact_id }}")
        self.assertEqual(download["with"]["path"], "review-artifact")

    def test_pr_exact_head_checkout_does_not_fetch_unused_history(self):
        text = Path(".github/workflows/ci.yml").read_text(encoding="utf-8")
        verify, remainder = text.split("  publish-test:", 1)
        self.assertIn("ref: ${{ github.event.pull_request.head.sha }}", verify)
        self.assertIn("fetch-depth: 1", verify)
        self.assertNotIn("fetch-depth: 0", verify)
        self.assertNotIn("fetch-depth: 0", remainder)
        self.assertIn("cad_model_ci.workflow source-history", verify)

    def test_pages_are_dispatched_after_build_without_blocking_ci(self):
        ci = Path(".github/workflows/ci.yml").read_text(encoding="utf-8")
        pages = Path(".github/workflows/pages.yml").read_text(encoding="utf-8")
        self.assertIn("push:\n    branches: [dev, main, exp]", ci)
        self.assertIn(
            "if: inputs.mode != 'qualification' && github.event_name != 'pull_request' && (github.ref_name == 'dev' || github.ref_name == 'main' || github.ref_name == 'exp')",
            ci,
        )
        self.assertIn("actions: write", ci)
        self.assertIn("python -m cad_model_ci.workflow dispatch-pages", ci)
        self.assertIn("workflow_dispatch:", pages)
        self.assertNotIn("workflow_run:", pages)
        self.assertIn("peaceiris/actions-hugo@v3", pages)
        self.assertIn("python -m cad_model_pages.scope_render", pages)
        self.assertNotIn("contents: write", pages)
        self.assertNotIn("actions/deploy-pages", pages)
        self.assertNotIn("github-pages", pages)

    def test_qualification_has_independent_concurrency_and_no_publication(self):
        import yaml

        workflow = yaml.safe_load(Path(".github/workflows/ci.yml").read_text())
        jobs = workflow["jobs"]
        schedule = jobs["schedule-qualification"]
        qualify = jobs["qualification"]
        self.assertNotIn("needs", schedule)
        self.assertIn("github.ref_name == 'dev'", schedule["if"])
        self.assertNotIn("github.ref_name == 'exp'", schedule["if"])
        self.assertIn("github.ref_name == 'exp'", jobs["build"]["if"])
        self.assertIn("--ref dev", str(schedule["steps"]))
        self.assertIn("qualification_scope=impacted", str(schedule["steps"]))
        self.assertEqual(workflow[True]["workflow_dispatch"]["inputs"]
                         ["qualification_scope"]["default"], "full")
        self.assertNotIn("needs", qualify)
        self.assertIn("inputs.mode != 'qualification'", jobs["build"]["if"])
        self.assertEqual(qualify["if"], "inputs.mode == 'qualification'")
        self.assertNotIn("concurrency", workflow)
        self.assertNotIn("concurrency", schedule)
        for job in ("verify", "build"):
            self.assertEqual(jobs[job]["concurrency"]["group"], "ci-${{ github.ref }}-build")
            self.assertTrue(jobs[job]["concurrency"]["cancel-in-progress"])
        self.assertEqual(qualify["concurrency"]["group"],
                         "ci-dev-qualification-${{ inputs.source_sha }}")
        self.assertFalse(qualify["concurrency"]["cancel-in-progress"])
        self.assertEqual(qualify["permissions"]["contents"], "read")
        steps = str(qualify["steps"])
        self.assertIn("python -m cad_model_ci --qualification --qualification-scope", steps)
        self.assertIn("steps.source.outputs.qualification_paths", steps)
        self.assertIn("GH_TOKEN", steps)
        self.assertIn('test "$GITHUB_REF_NAME" = dev', steps)
        self.assertIn("cad_model_ci.workflow qualified-source", steps)
        self.assertIn("inputs.source_sha", workflow["run-name"])
        checkout = next(step for step in qualify["steps"] if step.get("uses") == "actions/checkout@v7")
        self.assertEqual(checkout["with"]["ref"], "${{ inputs.source_sha }}")
        self.assertEqual(checkout["with"]["fetch-depth"], 1)
        self.assertFalse(checkout["with"]["fetch-tags"])
        self.assertIn("cad_model_ci.workflow qualified-source", steps)
        self.assertNotIn("git merge-base", steps)
        self.assertIn("catalog-qualification-${{ inputs.source_sha }}", steps)
        retain = next(s for s in qualify["steps"]
                      if s.get("name") == "Retain complete independent qualification for promotion")
        self.assertIn("success()", retain["if"])
        self.assertIn("${{ github.run_attempt }}", retain["with"]["name"])
        self.assertEqual(retain["with"]["path"], "build/dev-qualification-evidence/")
        self.assertIn("cad_model_ci.workflow_evidence", steps)
        self.assertIn("--github-output", steps)
        self.assertNotIn("cad_model_build.publish", steps)
        self.assertNotIn("pages.yml", steps)

    def test_stable_receipt_requires_success_and_publication_retains_decision(self):
        import yaml
        jobs = yaml.safe_load(Path(".github/workflows/ci.yml").read_text())["jobs"]
        step = next(s for s in jobs["verify"]["steps"]
                    if s["name"] == "Retain successful stable promotion receipt")
        self.assertIn("github.base_ref == 'main'", step["if"])
        self.assertIn("github.head_ref == 'dev'", step["if"])
        self.assertNotIn("always()", step["if"])
        self.assertEqual(step["with"]["if-no-files-found"], "error")
        self.assertEqual(step["with"]["path"], "build/promotion-evidence/")
        candidate = next(s for s in jobs["verify"]["steps"]
                         if s.get("name") == "Retain complete full development candidate evidence")
        self.assertIn("success()", candidate["if"])
        self.assertIn("github.base_ref == 'dev'", candidate["if"])
        self.assertEqual(candidate["with"]["path"], "build/dev-candidate-evidence/")
        decision = next(s for s in jobs["build"]["steps"]
                        if s["name"] == "Retain stable publication verification decision")
        self.assertIn("github.ref_name == 'main'", decision["if"])
        self.assertIn("always()", decision["if"])
        self.assertEqual(decision["with"]["path"], "build/stable-publication-verification.json")
        publish = next(s for s in jobs["build"]["steps"] if s["name"] == "Publish build scope")
        self.assertIn("--permanent", publish["run"])

    def test_pr_retains_verification_evidence_even_after_failure(self):
        import yaml

        workflow = yaml.safe_load(Path(".github/workflows/ci.yml").read_text())
        steps = workflow["jobs"]["verify"]["steps"]
        step = next(s for s in steps if s["name"] == "Retain current PR verification evidence")
        self.assertIn("always()", step["if"])
        self.assertIn("steps.source.outputs.sha", step["with"]["name"])
        self.assertEqual(step["with"]["name"],
                         "cad-verification-${{ steps.source.outputs.sha }}-${{ github.run_id }}-${{ github.run_attempt }}")
        self.assertEqual(step["with"]["path"], "${{ steps.source.outputs.verification_paths }}")
        self.assertEqual(step["with"]["if-no-files-found"], "warn")

    def test_report_artifact_names_identify_exact_attempt(self):
        import yaml

        jobs = yaml.safe_load(Path(".github/workflows/ci.yml").read_text())["jobs"]
        for job in ("verify", "build"):
            step = next(s for s in jobs[job]["steps"]
                        if s.get("name") == "Upload current performance evidence")
            self.assertEqual(step["with"]["name"],
                             "cad-performance-${{ github.run_id }}-${{ github.run_attempt }}")
        step = next(s for s in jobs["qualification"]["steps"]
                    if s.get("name") == "Retain immutable qualification evidence")
        self.assertEqual(step["with"]["name"],
                         "catalog-qualification-${{ inputs.source_sha }}-${{ github.run_id }}-${{ github.run_attempt }}")

    def test_all_workflow_checkouts_declare_depth_ref_tags_and_credentials(self):
        import yaml
        for path in sorted(Path(".github/workflows").glob("*.yml")):
            jobs = yaml.safe_load(path.read_text())["jobs"]
            for job_name, job in jobs.items():
                for step in job.get("steps", []):
                    if not step.get("uses", "").startswith("actions/checkout@"):
                        continue
                    with self.subTest(workflow=path.name, job=job_name):
                        options = step["with"]
                        self.assertEqual(options["fetch-depth"], 1)
                        self.assertFalse(options["fetch-tags"])
                        self.assertIsInstance(options["persist-credentials"], bool)
                        self.assertTrue(options["ref"])
                        if options["ref"] in ("build", "gh-pages"):
                            self.assertTrue(options["sparse-checkout"])
                            self.assertFalse(options["persist-credentials"])
                        else:
                            self.assertNotIn(".ref }}", options["ref"])

    def test_workflow_actions_use_readable_release_tags(self):
        for path in Path(".github/workflows").glob("*.yml"):
            text = path.read_text(encoding="utf-8")
            self.assertNotRegex(text, r"uses: [^\s]+@[0-9a-f]{40}")

    def test_exp_release_requires_explicit_accepted_request_and_separate_write_job(self):
        import yaml
        jobs = yaml.safe_load(Path(".github/workflows/ci.yml").read_text())["jobs"]
        detect = next(step for step in jobs["build"]["steps"]
                      if step.get("name") == "Detect explicit EXP release request")
        self.assertIn("github.ref_name == 'exp'", detect["if"])
        self.assertIn("github.event_name == 'workflow_dispatch'", detect["if"])
        self.assertIn("inputs.source_sha == github.sha", detect["if"])
        self.assertIn("--detect", detect["run"])
        job = jobs["release-exp"]
        self.assertEqual(job["needs"], "build")
        for guard in ("needs.build.outputs.release_requested == 'true'",
                      "github.ref_name == 'exp'", "github.event_name == 'workflow_dispatch'",
                      "inputs.source_sha == github.sha"):
            self.assertIn(guard, job["if"])
        self.assertEqual(job["permissions"], {"contents": "write"})
        self.assertFalse(job["concurrency"]["cancel-in-progress"])
        self.assertEqual(job["concurrency"]["group"], "cad-exp-release")
        self.assertIn("cad_model_build.release_request", str(job["steps"]))
        self.assertIn("--publish", str(job["steps"]))
        self.assertIn("cad_model_ci.workflow source-history", str(job["steps"]))
        self.assertNotIn("git config", str(job["steps"]))
        for name in ("verify", "qualification", "publish-test"):
            self.assertNotIn("cad_model_build.release_request", str(jobs[name]["steps"]))

    def test_merge_workflow_runs_merge_policy_from_source(self):
        text = Path(".github/workflows/merge-policy.yml").read_text(
            encoding="utf-8"
        )
        self.assertIn("PYTHONPATH: modules/merge-policy/src", text)
        self.assertIn("python -m cad_model_merge_policy", text)
        self.assertNotIn("pip install -e modules/merge-policy", text)
        self.assertNotIn("tool.cad.ci", text)


if __name__ == "__main__":
    unittest.main()
