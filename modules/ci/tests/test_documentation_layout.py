"""Keep catalog documentation in its agreed locations."""

from pathlib import Path
import re
import subprocess
import unittest
from urllib.parse import unquote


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

    def test_no_live_links_to_retired_documentation(self):
        # Historical links at immutable Git revisions are evidence, not live paths.
        retired = {
            "docs/ci.md", "docs/manual.md", "docs/verification.md",
            "docs/model-verification.md", "docs/migration-history.md",
            "docs/handoff.md", "docs/plan.md", "modules/build/process-reuse.md",
        }
        def obsolete(path):
            return path in retired or path.startswith(("docs/changes/", "docs/audits/"))

        tracked = subprocess.check_output(
            ["git", "ls-files", "-z", "--", "*.md"], cwd=ROOT
        ).decode("utf-8").split("\0")
        failures = []
        for name in filter(None, tracked):
            file = ROOT / name
            content = file.read_text(encoding="utf-8")
            for href in re.findall(r"\]\(([^)\s]+)\)", content):
                target = href.split("#", 1)[0]
                if not target:
                    continue
                live = re.match(
                    r"https://github\.com/brainboxemb/2026-011-04\.cad\.cbpf\.catalog/"
                    r"(?:blob|tree)/(?:dev|main)/(.*)", target
                )
                if live:
                    if obsolete(unquote(live.group(1))):
                        failures.append(f"{name}: {href}")
                    continue
                if target.startswith(("http:", "https:", "mailto:", "/")):
                    continue
                try:
                    path = (file.parent / unquote(target)).resolve().relative_to(ROOT)
                except ValueError:
                    continue
                if obsolete(path.as_posix()):
                    failures.append(f"{name}: {href}")
        self.assertFalse(failures, "\n".join(failures))

    def test_current_model_document_links(self):
        for file in sorted((ROOT / "models").rglob("*.md")):
            content = file.read_text(encoding="utf-8")
            for href in re.findall(r"\]\(([^)\s]+)\)", content):
                target = href.split("#", 1)[0]
                if not target or target.startswith(("http:", "https:", "mailto:", "/")):
                    continue
                with self.subTest(path=file.relative_to(ROOT).as_posix(), target=href):
                    self.assertTrue((file.parent / unquote(target)).exists(), href)

    def test_no_model_history_pointer_files(self):
        for file in sorted((ROOT / "models").rglob("*.md")):
            content = file.read_text(encoding="utf-8").lstrip()
            with self.subTest(path=file.relative_to(ROOT).as_posix()):
                self.assertFalse(content.startswith((
                    "# Historical qualification\n",
                    "# Historical verification\n",
                    "# Superseded documentation location\n",
                )))
