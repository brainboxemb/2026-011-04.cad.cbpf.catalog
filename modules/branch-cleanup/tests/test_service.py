import unittest

from cad_model_branch_cleanup.config import CleanupConfig
from cad_model_branch_cleanup.service import inventory, post_merge_cleanup, sweep


CONFIG = CleanupConfig(stable="main", development="dev",
                       temporary_prefixes=("issue/", "fix/", "docs/"))


class FakeClient:
    repository = "owner/catalog"

    def __init__(self):
        self.deleted = []
        self.heads = {branch: "a" * 40 for branch in (
            "main", "dev", "exp", "build", "gh-pages", "issue/done", "fix/open",
            "docs/done", "issue/reused", "issue/rejected", "issue/no-pr")}

    def branch_heads(self):
        return dict(self.heads)

    def branch_head(self, branch):
        return self.heads.get(branch)

    def pull_requests(self, branch):
        names = {"issue/done": 1, "fix/open": 2, "docs/done": 3,
                 "issue/reused": 4, "issue/rejected": 5}
        if branch not in names:
            return []
        return [{"number": names[branch], "state": "open" if branch == "fix/open" else "closed",
                 "merged_at": None if branch in {"fix/open", "issue/rejected"} else "date",
                 "head": {"sha": "b" * 40 if branch == "issue/reused" else "a" * 40,
                          "repo": {"full_name": self.repository}},
                 "base": {"ref": "main" if branch == "docs/done" else "dev"}}]

    def delete_branch(self, branch, sha):
        if self.heads[branch] != sha:
            raise RuntimeError("lease rejected")
        self.deleted.append(branch)
        del self.heads[branch]


class ServiceTests(unittest.TestCase):
    def test_inventory_and_sweep(self):
        client = FakeClient()
        rows = {r["branch"]: r["status"] for r in inventory(client, config=CONFIG)}
        self.assertEqual(rows, {"docs/done": "integrated", "fix/open": "active",
                                "issue/done": "integrated", "issue/no-pr": "no-pr",
                                "issue/rejected": "closed-unmerged",
                                "issue/reused": "advanced-or-reused"})
        self.assertFalse(client.deleted)
        self.assertEqual(sweep(client, config=CONFIG), ("docs/done", "issue/done"))
        self.assertEqual(client.deleted, ["docs/done", "issue/done"])

    def test_post_merge_requires_exact_head_and_no_open_pr(self):
        client = FakeClient()
        def run(head, sha):
            return post_merge_cleanup(client, head=head, head_sha=sha, base="dev",
                                      same_repository=True, merged=True, config=CONFIG)
        self.assertFalse(run("issue/done", "b" * 40))
        self.assertFalse(run("fix/open", "a" * 40))
        self.assertTrue(run("issue/done", "a" * 40))
        self.assertEqual(client.deleted, ["issue/done"])

    def test_branch_moves_after_inventory(self):
        client = FakeClient()
        original = client.branch_head
        client.branch_head = lambda name: "b" * 40 if name == "issue/done" else original(name)
        self.assertEqual(sweep(client, config=CONFIG), ("docs/done",))
        self.assertIn("issue/done", client.heads)


if __name__ == "__main__":
    unittest.main()
