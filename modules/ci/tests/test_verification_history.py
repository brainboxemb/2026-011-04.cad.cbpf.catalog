"""History reports distinguish observed attempts from full qualification."""
import json
import base64
from pathlib import Path
import shutil
from tempfile import TemporaryDirectory
from types import SimpleNamespace
import unittest
from unittest.mock import patch

from cad_model_build.plan import plan_digest
from cad_model_ci.verification_history import (
    artifact_names, attempt_audit, collect_records, currency, independent_selection_matches,
    latest_records, read_attempt, render, relevant_change, retrieve, retrieve_runs, run_identity,
)


SHA = "a" * 40
OTHER = "b" * 40
REPO = "example/catalog"


def run(number=10, *, conclusion="success", attempt=1, ref="dev"):
    return {"id": number, "run_attempt": attempt, "head_sha": SHA,
            "head_branch": ref, "run_started_at": f"2026-12-10T07:{number:02}:00Z",
            "conclusion": conclusion, "status": "completed", "event": "push",
            "path": ".github/workflows/ci.yml", "display_title": "CI dev",
            "repository": {"id": 1, "full_name": REPO},
            "head_repository": {"id": 1, "full_name": REPO}}


class VerificationHistoryTests(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.scope = self.root / "archive"
        self.scope.mkdir()
        self.identity = ("independent", "dev", SHA)

    def put(self, path, value):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(value), encoding="utf-8")

    def build(self, *, profile="full", status="passed", independent=True):
        self.plan = {"schema": 1, "source_sha": SHA, "source_ref": "dev",
                     "namespace": "dev", "publication_previews": not independent,
                     "verification": profile, "forge": {"version": OTHER, "snapshot": "step0128"},
                     "solidcraft": {"version": "0.57.0", "image": "example/runtime:v1"}, "models": [
                         {"id": "plate", "owner": "plate", "verification": profile,
                          "built_source_sha": SHA},
                         {"id": "other", "owner": "other", "verification": profile,
                          "built_source_sha": SHA}]}
        self.put(self.scope / "build-plan.json", self.plan)
        self.put(self.scope / "host-performance.json", {
            "schema": 1, "status": status, "source_sha": SHA,
            "plan_sha256": plan_digest(self.plan), "variant_count": 2,
            "verification": profile, "forge": self.plan["forge"],
            "solidcraft": self.plan["solidcraft"]})
        self.put(self.scope / "qualification-selection.json", {
            "source_sha": SHA, "verification": profile,
            "models": ["plate", "other"], "full_models": []})
        self.put(self.scope / "models/plate/verification-scope.json",
                 {"status": status, "qualification": "performed",
                  "profile": profile, "model_contract": True})
        self.put(self.scope / "models/plate/measurements.json", [{"name": "plate"}])
        self.put(self.scope / "performance.json",
                 {"source_sha": SHA, "models": [{"id": "plate", "elapsed_seconds": 63.7}]})

    def test_independent_full_and_unstarted_variant(self):
        self.build()
        first, later = collect_records(run(), self.identity, "dev", [self.scope])
        self.assertTrue(first["full"])
        self.assertTrue(first["independent_full"])
        self.assertEqual(first["seconds"], 63.7)
        self.assertFalse(later["full"])
        self.assertEqual(later["result"], "not recorded")

    def test_independent_selection_must_match_owners_and_profiles(self):
        self.build()
        path = self.scope / "qualification-selection.json"
        for changes in ({"models": ["plate"]}, {"models": ["plate", "plate"]},
                        {"verification": "regression"}, {"full_models": ["plate"]}):
            with self.subTest(changes=changes):
                self.put(path, {"source_sha": SHA, "verification": "full",
                                "models": ["plate", "other"], "full_models": [], **changes})
                row = collect_records(run(), self.identity, "dev", [self.scope])[0]
                self.assertTrue(row["full"])
                self.assertFalse(row["independent_full"])

    def test_independent_regression_full_owner_override(self):
        self.build(profile="regression")
        self.plan["models"][0]["verification"] = "full"
        selection = {"source_sha": SHA, "verification": "regression",
                     "models": ["plate", "other"], "full_models": ["plate"]}
        self.assertTrue(independent_selection_matches(selection, self.plan))
        self.assertFalse(independent_selection_matches(
            {**selection, "full_models": []}, self.plan))

    def test_candidate_full_is_not_independent(self):
        self.build(independent=False)
        row = collect_records(run(), ("candidate", "dev", SHA), "dev", [self.scope])[0]
        self.assertTrue(row["full"])
        self.assertFalse(row["independent_full"])

    def test_failed_or_focused_does_not_replace_full(self):
        self.build()
        full = collect_records(run(10), self.identity, "dev", [self.scope])[0]
        self.build(profile="focused", independent=False)
        focused = collect_records(run(11), ("permanent", "dev", SHA), "dev", [self.scope])[0]
        self.build(status="failed")
        failed = collect_records(run(12, conclusion="failure"), self.identity, "dev", [self.scope])[0]
        result = latest_records([focused, full, failed])["plate"]
        self.assertEqual(result["latest"], failed)
        self.assertEqual(result["full"], full)
        self.assertEqual(result["independent"], full)
        self.assertEqual(result["profiles"]["focused"], focused)

    def test_report_shows_each_profile_and_exact_run_provenance(self):
        self.build()
        host_path = self.scope / "host-performance.json"
        host = json.loads(host_path.read_text())
        digest = "example/runtime@sha256:" + "c" * 64
        self.put(host_path, {**host, "runtime_image": {"repo_digests": [digest]}})
        full = collect_records(run(10), self.identity, "dev", [self.scope])[0]
        self.assertEqual(full["plan_sha256"], plan_digest(self.plan))
        self.build(profile="focused", independent=False)
        focused = collect_records(run(11), ("permanent", "dev", SHA), "dev", [self.scope])[0]
        self.build(profile="baseline", status="failed", independent=False)
        baseline = collect_records(run(12, conclusion="failure"), ("permanent", "dev", SHA),
                                   "dev", [self.scope])[0]
        variant = SimpleNamespace(id="plate", qualification_only=False)
        owner = SimpleNamespace(id="plate", process=True, variants=(variant,))
        report = render(self.root, [owner], [full, focused, baseline], SHA, REPO, "dev", 3, [])
        self.assertIn("| Variant | Baseline | Focused | Regression | Full |", report)
        profile_row = report.split("## Latest recorded attempt by verification profile")[1].split(
            "## Run provenance")[0]
        self.assertIn("12.1", profile_row)
        self.assertIn("11.1", profile_row)
        self.assertIn("10.1", profile_row)
        self.assertIn("failure", profile_row)
        self.assertIn("step0128", report)
        self.assertIn(f"`{OTHER}`", report)
        self.assertIn(f"`{SHA}`", report)
        self.assertIn(f"`{digest}`", report)
        self.assertIn(f"`{full['plan_sha256']}`", report)
        provenance = report.split("## Run provenance")[1]
        self.assertEqual(provenance.count("/actions/runs/10/attempts/1"), 1)
        self.assertIn("unknown", provenance)

    def test_audit_history_keeps_no_build_and_expired_attempts(self):
        variant = SimpleNamespace(id="plate", qualification_only=False)
        owner = SimpleNamespace(id="plate", process=True, variants=(variant,))
        record = attempt_audit(run(10, conclusion="cancelled"), ("permanent", "dev", SHA))
        report = render(self.root, [owner], [], SHA, REPO, "dev", 1, [], audits=[record])
        self.assertIn("CI attempt configuration history", report)
        self.assertIn(f"/blob/{SHA}/build.yml", report)
        self.assertIn(f"/blob/{SHA}/ci.yml", report)
        self.assertIn("capture unavailable", report)
        self.assertIn("selection not recorded", report)
        self.assertIn("cancelled", report)

    def test_durable_attempt_survives_expired_actions_artifact(self):
        from cad_model_ci.verification_history import durable_attempt
        identity = ("permanent", "dev", SHA)
        raw = b"targets: [plate]\\n"
        import hashlib
        blob = hashlib.sha1(f"blob {len(raw)}".encode() + bytes(1) + raw).hexdigest()
        capture = {"schema": 1, "run_id": "10", "run_attempt": "1",
                   "source_sha": SHA, "source_ref": "dev",
                   "config": {"build.yml": {"source_sha": SHA, "blob_sha": blob,
                              "encoding": "utf-8", "content": raw.decode()}, "ci.yml": None},
                   "selection": {"effective_targets": ["plate"], "requested_targets": ["plate"]}}
        data = {"schema": 1, "run_id": 10, "attempt": 1, "source_sha": SHA,
                "source_ref": "dev", "conclusion": "success", "capture": capture, "plan": None}
        response = {"content": base64.b64encode(json.dumps(data).encode()).decode()}
        with patch("cad_model_ci.verification_history._json", return_value=response):
            record = durable_attempt(run(10), identity, "api", "token")
        self.assertEqual(record["selection"]["effective_targets"], ["plate"])
        self.assertEqual(record["archive_path"], "ci-history/10/1.json")
        self.assertIsNone(record["planned_targets"])

    def test_wrong_plan_digest_is_rejected(self):
        self.build()
        self.plan["forge"]["version"] = SHA
        self.put(self.scope / "build-plan.json", self.plan)
        with self.assertRaisesRegex(ValueError, "Host completion"):
            collect_records(run(), self.identity, "dev", [self.scope])

    def test_split_archive_bound_by_digest_not_folder_name(self):
        self.build(independent=False)
        other = self.root / "performance"
        other.mkdir()
        for name in ("host-performance.json", "performance.json"):
            (self.scope / name).rename(other / name)
        row = collect_records(run(), ("permanent", "dev", SHA), "dev", [self.scope, other])[0]
        self.assertTrue(row["full"])
        self.assertEqual(row["seconds"], 63.7)

    def test_rerun_does_not_use_ambiguous_legacy_archive(self):
        a = {"name": "cad-performance-10", "expired": False,
             "workflow_run": {"id": 10, "head_sha": SHA, "head_branch": "dev",
                              "repository_id": 1, "head_repository_id": 1}}
        self.assertEqual(artifact_names(run(), ("permanent", "dev", SHA), [a]),
                         [a["name"]])
        self.assertEqual(artifact_names(run(attempt=2), ("permanent", "dev", SHA), [a]), [])
        self.assertEqual(artifact_names(run(), ("permanent", "dev", SHA), [a],
                                        allow_legacy=False), [])
        a["name"] += "-2"
        self.assertEqual(artifact_names(run(attempt=2), ("permanent", "dev", SHA), [a]),
                         [a["name"]])

    def test_earlier_attempt_metadata_must_match_exact_run(self):
        latest = run(attempt=2, conclusion="failure")
        for changed in ({"id": 99}, {"run_attempt": 2}, {"head_sha": OTHER},
                        {"head_branch": "main"}, {"repository": {"id": 99}}):
            with self.subTest(changed=changed), patch(
                    "cad_model_ci.verification_history._json",
                    return_value={**run(), **changed}):
                with self.assertRaisesRegex(ValueError, "identity mismatch"):
                    read_attempt(latest, 1, "api", "token")

    def test_failed_rerun_retains_earlier_full_attempt(self):
        latest = run(attempt=2, conclusion="failure")
        latest["run_started_at"] = "2026-12-10T07:11:00Z"
        earlier = run()
        metadata = {"id": 10, "head_sha": SHA, "head_branch": "dev",
                    "repository_id": 1, "head_repository_id": 1}
        artifacts = [{"name": name, "expired": False, "workflow_run": metadata}
                     for name in ("cad-performance-10", "cad-performance-10-1",
                                  "cad-performance-10-2")]

        def fetch(url, token):
            if "/attempts/1" in url:
                return earlier
            if "/artifacts?" in url:
                return {"artifacts": artifacts}
            return {"workflow_runs": [latest]}

        downloaded = []

        def download(args, **kwargs):
            name = args[args.index("--name") + 1]
            downloaded.append(name)
            self.build(status="failed" if name.endswith("-2") else "passed", independent=False)
            shutil.copytree(self.scope, Path(args[args.index("--dir") + 1]))

        with patch("cad_model_ci.verification_history._json", side_effect=fetch), patch(
                "cad_model_ci.verification_history.subprocess.run", side_effect=download):
            rows, window, notes = retrieve(REPO, "dev", "token", 5)
        self.assertEqual(window, 1)
        self.assertEqual(notes, [])
        self.assertEqual(downloaded, ["cad-performance-10-2", "cad-performance-10-1"])
        group = latest_records(rows)["plate"]
        self.assertEqual(group["latest"]["attempt"], 2)
        self.assertEqual(group["latest"]["workflow"], "failure")
        self.assertEqual(group["full"]["attempt"], 1)
        self.assertEqual(group["full"]["workflow"], "success")

    def test_parallel_retrieval_preserves_rows_and_unavailable_notes(self):
        self.build(independent=False)
        runs = [run(number) for number in (10, 11, 12, 13)]

        def fetch(url, token):
            number = int(url.split("/runs/")[1].split("/")[0])
            metadata = {"id": number, "head_sha": SHA, "head_branch": "dev",
                        "repository_id": 1, "head_repository_id": 1}
            artifacts = [] if number == 11 else [
                {"name": f"cad-performance-{number}-1", "expired": False,
                 "workflow_run": metadata}]
            return {"artifacts": artifacts}

        def download(args, **kwargs):
            if args[3] == "12":
                raise OSError("download unavailable")
            shutil.copytree(self.scope, Path(args[args.index("--dir") + 1]))

        with patch("cad_model_ci.verification_history._json", side_effect=fetch), patch(
                "cad_model_ci.verification_history.subprocess.run", side_effect=download):
            serial = retrieve_runs(runs, REPO, "dev", "token", workers=1)
            parallel = retrieve_runs(runs, REPO, "dev", "token", workers=4)
        self.assertEqual(serial, parallel)
        self.assertEqual([row["run"] for row in parallel[0]], [10, 10, 13, 13])
        self.assertEqual(parallel[2], [
            "Run 11, attempt 1: no identifiable retained artifact.",
            "Run 12, attempt 1: evidence unavailable (OSError).",
        ])

    def test_pr_base_identity_and_dispatched_source(self):
        row = run(ref="issue/example")
        row.update(event="pull_request", display_title="CI 12/merge")
        pr = {"head": {"ref": "issue/example", "repo": {"full_name": REPO}},
              "base": {"ref": "dev", "repo": {"full_name": REPO}}}
        with patch("cad_model_ci.verification_history._json", return_value=pr):
            self.assertEqual(run_identity(row, REPO, "dev", "api", "token"),
                             ("candidate", "issue/example", SHA))
            self.assertIsNone(run_identity(row, REPO, "main", "api", "token"))
        row = run()
        row.update(event="workflow_dispatch", display_title=f"Catalog qualification {OTHER}")
        self.assertEqual(run_identity(row, REPO, "dev", "api", "token"),
                         ("independent", "dev", OTHER))

    def test_currency_uses_dependencies_and_not_unrelated_docs(self):
        dep = SimpleNamespace(id="dep", root=self.root / "models/dep",
                              dependencies=(), watch=())
        owner = SimpleNamespace(id="plate", root=self.root / "models/plate",
                                dependencies=("dep",), watch=())
        owners = {"plate": owner, "dep": dep}
        self.assertTrue(relevant_change(("models/dep/verify/check.py",), owner, owners, self.root))
        self.assertTrue(relevant_change(("modules/build/source.py",), owner, owners, self.root))
        self.assertFalse(relevant_change(("docs/notes.md", "models/unrelated/model.py"), owner, owners, self.root))
        row = {"source_sha": SHA}
        with patch("cad_model_ci.verification_history.changed_paths", return_value=None):
            self.assertIn("unknown", currency(self.root, owner, owners, row, OTHER, {}))
        self.assertEqual(currency(self.root, owner, owners, row, SHA, {}), "exact revision")

    def test_inventory_contains_parked_unselected_variants(self):
        variant = SimpleNamespace(id="unbuilt", qualification_only=True)
        owner = SimpleNamespace(id="owner", process=False, variants=(variant,))
        report = render(self.root, [owner], [], SHA, REPO, "dev", 5, [])
        self.assertIn("| unbuilt | parked, qualification only | — | — | — | unknown |", report)
