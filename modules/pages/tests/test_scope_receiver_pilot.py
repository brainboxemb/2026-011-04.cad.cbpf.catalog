import unittest

from cad_model_pages.scope_receiver_pilot import wait_for_ci


class ScopeReceiverPilotTests(unittest.TestCase):
    def test_exact_run_is_selected_not_older_revision(self):
        old = {"head_sha": "b" * 40, "event": "pull_request", "status": "completed",
               "id": 10, "pull_requests": [{"number": 502}]}
        current = {**old, "head_sha": "a" * 40, "id": 11, "run_attempt": 2}
        def get(path):
            self.assertIn("head_sha=" + "a" * 40, path)
            return {"total_count": 2, "workflow_runs": [old, current]}
        result = wait_for_ci(get=get, repository="owner/catalog", renderer="a" * 40,
                             review=502)
        self.assertEqual(result["id"], 11)
        self.assertEqual(result["run_attempt"], 2)

    def test_ambiguous_or_missing_run_is_refused(self):
        row = {"head_sha": "a" * 40, "event": "pull_request", "status": "completed",
               "id": 11, "pull_requests": [{"number": 502}]}
        for rows in ([row, row], []):
            with self.assertRaises(RuntimeError):
                wait_for_ci(get=lambda p: {"total_count": len(rows), "workflow_runs": rows},
                            repository="owner/catalog", renderer="a" * 40, review=502, timeout=0)


if __name__ == "__main__":
    unittest.main()
