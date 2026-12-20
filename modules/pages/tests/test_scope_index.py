"""Check discoverability, lifecycle, escaping and fail-closed deletion."""
import json
from pathlib import Path
import tempfile
import unittest

from cad_model_pages.scope_index import reconcile_test, ReviewIndexError
from cad_model_pages.scope_package import RECEIPT


class ReviewIndexTests(unittest.TestCase):
    repository = "owner/catalog"

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.test = self.root / "test"
        self.test.mkdir()
        (self.root / "index.html").write_text("MAIN")
        (self.test / "legacy.txt").write_text("unmanaged")
        self.prs = {}
        for number in (501, 502):
            folder = self.test / f"pr-{number}"
            folder.mkdir()
            (folder / "index.html").write_text(f"review {number}")
            branch = f"issue/{number}"
            identity = {"scope": "test", "review": number, "source": "a" * 40,
                        "renderer": "a" * 40, "build": None, "plan_sha256": "b" * 64}
            (folder / RECEIPT).write_text(json.dumps({
                "schema": 1, "identity": identity, "source_ref": branch,
                "run": {"id": 17, "attempt": 2}}))
            self.prs[number] = {
                "number": number, "title": f"Model {number} <script>",
                "state": "open", "head": {"ref": branch, "sha": "a" * 40,
                                          "repo": {"full_name": self.repository}},
                "base": {"ref": "dev", "repo": {"full_name": self.repository}}}

    def sync(self):
        return reconcile_test(root=self.root, repository=self.repository,
                              get_review=self.prs.__getitem__)

    def test_index_links_by_title_and_marks_stale_source(self):
        self.prs[501]["head"]["sha"] = "c" * 40
        self.assertEqual(self.sync(), ())
        page = (self.test / "index.html").read_text()
        self.assertIn('href="pr-502/">Model 502 &lt;script&gt;', page)
        self.assertNotIn("<script>", page)
        self.assertIn("Older preview; new source pending", page)
        self.assertIn('<meta name="googlebot" content="noindex, follow">', page)
        self.assertEqual((self.test / "pr-501/index.html").read_text(), "review 501")
        self.assertEqual((self.root / "index.html").read_text(), "MAIN")
        self.assertEqual(self.sync(), ())

    def test_closed_review_removed_even_if_source_branch_deleted(self):
        self.prs[501]["state"] = "closed"
        self.prs[501]["head"]["repo"] = None
        unmanaged = self.test / "pr-999"
        unmanaged.mkdir()
        (unmanaged / "index.html").write_text("unmanaged")
        self.assertEqual(self.sync(), (501,))
        self.assertFalse((self.test / "pr-501").exists())
        self.assertTrue(unmanaged.exists())
        self.assertTrue((self.test / "pr-502/index.html").exists())
        self.assertNotIn("pr-501/", (self.test / "index.html").read_text())
        self.assertEqual((self.test / "legacy.txt").read_text(), "unmanaged")

    def test_api_failure_or_wrong_identity_cannot_remove_anything(self):
        self.prs[501]["state"] = "closed"
        self.prs[502]["number"] = 999
        with self.assertRaises(ReviewIndexError):
            self.sync()
        self.assertTrue((self.test / "pr-501").exists())
        self.assertFalse((self.test / "index.html").exists())

    def test_no_reviews_has_a_landing_page(self):
        for pr in self.prs.values():
            pr["state"] = "closed"
        self.assertEqual(self.sync(), (501, 502))
        self.assertIn("No published active reviews", (self.test / "index.html").read_text())


if __name__ == "__main__":
    unittest.main()
