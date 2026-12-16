from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

from cad_model_branch_cleanup.github import GitHubClient, GitHubError, delete_with_lease


class InventoryTests(unittest.TestCase):
    def test_paginated_branches(self):
        client = GitHubClient("owner/catalog", "token")
        first = [{"name": f"issue/{i}", "commit": {"sha": "a" * 40}}
                 for i in range(100)]
        last = [{"name": "issue/100", "commit": {"sha": "b" * 40}}]
        with patch.object(client, "_request", side_effect=[first, last]) as fetch:
            rows = client.branch_heads()
        self.assertEqual(len(rows), 101)
        self.assertEqual(rows["issue/100"], "b" * 40)
        self.assertEqual(fetch.call_args_list[1].args[0], "branches?per_page=100&page=2")

    def test_duplicate_inventory_fails_closed(self):
        client = GitHubClient("owner/catalog", "token")
        first = [{"name": f"issue/{i}", "commit": {"sha": "a" * 40}}
                 for i in range(100)]
        with patch.object(client, "_request", side_effect=[first, [first[0]]]):
            with self.assertRaises(GitHubError):
                client.branch_heads()


class GitLeaseTests(unittest.TestCase):
    def git(self, root, *args):
        return subprocess.check_output(["git", "-C", str(root), *args],
                                       stderr=subprocess.DEVNULL, text=True).strip()

    def test_moved_branch_is_not_deleted(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            remote, repo = root / "remote.git", root / "repo"
            self.git(root, "init", "--bare", str(remote))
            self.git(root, "init", "-b", "issue/work", str(repo))
            self.git(repo, "config", "user.name", "Test")
            self.git(repo, "config", "user.email", "test@example.invalid")
            self.git(repo, "remote", "add", "origin", str(remote))
            self.git(repo, "commit", "--allow-empty", "-m", "original")
            old = self.git(repo, "rev-parse", "HEAD")
            self.git(repo, "push", "origin", "issue/work")
            self.git(repo, "commit", "--allow-empty", "-m", "advanced")
            new = self.git(repo, "rev-parse", "HEAD")
            self.git(repo, "push", "origin", "issue/work")
            with self.assertRaises(GitHubError):
                delete_with_lease(repo, "issue/work", old)
            self.assertEqual(self.git(remote, "rev-parse", "refs/heads/issue/work"), new)
            delete_with_lease(repo, "issue/work", new)
            self.assertEqual(self.git(remote, "for-each-ref", "refs/heads/issue/work"), "")


if __name__ == "__main__":
    unittest.main()
