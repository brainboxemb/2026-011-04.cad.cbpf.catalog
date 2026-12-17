"""Exercise the actual Git transaction with closure and competing publication."""
import json
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

from cad_model_pages.scope_lifecycle import sync_test_index
from cad_model_pages.scope_package import RECEIPT
from cad_model_pages.scope_git import _push


class ScopeLifecycleTests(unittest.TestCase):
    repository = "owner/catalog"

    def git(self, repo, *args):
        return subprocess.check_output(["git", "-C", str(repo), *args],
                                       stderr=subprocess.DEVNULL, text=True).strip()

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)
        self.origin, self.pages = root / "origin.git", root / "pages"
        self.git(root, "init", "--bare", str(self.origin))
        self.pages.mkdir()
        self.git(self.pages, "init", "-b", "gh-pages")
        self.git(self.pages, "config", "user.name", "Test")
        self.git(self.pages, "config", "user.email", "test@example.invalid")
        self.git(self.pages, "remote", "add", "origin", str(self.origin))
        self.prs = {}
        for folder in ("", "dev", "exp", "test"):
            path = self.pages / folder
            path.mkdir(exist_ok=True)
            (path / "index.html").write_text("previous " + folder)
        for number in (501, 502):
            folder = self.pages / "test" / f"pr-{number}"
            folder.mkdir()
            (folder / "index.html").write_text(f"review {number}")
            branch = f"issue/{number}"
            identity = {"scope": "test", "review": number, "source": "a" * 40,
                        "renderer": "a" * 40, "build": None, "plan_sha256": "b" * 64}
            (folder / RECEIPT).write_text(json.dumps({
                "schema": 1, "identity": identity, "source_ref": branch,
                "run": {"id": 17, "attempt": 2}}))
            self.prs[number] = {"number": number, "title": f"Model {number}",
                                "state": "open", "head": {"ref": branch, "sha": "a" * 40,
                                "repo": {"full_name": self.repository}},
                                "base": {"ref": "dev", "repo": {"full_name": self.repository}}}
        self.commit("initial")

    def commit(self, message):
        self.git(self.pages, "add", "-A")
        self.git(self.pages, "commit", "-m", message)
        self.git(self.pages, "push", "origin", "gh-pages")

    def sync(self, get=None):
        return sync_test_index(origin=str(self.origin), repository=self.repository,
                               get_review=get or self.prs.__getitem__)

    def show(self, path):
        return self.git(self.origin, "show", "gh-pages:" + path)

    def test_index_tip_fetch_excludes_retired_pages_objects(self):
        retired = self.pages / "retired.bin"
        retired.write_bytes(b"historical index artifact" * 1000)
        self.commit("historical Pages artifact")
        old = self.git(self.pages, "rev-parse", "HEAD")
        blob = self.git(self.pages, "rev-parse", f"{old}:retired.bin")
        retired.unlink()
        self.commit("retire old artifact")
        tip = self.git(self.pages, "rev-parse", "HEAD")
        self.prs[501]["state"] = "closed"

        def inspect_and_push(repo):
            self.assertEqual(self.git(repo, "rev-parse", "--is-shallow-repository"), "true")
            for object_id in (old + "^{commit}", blob):
                self.assertNotEqual(subprocess.run(
                    ["git", "-C", str(repo), "cat-file", "-e", object_id],
                    capture_output=True).returncode, 0)
            self.assertEqual(self.git(repo, "rev-parse", "HEAD^"), tip)
            return _push(repo)

        with patch("cad_model_pages.scope_lifecycle._push", side_effect=inspect_and_push) as push:
            commit, retired_reviews = self.sync()
        push.assert_called_once()
        self.assertEqual(retired_reviews, (501,))
        self.git(self.origin, "merge-base", "--is-ancestor", old, commit)
        self.assertEqual(self.show("dev/index.html"), "previous dev")
        self.assertEqual(self.show("test/pr-502/index.html"), "review 502")

    def test_closed_preview_and_index_are_updated_together(self):
        self.prs[501]["state"] = "closed"
        commit, retired = self.sync()
        self.assertEqual(retired, (501,))
        self.assertNotIn("pr-501/", self.show("test/index.html"))
        self.assertIn("Model 502", self.show("test/index.html"))
        self.assertEqual(self.show("test/pr-502/index.html"), "review 502")
        self.assertEqual(self.show("index.html"), "previous")
        self.assertEqual(self.show("dev/index.html"), "previous dev")
        self.assertEqual(self.show("exp/index.html"), "previous exp")
        self.assertNotIn("pr-501", self.git(self.origin, "ls-tree", "-r", "gh-pages"))
        self.assertEqual(self.sync(), (commit, ()))

    def test_competing_dev_update_is_preserved(self):
        self.prs[501]["state"] = "closed"
        calls = 0

        def race(repo):
            nonlocal calls
            calls += 1
            if calls == 1:
                (self.pages / "dev/index.html").write_text("independent DEV")
                self.commit("competing DEV update")
            return _push(repo)

        with patch("cad_model_pages.scope_lifecycle._push", side_effect=race):
            _, retired = self.sync()
        self.assertEqual(retired, (501,))
        self.assertGreaterEqual(calls, 2)
        self.assertEqual(self.show("dev/index.html"), "independent DEV")
        self.assertIn("Model 502", self.show("test/index.html"))

    def test_reopened_review_is_not_deleted(self):
        self.prs[501]["state"] = "closed"
        calls = 0

        def reopen(number):
            nonlocal calls
            if number == 501:
                calls += 1
                if calls == 2:
                    self.prs[501]["state"] = "open"
            return self.prs[number]

        _, retired = self.sync(get=reopen)
        self.assertEqual(retired, ())
        self.assertIn("Model 501", self.show("test/index.html"))
        self.assertEqual(self.show("test/pr-501/index.html"), "review 501")


if __name__ == "__main__":
    unittest.main()
