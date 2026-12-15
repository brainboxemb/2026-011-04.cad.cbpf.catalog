from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from cad_model_build.config import BuildConfigError, ForgePin
from cad_model_build.forge import build_wheel


class ForgeBuildTests(unittest.TestCase):
    @patch("cad_model_build.forge.subprocess.run")
    def test_rejects_non_cbpf_or_mutable_pins_before_install(self, run):
        with tempfile.TemporaryDirectory() as tmp:
            for pin in (
                ForgePin("brainboxemb/lib.py.solidcraft.forge", "v0.15.0"),
                ForgePin("brainboxemb/lib.py.cad.cbpf", "dev", "step0107"),
                ForgePin("brainboxemb/lib.py.cad.cbpf", "a" * 40),
            ):
                with self.subTest(pin=pin), self.assertRaises(BuildConfigError):
                    build_wheel(pin, Path(tmp))
        run.assert_not_called()

    @patch("cad_model_build.forge.subprocess.run")
    def test_snapshot_wheel_uses_exact_commit_and_root_package(self, run):
        with tempfile.TemporaryDirectory() as tmp:
            directory = Path(tmp)
            ref = "a" * 40
            def fake_run(command, **_kwargs):
                self.assertEqual(command[-1], f"git+https://github.com/brainboxemb/lib.py.cad.cbpf.git@{ref}")
                (directory / "cbpf-0.1.0-py3-none-any.whl").touch()
            run.side_effect = fake_run
            wheel = build_wheel(
                ForgePin("brainboxemb/lib.py.cad.cbpf", ref, "step0107"),
                directory,
            )
            self.assertTrue(wheel.name.startswith("cbpf-"))

    @patch("cad_model_build.forge.subprocess.run")
    def test_cbpf_wheel_rejects_previous_forge_distribution(self, run):
        with tempfile.TemporaryDirectory() as tmp:
            directory = Path(tmp)

            def fake_run(command, **_kwargs):
                (directory / "forge_dev-0.1.0-py3-none-any.whl").touch()

            run.side_effect = fake_run
            with self.assertRaisesRegex(RuntimeError, "expected one CBPF wheel"):
                build_wheel(
                    ForgePin("brainboxemb/lib.py.cad.cbpf", "a" * 40, "step0107"),
                    directory,
                )


if __name__ == "__main__":
    unittest.main()
