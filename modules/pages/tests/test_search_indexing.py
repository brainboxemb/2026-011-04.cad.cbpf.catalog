"""Check the Googlebot policy for each catalog publication scope."""
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[3]
DIRECTIVE = '<meta name="googlebot" content="noindex, follow">'


class SearchIndexingTests(unittest.TestCase):
    @unittest.skipUnless(shutil.which("hugo"), "Hugo not installed")
    def test_scope_controls_googlebot_meta(self):
        with tempfile.TemporaryDirectory() as tmp:
            site = Path(tmp)
            partial = site / "layouts/_partials/custom/head-end.html"
            partial.parent.mkdir(parents=True)
            shutil.copyfile(ROOT / "site/layouts/_partials/custom/head-end.html", partial)
            (site / "layouts/home.html").write_text(
                '<html><head>{{ partial "custom/head-end.html" . }}</head><body>Home</body></html>'
            )
            (site / "layouts/page.html").write_text(
                '<html><head>{{ partial "custom/head-end.html" . }}</head><body>Model</body></html>'
            )
            (site / "content").mkdir()
            (site / "content/model.md").write_text('---\ntitle: Model\n---\nModel content.')
            for scope in ("main", "dev", "exp", "test"):
                with self.subTest(scope=scope):
                    (site / "hugo.toml").write_text(f'[params]\nbuildScope = "{scope}"\n')
                    subprocess.run(["hugo", "--source", str(site)], check=True, capture_output=True)
                    for relative in ("index.html", "model/index.html"):
                        page = (site / "public" / relative).read_text()
                        self.assertEqual(page.count(DIRECTIVE), 0 if scope == "main" else 1)
