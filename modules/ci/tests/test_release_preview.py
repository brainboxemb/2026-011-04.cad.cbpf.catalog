"""Real Git witnesses for automatic release identity and deterministic archives."""
import json
from pathlib import Path
import subprocess
import tempfile
import unittest
from zipfile import ZipFile

import yaml

from cad_model_build.release import ReleaseError
from cad_model_ci.release_preview import resolve_main, require_unchanged, write_zip, prepare_preview


class PreviewIdentityTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        self.repo = self.root / "repo"
        self.repo.mkdir()
        self.git("init", "-b", "main")
        self.git("config", "user.name", "Release Test")
        self.git("config", "user.email", "release@example.invalid")
        (self.repo / "source.py").write_text("# main\n")
        self.main = self.commit("main")
        self.git("switch", "--orphan", "build")
        (self.repo / "main").mkdir()
        self.plan = {"namespace": "main", "source_ref": "main", "source_sha": self.main}
        (self.repo / "main/completed-build-plan.json").write_text(json.dumps(self.plan))
        self.build = self.commit("main output")
        remote = self.root / "remote.git"
        subprocess.check_call(["git", "init", "--bare", str(remote)],
                              stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        self.git("remote", "add", "origin", str(remote))
        self.git("push", "origin", "main", "build")

    def git(self, *args):
        return subprocess.check_output(["git", "-C", str(self.repo), *args],
                                       stderr=subprocess.STDOUT).decode().strip()

    def commit(self, msg):
        self.git("add", "-A")
        self.git("commit", "-m", msg)
        return self.git("rev-parse", "HEAD")

    def test_sibling_publication_does_not_change_release_identity(self):
        initial = resolve_main(self.repo, self.main)
        self.assertEqual(initial[:2], (self.main, self.build))
        (self.repo / "dev").mkdir()
        (self.repo / "dev/output").write_text("unrelated")
        self.commit("dev output")
        self.git("push", "origin", "build")
        refs = self.git("show-ref")
        self.assertEqual(resolve_main(self.repo, self.main), initial)
        require_unchanged(self.repo, initial[0], initial[2])
        self.assertEqual(self.git("show-ref"), refs)
        self.assertEqual(self.git("status", "--porcelain"), "")

    def test_shallow_main_restores_exact_build_history_without_other_refs(self):
        (self.repo / "dev").mkdir()
        (self.repo / "dev/output").write_text("unrelated sibling scope")
        self.commit("dev output")
        self.git("push", "origin", "build")
        self.git("switch", "--orphan", "gh-pages")
        (self.repo / "page").write_text("unrelated website")
        other = self.commit("website")
        self.git("push", "origin", "gh-pages")
        shallow = self.root / "shallow"
        shallow.mkdir()

        def git(*args):
            return subprocess.check_output(["git", "-C", str(shallow), *args],
                                           stderr=subprocess.STDOUT).decode().strip()

        git("init")
        git("remote", "add", "origin", (self.root / "remote.git").as_uri())
        git("fetch", "--depth=1", "--no-tags", "origin", self.main)
        git("checkout", "--detach", self.main)
        self.assertEqual(git("rev-parse", "--is-shallow-repository"), "true")
        selected = resolve_main(shallow, self.main)
        self.assertEqual(selected[:2], (self.main, self.build))
        self.assertEqual(git("rev-parse", "--is-shallow-repository"), "false")
        self.assertEqual(git("rev-parse", "HEAD"), self.main)
        self.assertNotEqual(subprocess.run(
            ["git", "-C", str(shallow), "cat-file", "-e", other+"^{commit}"],
            capture_output=True).returncode, 0)
        self.assertEqual(git("for-each-ref", "--format=%(refname)"), "")

    def test_changed_main_scope_refuses_original_preview(self):
        initial = resolve_main(self.repo, self.main)
        (self.repo / "main/output").write_text("changed")
        newer = self.commit("new main output")
        self.git("push", "origin", "build")
        with self.assertRaisesRegex(ReleaseError, "output changed"):
            require_unchanged(self.repo, initial[0], initial[2])
        self.assertEqual(resolve_main(self.repo, self.main)[1], newer)

    def test_source_advance_requires_new_request_and_matching_build(self):
        initial = resolve_main(self.repo, self.main)
        self.git("switch", "main")
        (self.repo / "source.py").write_text("# newer\n")
        newer = self.commit("new main")
        self.git("push", "origin", "main")
        with self.assertRaisesRegex(ReleaseError, "changed since"):
            resolve_main(self.repo, self.main)
        with self.assertRaisesRegex(ReleaseError, "does not match"):
            resolve_main(self.repo, newer)
        with self.assertRaisesRegex(ReleaseError, "MAIN changed during"):
            require_unchanged(self.repo, initial[0], initial[2])

    def test_version_validation_before_resolving_remote(self):
        for version in ("1.0", "01.0.0", "1.0.0-exp.1", "../1.0.0"):
            with self.subTest(version=version), self.assertRaisesRegex(ReleaseError, "version"):
                prepare_preview(repo=self.repo, expected_main=self.main,
                                owner_id="box", version=version, output=self.root / "out")


class PreviewZipTests(unittest.TestCase):
    def test_archive_has_exact_files_modes_and_stable_bytes(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            package = root / "package"
            package.mkdir()
            (package / "source").mkdir()
            script = package / "source/tool.py"
            script.write_bytes(b"print('test')\n")
            script.chmod(0o755)
            (package / "manifest.json").write_bytes(b"{}\n")
            first = write_zip(package, root / "first.zip")
            second = write_zip(package, root / "second.zip")
            self.assertEqual(first.read_bytes(), second.read_bytes())
            self.assertEqual(write_zip(package, first), first)
            with ZipFile(first) as archive:
                self.assertEqual(archive.namelist(), ["manifest.json", "source/tool.py"])
                self.assertEqual(archive.read("source/tool.py"), script.read_bytes())
                self.assertEqual(archive.getinfo("source/tool.py").external_attr >> 16, 0o100755)
                self.assertEqual(archive.getinfo("manifest.json").external_attr >> 16, 0o100644)
                self.assertIsNone(archive.testzip())
            old = first.read_bytes()
            script.write_bytes(b"changed")
            with self.assertRaisesRegex(ReleaseError, "different content"):
                write_zip(package, first)
            self.assertEqual(first.read_bytes(), old)


class PreviewWorkflowTests(unittest.TestCase):
    def test_preview_workflow_is_manual_owner_only_and_read_only(self):
        workflow = yaml.safe_load(Path(".github/workflows/release-preview.yml").read_text())
        self.assertEqual(set(workflow[True]), {"workflow_dispatch"})
        self.assertEqual(set(workflow[True]["workflow_dispatch"]["inputs"]), {"model", "version", "selection"})
        self.assertEqual(workflow["permissions"], {"contents": "read"})
        self.assertEqual(set(workflow["jobs"]), {"preview"})
        job = workflow["jobs"]["preview"]
        self.assertNotIn("permissions", job)
        for condition in ("github.event_name == 'workflow_dispatch'",
                          "github.ref == 'refs/heads/main'",
                          "github.actor == github.repository_owner",
                          "github.triggering_actor == github.repository_owner"):
            self.assertIn(condition, job["if"])
        self.assertIn("cad_model_ci.release_workflow preview", str(job["steps"]))
        self.assertEqual(job["steps"][0]["with"]["fetch-depth"], 1)
        self.assertFalse(job["steps"][0]["with"]["fetch-tags"])
        self.assertFalse(job["steps"][0]["with"]["persist-credentials"])
        self.assertIn("actions/upload-artifact", str(job["steps"]))

    def test_stable_release_workflow_is_manual_confirmed_and_owner_only(self):
        workflow = yaml.safe_load(Path(".github/workflows/release-model.yml").read_text())
        self.assertEqual(set(workflow[True]), {"workflow_dispatch"})
        inputs = workflow[True]["workflow_dispatch"]["inputs"]
        self.assertEqual(set(inputs), {"model", "version", "confirm", "selection"})
        self.assertEqual(inputs["selection"]["options"], ["target", "family"])
        self.assertEqual(inputs["selection"]["default"], "target")
        self.assertEqual(inputs["confirm"]["type"], "boolean")
        self.assertFalse(inputs["confirm"]["default"])
        self.assertEqual(workflow["permissions"], {"contents": "read"})
        self.assertFalse(workflow["concurrency"]["cancel-in-progress"])
        self.assertEqual(set(workflow["jobs"]), {"preflight", "publish", "distribute", "refresh-pages"})
        preflight, publish = (workflow["jobs"][key] for key in ("preflight", "publish"))
        self.assertNotIn("permissions", preflight)
        self.assertEqual(publish["permissions"], {"contents": "write"})
        self.assertEqual(publish["needs"], "preflight")
        self.assertIn("needs.preflight.result == 'success'", publish["if"])
        for job in (preflight, publish):
            for guard in ("github.event_name == 'workflow_dispatch'",
                          "github.ref == 'refs/heads/main'",
                          "github.actor == github.repository_owner",
                          "github.triggering_actor == github.repository_owner",
                          "inputs.confirm == true"):
                self.assertIn(guard, job["if"])
            self.assertEqual(job["steps"][0]["with"]["ref"], "${{ github.sha }}")
        self.assertIn("cad_model_ci.release_workflow preflight", str(preflight["steps"]))
        self.assertNotIn("cad_model_ci.release_workflow publish", str(preflight["steps"]))
        self.assertIn("cad_model_ci.release_workflow publish", str(publish["steps"]))
        for job in (preflight, publish):
            self.assertEqual(job["steps"][0]["with"]["fetch-depth"], 1)
            self.assertFalse(job["steps"][0]["with"]["fetch-tags"])
        self.assertFalse(preflight["steps"][0]["with"]["persist-credentials"])
        self.assertIn("needs.preflight.outputs.source", str(publish["steps"]))
        self.assertIn("needs.preflight.outputs.build", str(publish["steps"]))
        distribution = workflow["jobs"]["distribute"]
        self.assertEqual(distribution["needs"], "publish")
        self.assertIn("needs.publish.result == 'success'", distribution["if"])
        self.assertEqual(distribution["permissions"], {"contents": "write"})
        self.assertIn("needs.publish.outputs.commit", str(distribution["steps"]))
        self.assertIn("cad_model_ci.release_workflow distribute-published", str(distribution["steps"]))
        self.assertEqual(distribution["steps"][0]["with"]["fetch-depth"], 1)
        self.assertFalse(distribution["steps"][0]["with"]["fetch-tags"])
        self.assertIn("steps.publish.outputs.commit", publish["outputs"]["commit"])
        refresh = workflow["jobs"]["refresh-pages"]
        self.assertEqual(refresh["needs"], "distribute")
        self.assertIn("needs.distribute.result == 'success'", refresh["if"])
        self.assertEqual(refresh["permissions"], {"contents": "read", "actions": "write"})
        self.assertIn("gh workflow run pages.yml", str(refresh["steps"]))
        for job in (distribution, refresh):
            for guard in ("github.event_name == 'workflow_dispatch'",
                          "github.ref == 'refs/heads/main'",
                          "github.actor == github.repository_owner",
                          "github.triggering_actor == github.repository_owner",
                          "inputs.confirm == true"):
                self.assertIn(guard, job["if"])


if __name__ == "__main__":
    unittest.main()
