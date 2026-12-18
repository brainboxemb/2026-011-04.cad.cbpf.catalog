"""Test the Actions release boundary without making a real release."""
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from cad_model_build.release import ReleaseError
from cad_model_ci.release_workflow import run


class ReleaseWorkflowTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.main, self.build, self.release = "a"*40, "b"*40, "c"*40
        self.env = {
            "MAIN_SHA": self.main, "MODEL_OWNER": "box", "RELEASE_VERSION": "1.0.0",
            "GITHUB_REPOSITORY": "owner/repo", "GITHUB_OUTPUT": str(self.root / "output"),
            "GITHUB_STEP_SUMMARY": str(self.root / "summary"), "RUNNER_TEMP": str(self.root),
            "SELECTED_SOURCE": self.main, "SELECTED_BUILD": self.build,
            "EXPECTED_RELEASE": self.release,
        }
        git = patch("cad_model_ci.release_workflow._git",
                    return_value=self.main.encode()+b"\n")
        self.git = git.start()
        self.addCleanup(git.stop)

    def test_preflight_validates_identity_and_exports_exact_pair(self):
        with patch("cad_model_ci.release_workflow.prepare_selected_release",
                   return_value={"source_sha": self.main, "build_sha": self.build,
                                 "owner": "box", "version": "1.0.0",
                                 "selection": "target"}) as prepare:
            run(self.root, "preflight", self.env)
            self.assertEqual((self.root / "output").read_text(),
                             f"source={self.main}\nbuild={self.build}\n")
            prepare.assert_called_once_with(repo=self.root, expected_main=self.main,
                                            owner_id="box", version="1.0.0", selection="target")
            prepare.return_value["source_sha"] = self.release
            with self.assertRaisesRegex(ReleaseError, "selection differs"):
                run(self.root, "preflight", self.env)
            self.assertEqual((self.root / "output").read_text(),
                             f"source={self.main}\nbuild={self.build}\n")

    def test_explicit_family_selection_is_bound_to_preflight(self):
        with patch("cad_model_ci.release_workflow.prepare_selected_release",
                   return_value={"source_sha": self.main, "build_sha": self.build,
                                 "owner": "box", "version": "1.0.0",
                                 "selection": "family"}) as prepare:
            run(self.root, "preflight", {**self.env, "RELEASE_SELECTION": "family"})
            self.assertEqual(prepare.call_args.kwargs["selection"], "family")
            with self.assertRaisesRegex(ReleaseError, "selection differs"):
                run(self.root, "preflight", self.env)
            with self.assertRaisesRegex(ReleaseError, "invalid release selection"):
                run(self.root, "preflight", {**self.env, "RELEASE_SELECTION": "anything"})

    def test_publish_refuses_moved_source_before_writing(self):
        with patch("cad_model_ci.release_workflow.publish_selected_release") as publish:
            with self.assertRaisesRegex(ReleaseError, "source differs"):
                run(self.root, "publish", {**self.env, "SELECTED_SOURCE": self.release})
            publish.assert_not_called()
            self.assertFalse((self.root / "output").exists())
            self.git.assert_called_once_with(self.root, "rev-parse", "HEAD")

    def test_publish_outputs_only_exact_commit_and_summary(self):
        with patch("cad_model_ci.release_workflow.publish_selected_release",
                   return_value=self.release) as publish:
            run(self.root, "publish", self.env)
            publish.assert_called_once_with(repo=self.root, expected_main=self.main,
                                            owner_id="box", version="1.0.0",
                                            expected_build=self.build, selection="target")
            self.assertEqual((self.root / "output").read_text(), f"commit={self.release}\n")
            self.assertIn(f"/tree/{self.release}/models/box/1.0.0",
                          (self.root / "summary").read_text())

    def test_distribution_retains_manual_freshness_and_automatic_identity(self):
        with (patch("cad_model_ci.release_workflow.github_service") as service,
              patch("cad_model_ci.release_workflow.distribute",
                    return_value={"commit": self.release, "tag": "cad-box-v1.0.0",
                                  "asset": "box-1.0.0.zip"}) as distribute):
            with self.assertRaisesRegex(ReleaseError, "MAIN changed"):
                run(self.root, "distribute", self.env)
            distribute.assert_not_called()
            self.git.side_effect = [self.main.encode()+b"\n",
                                    f"{self.main}\trefs/heads/main\n".encode()]
            run(self.root, "distribute", self.env)
            distribute.assert_called_once_with(repo=self.root, owner="box", version="1.0.0",
                                               service=service.return_value, expected_release=None)
            self.git.side_effect = None
            self.git.return_value = self.main.encode()+b"\n"
            distribute.reset_mock()
            with self.assertRaises(ReleaseError):
                run(self.root, "distribute-published", {**self.env, "EXPECTED_RELEASE": ""})
            distribute.assert_not_called()
            run(self.root, "distribute-published", self.env)
            self.assertEqual(distribute.call_args.kwargs["expected_release"], self.release)
            self.assertIn("/releases/download/cad-box-v1.0.0/box-1.0.0.zip",
                          (self.root / "summary").read_text())

    def test_all_commands_refuse_wrong_checkout_before_policy(self):
        self.git.return_value = self.build.encode()
        for command in ("preview", "preflight", "publish", "distribute", "distribute-published"):
            with self.subTest(command=command), self.assertRaisesRegex(ReleaseError, "checkout differs"):
                run(self.root, command, self.env)
        self.assertFalse((self.root / "summary").exists())
        self.assertFalse((self.root / "output").exists())


if __name__ == "__main__":
    unittest.main()
