"""Keep catalog documentation in its agreed locations."""

from pathlib import Path
import re
import unittest


ROOT = Path(__file__).resolve().parents[3]
DOCS = ROOT / "docs"


class DocumentationLayoutTests(unittest.TestCase):
    def test_only_dhf_and_notes_below_docs(self):
        self.assertEqual({p.name for p in DOCS.iterdir()}, {"dhf", "notes"})
        self.assertTrue(all(p.is_dir() for p in DOCS.iterdir()))

    def test_current_guidance_links(self):
        paths = (
            "README.md",
            "AGENTS.md",
            "docs/dhf/README.md",
            "docs/notes/plan.md",
            "docs/dhf/architecture/development-policy.md",
            "docs/dhf/architecture/manual.md",
            "docs/dhf/architecture/ci.md",
            "docs/dhf/architecture/verification.md",
            "docs/dhf/architecture/verification-strategy.md",
        )
        for path in paths:
            file = ROOT / path
            self.assertTrue(file.is_file(), path)
            for href in re.findall(r"\]\(([^)\s]+)\)", file.read_text(encoding="utf-8")):
                if href.startswith(("http:", "https:", "#", "mailto:", "/")):
                    continue
                target = href.split("#", 1)[0]
                with self.subTest(path=path, target=target):
                    self.assertTrue((file.parent / target).exists(), href)

    def test_numbered_change_index(self):
        directory = DOCS / "dhf" / "changes"
        records = {p.name for p in directory.glob("[0-9][0-9][0-9][0-9]-*.md")}
        links = set(re.findall(r"\]\(([0-9]{4}-[^)]+\.md)\)",
                               (directory / "README.md").read_text(encoding="utf-8")))
        self.assertEqual(records, links)
