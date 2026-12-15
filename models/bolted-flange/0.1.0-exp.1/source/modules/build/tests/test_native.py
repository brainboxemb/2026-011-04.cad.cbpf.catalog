import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from cad_model_build.native import pull_runtime, run_native_batch


class NativeBatchTests(unittest.TestCase):
    @patch("cad_model_build.native.subprocess.run")
    def test_non_empty_batch_uses_one_docker_run(self, run):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            output = root / "build/dev"
            output.mkdir(parents=True)
            plan = output / "build-plan.json"
            plan.write_text("{}\n", encoding="utf-8")
            wheel_dir = root / "forge"
            wheel_dir.mkdir()
            wheel = wheel_dir / "scpf-0.14.0-py3-none-any.whl"
            wheel.write_text("", encoding="utf-8")

            tag = "ghcr.io/brainboxemb/cad-solidcraft:v0.3.5"
            image_id = "sha256:" + "a" * 64
            digest = "ghcr.io/brainboxemb/cad-solidcraft@sha256:" + "b" * 64
            run.return_value.stdout = json.dumps({"id": image_id, "repo_digests": [digest]})
            identity = pull_runtime(root, tag)
            self.assertEqual(identity, {"id": image_id, "repo_digests": [digest]})
            run_native_batch(
                repo=root,
                output_root=output,
                plan_path=plan,
                forge_wheel=wheel,
                image_id=identity["id"],
                solidcraft_version="0.48.1",
            )

            commands = [call.args[0] for call in run.call_args_list]
            docker_runs = [
                command for command in commands
                if command[:2] == ["docker", "run"]
            ]
            self.assertEqual(len(docker_runs), 1)
            self.assertEqual(commands[0], ["docker", "pull",
                "ghcr.io/brainboxemb/cad-solidcraft:v0.3.5"])
            self.assertEqual(len(commands), 3)
            self.assertEqual(commands[1][:3], ["docker", "image", "inspect"])
            self.assertEqual(commands[1][-1], tag)
            self.assertIn("--pull=never", docker_runs[0])
            self.assertIn(image_id, docker_runs[0])
            self.assertNotIn(tag, docker_runs[0])
            if os.name == "posix":
                user_index = docker_runs[0].index("--user")
                self.assertEqual(docker_runs[0][user_index + 1], f"{os.getuid()}:{os.getgid()}")
                self.assertIn("HOME=/tmp", docker_runs[0])
            else:
                self.assertNotIn("--user", docker_runs[0])
            self.assertIn("EXPECTED_SOLIDCRAFT_VERSION=0.48.1", docker_runs[0])
            self.assertIn("CBPF_SOLIDCRAFT_ALLOWED_PATHS=", docker_runs[0])
            run.reset_mock()
            run_native_batch(
                repo=root, output_root=output, plan_path=plan,
                forge_wheel=wheel, image_id=image_id,
                solidcraft_version="0.57.0", allowed_paths=("/usr/share/fonts",),
            )
            command = run.call_args.args[0]
            self.assertIn("CBPF_SOLIDCRAFT_ALLOWED_PATHS=/usr/share/fonts", command)
            self.assertNotIn("--allow-any-path", command)
            run.reset_mock()
            with self.assertRaisesRegex(ValueError, "unapproved"):
                run_native_batch(
                    repo=root, output_root=output, plan_path=plan,
                    forge_wheel=wheel, image_id=image_id, solidcraft_version="0.57.0",
                    allowed_paths=("/",),
                )
            run.assert_not_called()
            with self.assertRaisesRegex(ValueError, "immutable local image ID"):
                run_native_batch(
                    repo=root, output_root=output, plan_path=plan,
                    forge_wheel=wheel, image_id=tag, solidcraft_version="0.57.0")
            run.assert_not_called()

    @patch("cad_model_build.native.subprocess.run")
    def test_invalid_image_inspection_is_rejected(self, run):
        for identity in (
                {}, [], {"id": "tag", "repo_digests": []},
                {"id": "sha256:" + "a" * 64, "repo_digests": ["tag"]}):
            run.return_value.stdout = json.dumps(identity)
            with self.subTest(identity=identity), self.assertRaisesRegex(
                    RuntimeError, "Invalid Docker image"):
                pull_runtime(Path("."), "runtime:tag")

    @patch("cad_model_build.native.subprocess.run")
    def test_missing_repository_digest_is_not_invented(self, run):
        image_id = "sha256:" + "a" * 64
        run.return_value.stdout = json.dumps({"id": image_id, "repo_digests": None})
        self.assertEqual(pull_runtime(Path("."), "runtime:tag"),
                         {"id": image_id, "repo_digests": []})


if __name__ == "__main__":
    unittest.main()
