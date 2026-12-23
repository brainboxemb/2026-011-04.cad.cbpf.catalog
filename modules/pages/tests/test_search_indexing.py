"""Check the Googlebot policy for each catalog publication scope."""
from pathlib import Path
from xml.etree import ElementTree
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


    @unittest.skipUnless(shutil.which("hugo"), "Hugo not installed")
    def test_compact_sitemap_preserves_html(self):
        for scope in ("main", "dev", "exp", "test"):
            with self.subTest(scope=scope), tempfile.TemporaryDirectory() as tmp:
                site = Path(tmp)
                base = "https://brainboxemb.github.io/catalog/"
                if scope != "main":
                    base += scope + "/"
                (site / "hugo.toml").write_text(
                    f'baseURL = "{base}"\n[params]\nbuildScope = "{scope}"\n'
                )
                layouts = site / "layouts"
                layouts.mkdir()
                for name in ("home.html", "page.html", "section.html", "taxonomy.html", "term.html"):
                    (layouts / name).write_text("<html><body>{{ .Title }}</body></html>")
                for name in (
                    "models/_index.md",
                    "models/box.md",
                    "models/group/_index.md",
                    "models/group/part.md",
                    "architecture.md",
                ):
                    page = site / "content" / name
                    page.parent.mkdir(parents=True, exist_ok=True)
                    page.write_text("---\ntitle: Fixture\n---\nContent.\n")
                (site / "content/models/disabled.md").write_text(
                    "---\ntitle: Disabled\nsitemap:\n  disable: true\n---\n"
                )

                def render(destination):
                    subprocess.run(
                        ["hugo", "--source", str(site), "--destination", str(destination)],
                        check=True, capture_output=True,
                    )
                    root = ElementTree.parse(destination / "sitemap.xml").getroot()
                    return {
                        node.text
                        for node in root.findall(".//{http://www.sitemaps.org/schemas/sitemap/0.9}loc")
                    }

                before, after = site / "before", site / "after"
                original = render(before)
                shutil.copyfile(ROOT / "site/layouts/sitemap.xml", layouts / "sitemap.xml")
                selected = render(after)
                expected = {
                    base + route for route in (
                        "", "models/", "models/box/", "models/group/", "models/group/part/",
                    )
                }
                self.assertTrue(expected <= original)
                self.assertIn(base + "architecture/", original)
                self.assertNotIn(base + "models/disabled/", original)
                self.assertEqual(selected, expected if scope == "main" else original)
                self.assertEqual(
                    {p.relative_to(before): p.read_bytes() for p in before.rglob("*.html")},
                    {p.relative_to(after): p.read_bytes() for p in after.rglob("*.html")},
                )
