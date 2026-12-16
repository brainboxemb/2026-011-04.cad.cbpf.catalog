"""Verify the model license panel against exact Git source revisions."""
import json
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

from cad_model_pages.license_policy import read_license_policy
from cad_model_pages.verify import PagesVerificationError


ROOT = Path(__file__).resolve().parents[3]


class LicensePolicyTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.repo = self.root / "source"
        self.repo.mkdir()
        self.git("init", "-b", "main")
        self.git("config", "user.name", "License test")
        self.git("config", "user.email", "test@example.invalid")
        self.git("commit", "--allow-empty", "-m", "historical source")
        self.historical = self.git("rev-parse", "HEAD")
        for name in ("LICENSE.md", "LICENSE.policy.json"):
            shutil.copyfile(ROOT / name, self.repo / name)
        self.git("add", ".")
        self.git("commit", "-m", "record scoped policy")
        self.current = self.git("rev-parse", "HEAD")

    def git(self, *args):
        return subprocess.run(["git", "-C", str(self.repo), *args], check=True,
                              capture_output=True, text=True).stdout.strip()

    def test_exact_revision_and_historical_absence(self):
        expected = json.loads((ROOT / "LICENSE.policy.json").read_text())
        self.assertEqual(read_license_policy(self.repo, self.historical), {})
        self.assertEqual(read_license_policy(self.repo, self.current), expected)
        (self.repo / "LICENSE.policy.json").write_text("{}")
        self.assertEqual(read_license_policy(self.repo, self.current), expected)
        self.assertEqual(read_license_policy(self.repo, self.historical), {})

    def test_missing_notice_and_mismatched_terms_refused(self):
        (self.repo / "LICENSE.md").unlink()
        self.git("add", "-A")
        self.git("commit", "-m", "remove notice")
        with self.assertRaisesRegex(PagesVerificationError, "incomplete"):
            read_license_policy(self.repo, self.git("rev-parse", "HEAD"))
        shutil.copyfile(ROOT / "LICENSE.md", self.repo / "LICENSE.md")
        policy = json.loads((self.repo / "LICENSE.policy.json").read_text())
        policy["designs"]["spdx"] = "MIT"
        (self.repo / "LICENSE.policy.json").write_text(json.dumps(policy))
        self.git("add", "-A")
        self.git("commit", "-m", "invalid policy")
        with self.assertRaisesRegex(PagesVerificationError, "invalid scoped"):
            read_license_policy(self.repo, self.git("rev-parse", "HEAD"))

    @unittest.skipUnless(shutil.which("hugo"), "Hugo not installed")
    def test_hugo_attribution_uses_source_revision_and_scoped_terms(self):
        site = self.root / "hugo"
        (site / "layouts/partials/cad").mkdir(parents=True)
        (site / "data/cad").mkdir(parents=True)
        (site / "hugo.toml").write_text(
            f'[params]\ncadSourceRepository = "owner/catalog"\nsourceRef = "{self.current}"\n')
        shutil.copyfile(ROOT / "site/layouts/partials/cad/model-license.html",
                        site / "layouts/partials/cad/model-license.html")
        (site / "layouts/home.html").write_text(
            '{{ partial "cad/model-license.html" (dict "Params" (dict "cadRoot" "basic/box")) }}')
        data = site / "data/cad/license_policy.json"
        data.write_text(json.dumps(read_license_policy(self.repo, self.current)))
        subprocess.run(["hugo", "--source", str(site)], check=True, capture_output=True)
        page = (site / "public/index.html").read_text()
        self.assertIn("CC-BY-NC-SA-4.0", page)
        self.assertIn("https://creativecommons.org/licenses/by-nc-sa/4.0/", page)
        self.assertIn("https://opensource.org/license/mit", page)
        self.assertIn(f"/tree/{self.current}/models/basic/box", page)
        self.assertIn(f"/blob/{self.current}/LICENSE.md", page)
        self.assertIn("brainboxemb", page)
        self.assertIn("Third-party", page)
        data.write_text("{}")
        subprocess.run(["hugo", "--source", str(site)], check=True, capture_output=True)
        self.assertNotIn("License and attribution", (site / "public/index.html").read_text())


if __name__ == "__main__":
    unittest.main()
