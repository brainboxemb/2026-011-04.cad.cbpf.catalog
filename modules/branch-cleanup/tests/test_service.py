import unittest

from cad_model_branch_cleanup.github import GitHubError

from cad_model_branch_cleanup.config import CleanupConfig
from cad_model_branch_cleanup.service import inventory, post_merge_cleanup, retirement_request, retire, sweep


CONFIG = CleanupConfig(stable="main", development="dev",
                       temporary_prefixes=("issue/", "fix/", "docs/"))


class FakeClient:
    repository = "owner/catalog"

    def __init__(self):
        self.deleted = []
        self.archived = {}
        self.open_base = set()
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

    def has_open_base_pr(self, branch):
        return branch in self.open_base

    def archive_branch(self, branch, sha):
        self.delete_branch(branch, sha)
        tag = f"archive/branches/{branch}/{sha}"
        self.archived[branch] = (sha, tag)
        return tag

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
        self.assertEqual(sweep(client, config=CONFIG), ("docs/done", "issue/done", "issue/rejected"))
        self.assertEqual(client.deleted, ["docs/done", "issue/done", "issue/rejected"])
        self.assertIn("issue/rejected", client.archived)
        self.assertIn("issue/no-pr", client.heads)
        self.assertIn("issue/reused", client.heads)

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
        self.assertEqual(sweep(client, config=CONFIG), ("docs/done", "issue/rejected"))
        self.assertIn("issue/done", client.heads)

    def test_integrated_only_sweep_retains_unmerged_work(self):
        client = FakeClient()
        self.assertEqual(sweep(client, config=CONFIG, archive_rejected=False),
                         ("docs/done", "issue/done"))
        self.assertIn("issue/rejected", client.heads)
        self.assertFalse(client.archived)
        self.assertEqual(sweep(client, config=CONFIG, archive_rejected=False), ())
        self.assertEqual(sweep(client, config=CONFIG), ("issue/rejected",))
        self.assertEqual(sweep(client, config=CONFIG), ())

    def test_open_base_is_protected(self):
        client = FakeClient()
        client.open_base.add("issue/rejected")
        self.assertEqual(sweep(client, config=CONFIG), ("docs/done", "issue/done"))
        self.assertIn("issue/rejected", client.heads)
        with self.assertRaises(GitHubError):
            retire(client, body="/retire-branches\nissue/rejected " + "a" * 40,
                   config=CONFIG)
        self.assertNotIn("issue/rejected", client.archived)

    def test_explicit_no_pr_and_advanced_retirement(self):
        client = FakeClient()
        body = "/retire-branches\nissue/no-pr " + "a" * 40 + "\nissue/reused " + "a" * 40
        self.assertEqual(retire(client, body=body, config=CONFIG),
                         ("issue/no-pr", "issue/reused"))
        self.assertEqual(retire(client, body=body, config=CONFIG), ())
        self.assertEqual(set(client.archived), {"issue/no-pr", "issue/reused"})

    def test_stale_and_open_refused(self):
        client = FakeClient()
        for branch, sha in (("issue/no-pr", "b"), ("fix/open", "a")):
            with self.assertRaises(GitHubError):
                retire(client, body=f"/retire-branches\n{branch} " + sha * 40,
                       config=CONFIG)
        self.assertFalse(client.deleted)

    def test_bad_request_validated_before_writes(self):
        client = FakeClient()
        for invalid in ("main " + "a" * 40, "release-exp " + "a" * 40,
                        "issue/no-pr invalid", "issue/no-pr " + "a" * 40):
            with self.assertRaises(ValueError):
                retire(client, body="/retire-branches\nissue/no-pr " + "a" * 40
                       + "\n" + invalid, config=CONFIG)
        self.assertFalse(client.deleted)

    def test_advanced_closed_head_kept_until_explicit_retirement(self):
        client = FakeClient()
        client.heads["issue/rejected"] = "b" * 40
        self.assertEqual(sweep(client, config=CONFIG), ("docs/done", "issue/done"))
        self.assertIn("issue/rejected", client.heads)
        self.assertEqual(retire(client, body="/retire-branches\nissue/rejected " + "b" * 40,
                                config=CONFIG), ("issue/rejected",))

    def test_sweep_continues_after_archive_failure(self):
        client = FakeClient()
        original = client.delete_branch
        def delete(branch, sha):
            if branch == "docs/done":
                raise GitHubError("ref rejected")
            original(branch, sha)
        client.delete_branch = delete
        rows = []
        with self.assertRaises(GitHubError):
            sweep(client, config=CONFIG, report=rows.append)
        self.assertIn("docs/done", client.heads)
        self.assertIn("issue/rejected", client.archived)
        self.assertTrue(any(row["status"] == "failed" for row in rows))


if __name__ == "__main__":
    unittest.main()
