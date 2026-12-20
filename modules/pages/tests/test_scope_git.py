"""Exercise scoped publication against a real local bare Git remote."""
import hashlib
import json
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch
from contextlib import redirect_stdout
from io import StringIO

from cad_model_pages.scope_git import ScopePublishError, publish_scope, _fetch, _push
from cad_model_pages.scope_package import make_package


class ScopeGitTests(unittest.TestCase):
    def git(self, repo, *args):
        return subprocess.check_output(["git", "-C", str(repo), *args],
                                       stderr=subprocess.DEVNULL, text=True).strip()

    def init(self, repo, branch):
        repo.mkdir()
        self.git(repo, "init", "-b", branch)
        self.git(repo, "config", "user.name", "Test")
        self.git(repo, "config", "user.email", "test@example.invalid")
        self.git(repo, "remote", "add", "origin", str(self.origin))

    def commit(self, repo, message, branch):
        self.git(repo, "add", "-A")
        self.git(repo, "commit", "-m", message)
        sha = self.git(repo, "rev-parse", "HEAD")
        self.git(repo, "push", "origin", branch)
        return sha

    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.origin = self.root / "origin.git"
        self.git(self.root, "init", "--bare", str(self.origin))
        self.git(self.origin, "config", "uploadpack.allowFilter", "true")
        self.git(self.origin, "config", "uploadpack.allowAnySHA1InWant", "true")
        self.source = self.root / "source"
        self.init(self.source, "main")
        (self.source / "README.md").write_text("source")
        self.sha = self.commit(self.source, "source", "main")
        for branch in ("dev", "exp", "issue/review"):
            self.git(self.source, "push", "origin", f"HEAD:refs/heads/{branch}")
        self.build = self.root / "build"
        self.init(self.build, "build")
        self.plans = {}
        for scope in ("main", "dev", "test", "exp"):
            folder = self.build / scope
            folder.mkdir()
            plan = folder / "build-plan.json"
            plan.write_text(json.dumps({
                "namespace": scope, "source_sha": self.sha,
                "source_ref": "issue/review" if scope == "test" else scope,
            }))
            self.plans[scope] = hashlib.sha256(plan.read_bytes()).hexdigest()
        self.build_sha = self.commit(self.build, "initial build", "build")
        self.pages = self.root / "pages"
        self.init(self.pages, "gh-pages")
        (self.pages / ".nojekyll").touch()
        (self.pages / "index.html").write_text("old main")
        (self.pages / "old.txt").write_text("stale main")
        for scope in ("dev", "test", "exp"):
            folder = self.pages / scope
            folder.mkdir()
            (folder / "index.html").write_text("old " + scope)
            (folder / "old.txt").write_text("stale " + scope)
        for review in (501, 502):
            folder = self.pages / f"test/pr-{review}"
            folder.mkdir()
            (folder / "index.html").write_text(f"old review {review}")
            (folder / "old.txt").write_text("stale")
        self.commit(self.pages, "initial pages", "gh-pages")
        self.prs = {502: self.review(502, "issue/review")}

    def review(self, number, branch, state="open"):
        return {"number": number, "state": state, "title": f"Model {number}",
                "head": {"ref": branch, "sha": self.sha,
                         "repo": {"full_name": "owner/catalog"}},
                "base": {"ref": "dev", "repo": {"full_name": "owner/catalog"}}}

    def package(self, scope):
        site = self.root / ("site-" + scope)
        site.mkdir()
        (site / "index.html").write_text("new " + scope)
        expected = {"scope": scope, "review": 502 if scope == "test" else None,
                    "source": self.sha, "renderer": self.sha,
                    "build": self.build_sha, "plan_sha256": self.plans[scope]}
        (site / "pages-build.json").write_text(json.dumps({
            "schema": 1, "namespace": scope, "source_commit": self.sha,
            "renderer_commit": self.sha, "build_commit": self.build_sha,
            "plan_source_sha": self.sha, "plan_sha256": self.plans[scope],
        }))
        index_options = ({"repository": "owner/catalog", "get_review": self.prs.__getitem__}
                         if scope == "test" else {})
        return dict(origin=self.origin.as_uri(), site=site, expected=expected,
                    manifest=make_package(site, expected),
                    source_ref="issue/review" if scope == "test" else scope,
                    run={"workflow": 1, "id": 20, "number": 20, "attempt": 1, "artifact": 30},
                    **index_options)

    def pages_sha(self):
        return self.git(self.origin, "rev-parse", "refs/heads/gh-pages")

    def tree(self):
        return self.git(self.origin, "ls-tree", "-r", "refs/heads/gh-pages")

    def show(self, path):
        return self.git(self.origin, "show", "gh-pages:" + path)

    def missing_objects(self, repo, revision):
        rows = self.git(repo, "rev-list", "--objects", "--missing=print",
                        "--no-object-names", revision).splitlines()
        return {row[1:] for row in rows if row.startswith("?")}

    def add_unrelated_cad_blob(self):
        (self.build / "exp" / "unrelated.step").write_bytes(b"CAD export" * 10000)
        tip = self.commit(self.build, "unrelated CAD export", "build")
        return tip, self.git(self.build, "rev-parse", f"{tip}:exp/unrelated.step")

    def test_build_filter_retains_ancestry_and_fetches_only_plan(self):
        args = self.package("dev")
        tip, cad = self.add_unrelated_cad_blob()
        plan = self.git(self.build, "rev-parse", f"{self.build_sha}:dev/build-plan.json")
        before = self.pages_sha()

        def inspect_and_push(repo):
            self.git(repo, "merge-base", "--is-ancestor", self.build_sha, tip)
            missing = self.missing_objects(repo, tip)
            self.assertIn(cad, missing)
            self.assertNotIn(plan, missing)
            self.assertEqual(self.git(repo, "show", f"{self.build_sha}:dev/build-plan.json"),
                             (self.build / "dev/build-plan.json").read_text())
            result = _push(repo)
            self.assertIn(cad, self.missing_objects(repo, tip))
            return result

        with patch("cad_model_pages.scope_git._push", side_effect=inspect_and_push) as push:
            commit = publish_scope(**args)
        push.assert_called_once()
        self.git(self.origin, "merge-base", "--is-ancestor", before, commit)
        self.assertEqual(self.pages_sha(), commit)
        self.assertEqual(self.show("exp/index.html"), "old exp")

    def test_unfiltered_pages_fetch_after_filtered_build(self):
        tip, cad = self.add_unrelated_cad_blob()
        proof = self.root / "proof"
        self.init(proof, "main")
        self.git(proof, "remote", "set-url", "origin", self.origin.as_uri())
        self.assertEqual(_fetch(proof, "build", "build", filter_blobs=True), tip)
        self.assertIn(cad, self.missing_objects(proof, tip))
        # The Pages blob exists only on gh-pages. Inspect before checkout;
        # a checkout could otherwise mask an accidentally inherited filter.
        (self.pages / "dev" / "fresh.html").write_text("new Pages sibling")
        page_tip = self.commit(self.pages, "new Pages sibling", "gh-pages")
        self.assertEqual(_fetch(proof, "gh-pages", "pages", tip_only=True), page_tip)
        self.assertEqual(self.missing_objects(proof, page_tip), set())
        self.assertEqual(self.git(proof, "show", f"{page_tip}:dev/fresh.html"),
                         "new Pages sibling")
        self.assertIn(cad, self.missing_objects(proof, tip))

    def test_unsupported_filter_keeps_full_proof(self):
        args = self.package("dev")
        tip, cad = self.add_unrelated_cad_blob()
        self.git(self.origin, "config", "uploadpack.allowFilter", "false")

        def inspect_and_push(repo):
            self.git(repo, "merge-base", "--is-ancestor", self.build_sha, tip)
            self.assertNotIn(cad, self.missing_objects(repo, tip))
            return _push(repo)

        log = StringIO()
        with redirect_stdout(log), patch("cad_model_pages.scope_git._push",
                                        side_effect=inspect_and_push):
            commit = publish_scope(**args)
        self.assertIn("filter unsupported; full transfer", log.getvalue())
        self.assertEqual(self.pages_sha(), commit)

    def test_filtered_build_rejects_wrong_plan_hash(self):
        args = self.package("dev")
        before = self.pages_sha()
        args["expected"]["plan_sha256"] = "0" * 64
        evidence = args["site"] / "pages-build.json"
        data = json.loads(evidence.read_text())
        data["plan_sha256"] = args["expected"]["plan_sha256"]
        evidence.write_text(json.dumps(data))
        args["manifest"] = make_package(args["site"], args["expected"])
        with self.assertRaisesRegex(ScopePublishError, "generated plan hash differs"):
            publish_scope(**args)
        self.assertEqual(self.pages_sha(), before)

    def test_tip_fetch_excludes_retired_pages_objects_but_preserves_proof(self):
        # A previous Pages revision has a unique file that is no longer live.
        retired = self.pages / "retired.bin"
        retired.write_bytes(b"historical static artifact" * 1000)
        old = self.commit(self.pages, "historical Pages artifact", "gh-pages")
        blob = self.git(self.pages, "rev-parse", f"{old}:retired.bin")
        retired.unlink()
        tip = self.commit(self.pages, "retire old artifact", "gh-pages")

        args = self.package("dev")
        # A website-only source advance and a sibling CAD advance must keep
        # the previous source/build ancestry available in the shallow writer.
        self.git(self.source, "switch", "-c", "dev")
        (self.source / "README.md").write_text("new renderer")
        renderer = self.commit(self.source, "renderer-only change", "dev")
        args["expected"]["renderer"] = renderer
        evidence = args["site"] / "pages-build.json"
        data = json.loads(evidence.read_text())
        data["renderer_commit"] = renderer
        evidence.write_text(json.dumps(data))
        args["manifest"] = make_package(args["site"], args["expected"])
        (self.build / "exp" / "new.txt").write_text("unrelated build")
        build_tip = self.commit(self.build, "advance sibling CAD", "build")

        def inspect_and_push(repo):
            self.assertEqual(self.git(repo, "rev-parse", "--is-shallow-repository"), "true")
            for object_id in (old + "^{commit}", blob):
                self.assertNotEqual(subprocess.run(
                    ["git", "--no-lazy-fetch", "-C", str(repo), "cat-file", "-e", object_id],
                    capture_output=True).returncode, 0)
            self.git(repo, "merge-base", "--is-ancestor", self.sha, renderer)
            self.git(repo, "merge-base", "--is-ancestor", self.build_sha, build_tip)
            self.assertEqual(self.git(repo, "rev-parse", "HEAD^"), tip)
            return _push(repo)

        with patch("cad_model_pages.scope_git._push", side_effect=inspect_and_push) as push:
            commit = publish_scope(**args)
        push.assert_called_once()
        self.assertEqual(self.pages_sha(), commit)
        self.git(self.origin, "merge-base", "--is-ancestor", old, commit)
        self.assertEqual(self.show("dev/index.html"), "new dev")
        self.assertEqual(self.show("index.html"), "old main")

    def test_independent_updates_and_idempotence(self):
        for scope in ("exp", "dev", "test", "main"):
            args = self.package(scope)
            commit = publish_scope(**args)
            self.assertEqual(self.pages_sha(), commit)
            self.assertEqual(publish_scope(**args), commit)
        for scope in ("exp", "dev", "test", "main"):
            path = ("index.html" if scope == "main" else "test/pr-502/index.html"
                    if scope == "test" else scope + "/index.html")
            self.assertEqual(self.show(path), "new " + scope)
        self.assertEqual(self.show("test/pr-501/index.html"), "old review 501")
        self.assertIn("Model 502", self.show("test/index.html"))
        self.assertNotIn("test/pr-502/old.txt", self.tree())
        self.assertIn(".nojekyll", self.tree())

    def own_sibling_review(self, state="open"):
        identity = {"scope": "test", "review": 501, "source": self.sha,
                    "renderer": self.sha, "build": None, "plan_sha256": "b" * 64}
        (self.pages / "test/pr-501/publication-receipt.json").write_text(json.dumps({
            "schema": 1, "identity": identity, "source_ref": "issue/501",
            "run": {"id": 17, "attempt": 1}}))
        self.prs[501] = self.review(501, "issue/501", state)
        return self.commit(self.pages, "receipt-owned sibling review", "gh-pages")

    def test_preview_index_and_retirement_use_one_commit(self):
        before = self.own_sibling_review("closed")
        args = self.package("test")
        with patch("cad_model_pages.scope_git._push", wraps=_push) as push:
            commit = publish_scope(**args)
            self.assertEqual(publish_scope(**args), commit)
        push.assert_called_once()
        self.assertEqual(self.git(self.origin, "rev-parse", commit + "^"), before)
        self.assertEqual(self.show("test/pr-502/index.html"), "new test")
        self.assertNotIn("test/pr-501/", self.tree())
        index = json.loads(self.show("test/reviews.json"))["reviews"]
        self.assertEqual([(row["number"], row["status"]) for row in index],
                         [(502, "current")])
        self.assertEqual(self.show("index.html"), "old main")
        self.assertEqual(self.show("dev/index.html"), "old dev")
        self.assertEqual(self.show("exp/index.html"), "old exp")

    def test_invalid_review_metadata_refuses_both_updates(self):
        from cad_model_pages.scope_index import ReviewIndexError
        before = self.own_sibling_review()
        self.prs[501]["base"]["ref"] = "main"
        args = self.package("test")
        with self.assertRaises(ReviewIndexError):
            publish_scope(**args)
        self.assertEqual(self.pages_sha(), before)

    def test_closed_target_review_refuses_both_updates(self):
        before = self.pages_sha()
        args = self.package("test")
        self.prs[502]["state"] = "closed"
        with self.assertRaisesRegex(ScopePublishError, "closed TEST review"):
            publish_scope(**args)
        self.assertEqual(self.pages_sha(), before)

    def test_reopened_sibling_is_retained_on_atomic_retry(self):
        self.own_sibling_review("closed")
        args = self.package("test")
        reads = 0

        def get_review(number):
            nonlocal reads
            if number == 501:
                reads += 1
                if reads == 2:
                    self.prs[501]["state"] = "open"
            return self.prs[number]

        args["get_review"] = get_review
        with patch("cad_model_pages.scope_git._push", wraps=_push) as push:
            publish_scope(**args)
        push.assert_called_once()
        self.assertGreaterEqual(reads, 4)
        self.assertEqual(self.show("test/pr-501/index.html"), "old review 501")
        self.assertIn("Model 501", self.show("test/index.html"))

    def test_test_publication_retries_competing_dev_push(self):
        test = self.package("test")
        dev = self.package("dev")
        calls = 0

        def race(repo):
            nonlocal calls
            calls += 1
            if calls == 1:
                publish_scope(**dev)
            return _push(repo)

        with patch("cad_model_pages.scope_git._push", side_effect=race):
            publish_scope(**test)
        self.assertGreaterEqual(calls, 3)
        self.assertEqual(self.show("dev/index.html"), "new dev")
        self.assertEqual(self.show("test/pr-502/index.html"), "new test")
        self.assertIn("Model 502", self.show("test/index.html"))

    def test_self_contained_review_without_durable_test_scope(self):
        args = self.package("test")
        args["expected"]["build"] = None
        (args["site"] / "pages-build.json").unlink()
        (args["site"] / "part.stl").write_bytes(b"review export")
        args["manifest"] = make_package(args["site"], args["expected"])
        import shutil
        shutil.rmtree(self.build / "test")
        self.commit(self.build, "remove obsolete rolling CAD scope", "build")
        publish_scope(**args)
        self.assertEqual(self.show("test/pr-502/part.stl"), "review export")
        self.assertEqual(self.show("index.html"), "old main")

    def test_stale_review_run_is_rejected(self):
        args = self.package("test")
        commit = publish_scope(**args)
        older = {**args["run"], "id": 19, "number": 19}
        with self.assertRaisesRegex(ScopePublishError, "older"):
            publish_scope(**{**args, "run": older})
        self.assertEqual(self.pages_sha(), commit)
        different = {**args["run"], "artifact": 31}
        with self.assertRaisesRegex(ScopePublishError, "different package"):
            publish_scope(**{**args, "run": different})
        retry = {**different, "attempt": 2}
        self.assertNotEqual(publish_scope(**{**args, "run": retry}), commit)
        self.assertEqual(self.show("test/pr-501/index.html"), "old review 501")

    def test_sibling_build_advance_is_allowed(self):
        args = self.package("exp")
        (self.build / "dev/new.txt").write_text("new unrelated CAD file")
        self.commit(self.build, "new dev build", "build")
        publish_scope(**args)
        self.assertEqual(self.show("exp/index.html"), "new exp")
        self.assertEqual(self.show("dev/index.html"), "old dev")

    def test_same_scope_build_advance_is_refused(self):
        args = self.package("exp")
        before = self.pages_sha()
        (self.build / "exp/new.txt").write_text("new EXP CAD file")
        self.commit(self.build, "new exp build", "build")
        with self.assertRaisesRegex(ScopePublishError, "generated scope moved"):
            publish_scope(**args)
        self.assertEqual(self.pages_sha(), before)

    def test_moved_renderer_or_wrong_scope_is_refused(self):
        args = self.package("exp")
        before = self.pages_sha()
        self.git(self.source, "switch", "-c", "exp")
        (self.source / "README.md").write_text("new exp renderer")
        self.commit(self.source, "new renderer", "exp")
        with self.assertRaisesRegex(ScopePublishError, "renderer ref moved"):
            publish_scope(**args)
        with self.assertRaisesRegex(ScopePublishError, "does not own"):
            publish_scope(**{**args, "source_ref": "dev"})
        self.assertEqual(self.pages_sha(), before)

    def test_competing_git_push_preserves_both_updates(self):
        exp = self.package("exp")
        dev = self.package("dev")
        calls = 0

        def race(repo):
            nonlocal calls
            calls += 1
            if calls == 1:
                # A real independent DEV publication lands after EXP's
                # final ref read but before EXP pushes.
                publish_scope(**dev)
            return _push(repo)

        with patch("cad_model_pages.scope_git._push", side_effect=race):
            publish_scope(**exp)
        self.assertGreaterEqual(calls, 3)
        self.assertEqual(self.show("exp/index.html"), "new exp")
        self.assertEqual(self.show("dev/index.html"), "new dev")
        self.assertEqual(self.show("test/index.html"), "old test")
        self.assertEqual(self.show("index.html"), "old main")

    def test_unrelated_cad_source_is_refused_even_with_matching_plan(self):
        self.git(self.source, "switch", "--orphan", "unrelated")
        (self.source / "README.md").write_text("unrelated source")
        unrelated = self.commit(self.source, "unrelated history", "unrelated")
        plan = self.build / "main/build-plan.json"
        plan.write_text(json.dumps({"namespace": "main", "source_sha": unrelated,
                                    "source_ref": "main"}))
        self.build_sha = self.commit(self.build, "ineligible MAIN plan", "build")
        self.plans["main"] = hashlib.sha256(plan.read_bytes()).hexdigest()
        args = self.package("main")
        args["expected"]["source"] = unrelated
        evidence = args["site"] / "pages-build.json"
        data = json.loads(evidence.read_text())
        data["source_commit"] = data["plan_source_sha"] = unrelated
        evidence.write_text(json.dumps(data))
        args["manifest"] = make_package(args["site"], args["expected"])
        before = self.pages_sha()
        with self.assertRaisesRegex(ScopePublishError, "CAD source is not eligible"):
            publish_scope(**args)
        self.assertEqual(self.pages_sha(), before)

    def test_same_scope_build_change_after_staging_refuses_push(self):
        args = self.package("exp")
        before = self.pages_sha()
        from cad_model_pages.scope_git import replace_scope

        def change_build(*a):
            replace_scope(*a)
            (self.build / "exp/new.txt").write_text("changed during staging")
            self.commit(self.build, "advance generated scope", "build")

        with patch("cad_model_pages.scope_git.replace_scope", side_effect=change_build):
            with self.assertRaisesRegex(ScopePublishError, "generated scope moved"):
                publish_scope(**args)
        self.assertEqual(self.pages_sha(), before)

    def test_source_change_after_staging_refuses_push(self):
        args = self.package("exp")
        before = self.pages_sha()
        from cad_model_pages.scope_git import replace_scope
        def change_source(*a):
            replace_scope(*a)
            self.git(self.source, "switch", "-c", "exp")
            (self.source / "README.md").write_text("new exp renderer")
            self.commit(self.source, "advance during staging", "exp")
        with patch("cad_model_pages.scope_git.replace_scope", side_effect=change_source):
            with self.assertRaisesRegex(ScopePublishError, "renderer ref moved"):
                publish_scope(**args)
        self.assertEqual(self.pages_sha(), before)


if __name__ == "__main__":
    unittest.main()
