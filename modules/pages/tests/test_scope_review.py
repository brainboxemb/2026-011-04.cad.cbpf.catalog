"""Selected TEST models, exact provenance, and local CAD artifact staging."""
import json
from pathlib import Path
import tempfile
import unittest

from cad_model_pages.scope_review import _candidate_results, needs_fallback, prepare_review
from cad_model_pages.verify import PagesVerificationError


class ReviewProducerTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)
        self.candidate, self.baseline, self.previous = (root / n for n in ("candidate", "dev", "previous"))
        self.target = root / "test"
        self.run = {"id": 10, "number": 20, "attempt": 1}
        self.make(self.candidate, "test", "b", ["new", "old", "missing", "internal"])
        self.make(self.baseline, "dev", "a", ["old", "unrelated"])
        self.make(self.previous, "test", "c", ["old"])

    def make(self, scope, namespace, sha, variants):
        rows = []
        for variant in variants:
            path = scope / "models" / variant
            path.mkdir(parents=True)
            row = {"id": variant, "owner": variant, "built_source_sha": sha * 40,
                   "commands": f"models/{variant}/solidcraft.json",
                   "native": {"sc": f"models/{variant}/model.sc", "step": None,
                              "png": None, "stl": None},
                   "snapshots": [], "drawings": []}
            if variant == "internal":
                row["qualification_only"] = True
            rows.append(row)
            (path / "solidcraft.json").write_text('{"commands":[{}]}')
            (path / "model.sc").write_text(sha + variant)
            (path / "private.txt").write_text("not exposed")
        (scope / "build-plan.json").write_text(json.dumps({
            "schema": 1, "namespace": namespace, "source_sha": sha * 40,
            "source_ref": "issue/review" if namespace == "test" else "dev",
            "forge": {"version": sha}, "solidcraft": {"version": sha}, "models": rows}))

    def args(self):
        results = {variant: {"build_status": "passed" if variant in ("new", "internal") else "failed",
                             "verification_status": "failed" if variant == "new" else "not_run"}
                   for variant in ("new", "old", "missing", "internal")}
        return dict(candidate=self.candidate, target=self.target, results=results,
                    run=self.run, baseline=self.baseline, previous=self.previous)

    def test_fallback_only_for_missing_public_preview(self):
        plan = json.loads((self.candidate / "build-plan.json").read_text())
        results = self.args()["results"]
        self.assertTrue(needs_fallback(plan, results))
        for variant in ("old", "missing"):
            results[variant]["build_status"] = "passed"
        results["internal"]["build_status"] = "failed"
        # The new variant has failed verification, but its preview exists.
        self.assertFalse(needs_fallback(plan, results))
        del results["new"]
        with self.assertRaises(PagesVerificationError):
            needs_fallback(plan, results)

    def test_selected_current_stale_unavailable_and_exact_pins(self):
        plan = prepare_review(**self.args())
        rows = {r["id"]: r for r in plan["models"]}
        self.assertEqual(set(rows), {"new", "old", "missing"})
        self.assertEqual(rows["new"]["review"]["verification_status"], "failed")
        self.assertEqual(rows["new"]["review"]["preview"], "current")
        self.assertEqual(rows["old"]["review"]["preview"], "stale")
        self.assertEqual(rows["old"]["built_source_sha"], "c" * 40)
        self.assertEqual(rows["old"]["built_toolchain"]["forge"]["version"], "c")
        self.assertEqual(rows["missing"]["review"]["preview"], "unavailable")
        self.assertIsNone(rows["missing"]["commands"])
        self.assertEqual((self.target / "models/old/model.sc").read_text(), "cold")
        self.assertFalse((self.target / "models/unrelated").exists())
        self.assertFalse((self.target / "models/internal").exists())
        self.assertFalse((self.target / "models/new/private.txt").exists())
        self.assertEqual(plan["review_run"], self.run)

    def test_reuse_keeps_original_geometry_source_and_current_review_source(self):
        args = self.args()
        for result in args["results"].values():
            result.update(build_status="passed", verification_status="passed")
        origin = {"source_sha": "b" * 40, "review": 579,
                  "run": {"id": 8, "number": 18, "attempt": 1}}
        plan = prepare_review(**args, reuse=origin, renderer="d" * 40)
        self.assertEqual(plan["source_sha"], "d" * 40)
        self.assertEqual(plan["review_run"], self.run)
        for row in plan["models"]:
            self.assertEqual(row["built_source_sha"], "b" * 40)
            self.assertEqual(row["review"]["source_sha"], "d" * 40)
            self.assertEqual(row["review"]["preview"], "reused")
            self.assertEqual(row["review"]["reused_from"], origin)
            self.assertEqual((self.target / row["native"]["sc"]).read_text(), "b" + row["id"])
        original = json.loads((self.candidate / "build-plan.json").read_text())
        self.assertEqual(original["source_sha"], "b" * 40)
        self.assertNotIn("review_run", original)

    def test_reuse_does_not_turn_failed_verification_into_success(self):
        with self.assertRaises(PagesVerificationError):
            prepare_review(**self.args(), reuse={"source_sha": "b" * 40}, renderer="d" * 40)

    def test_dev_fallback_without_previous(self):
        plan = prepare_review(**{**self.args(), "previous": None})
        old = next(r for r in plan["models"] if r["id"] == "old")
        self.assertEqual(old["built_source_sha"], "a" * 40)
        self.assertEqual((self.target / "models/old/model.sc").read_text(), "aold")

    def test_wrong_previous_review_refused(self):
        path = self.previous / "build-plan.json"
        plan = json.loads(path.read_text())
        plan["source_ref"] = "issue/other"
        path.write_text(json.dumps(plan))
        with self.assertRaises(PagesVerificationError):
            prepare_review(**self.args())

    def test_downloaded_artifact_tree_refuses_symlinks_before_rendering(self):
        plan = json.loads((self.candidate / "build-plan.json").read_text())
        link = self.candidate / "unsafe"
        link.symlink_to(self.baseline / "build-plan.json")
        with self.assertRaisesRegex(PagesVerificationError, "unsafe publication entry"):
            _candidate_results(self.candidate, self.candidate, plan, "b" * 40)

    def test_missing_current_artifact_refused(self):
        (self.candidate / "models/new/model.sc").unlink()
        with self.assertRaises(PagesVerificationError):
            prepare_review(**self.args())


if __name__ == "__main__":
    unittest.main()
