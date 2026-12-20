"""Lock the exact previously accepted artifact path inventories."""
from pathlib import Path
from dataclasses import replace
import json
import os
import subprocess
import tempfile
import unittest
from unittest.mock import patch

from cad_model_ci.config import load_build
from cad_model_ci.workflow_evidence import capture_configuration, evidence_paths, record_selection, write_outputs
from cad_model_ci.verification_history import attempt_audit


EXPECTED = {
    "performance": (
        "build/ci-attempt.json",
        "build/*/performance.json",
        "build/*/host-performance.json",
        "build/*/native-batch-sessions.json",
        "build/*/verification-report.md",
        "build/*/build-plan.json",
        "build/*/models/*/*verification*.json",
        "build/*/models/*/measurements.json",
        "build/*/models/*/parameter-baseline.json",
        "build/*/models/*/model-checks.json",
        "build/*/models/*/reference-comparison.json",
        "build/*/models/*/joint-baseline.json",
        "build/*/models/*/drawing-artifacts.json",
    ),
    "verification": (
        "build/ci-attempt.json",
        "build/*/build-plan.json",
        "build/*/verification-report.md",
        "build/*/models/*/*verification*.json",
        "build/*/models/*/measurements.json",
        "build/*/models/*/parameter-baseline.json",
        "build/*/models/*/model-checks.json",
        "build/*/models/*/reference-comparison.json",
        "build/*/models/*/joint-baseline.json",
        "build/*/models/*/drawing-artifacts.json",
        "build/*/models/*/drawings/**",
    ),
    "qualification": (
        "build/ci-attempt.json",
        "build/qualification-selection.json",
        "build/*/build-plan.json",
        "build/*/performance.json",
        "build/*/host-performance.json",
        "build/*/native-batch-sessions.json",
        "build/*/verification-report.md",
        "build/*/models/*/*verification*.json",
        "build/*/models/*/measurements.json",
        "build/*/models/*/parameter-baseline.json",
        "build/*/models/*/model-checks.json",
        "build/*/models/*/reference-comparison.json",
        "build/*/models/*/joint-baseline.json",
    ),
}


class WorkflowEvidenceTests(unittest.TestCase):
    def test_path_inventory_preserves_previous_workflow_artifacts(self):
        self.assertEqual(evidence_paths(), EXPECTED)

    def test_exact_sha_and_multiline_actions_outputs(self):
        with tempfile.TemporaryDirectory() as tmp:
            destination = Path(tmp) / "output"
            source = "a"*40
            with patch("cad_model_ci.workflow_evidence.subprocess.check_output",
                       return_value=source+"\n"):
                write_outputs(Path(tmp), destination)
            expected = f"sha={source}\n"
            for name, paths in EXPECTED.items():
                expected += f"{name}_paths<<CAD_EVIDENCE\n"
                expected += "\n".join(paths) + "\nCAD_EVIDENCE\n"
            self.assertEqual(destination.read_text(), expected)
            with patch("cad_model_ci.workflow_evidence.subprocess.check_output",
                       return_value="invalid\n"):
                with self.assertRaises(ValueError):
                    write_outputs(Path(tmp), destination)
            self.assertEqual(destination.read_text(), expected)

class AttemptCaptureTests(unittest.TestCase):
    def test_one_and_six_target_attempts_keep_original_configuration(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)

            def git(*args):
                return subprocess.check_output(
                    ["git", "-C", str(repo), *args], text=True,
                    stderr=subprocess.DEVNULL).strip()

            git("init")
            git("config", "user.name", "Test")
            git("config", "user.email", "test@example.com")
            (repo / ".gitignore").write_text("build/\n")
            (repo / "ci.yml").write_text("schema: 1\n")
            branch = "issue/targets"
            first, second = ["simple-mft"], [
                "simple-mft", "mft-fixing-gauge", "mft-fixing-gauge-right",
                "mft-worktop-805", "mft-work-surface-assembly", "simple-mft-assembly"]
            captures = []
            for number, targets in enumerate((first, second), 1):
                config = ("schema: 1\nbranch: issue/targets\nmodules: []\nmodels: []\n"
                          f"targets: [{', '.join(targets)}]\ntasks: [build]\nverification: full\n")
                (repo / "build.yml").write_text(config)
                git("add", ".")
                git("commit", "-m", f"request {number}")
                source = git("rev-parse", "HEAD")
                with patch.dict(os.environ, {"GITHUB_HEAD_REF": branch, "GITHUB_WORKFLOW": "CI",
                                             "GITHUB_RUN_ID": str(number), "GITHUB_RUN_ATTEMPT": "1"},
                                clear=False):
                    capture_configuration(repo, source)
                    request = load_build(repo, branch)
                    record_selection(repo, request, replace(request, targets=tuple(targets)),
                                     (), (), namespace="test", qualification=False)
                run = {"id": number, "run_attempt": 1, "run_started_at": "2026-12-20T12:00:00Z",
                       "conclusion": "failure" if number == 1 else "success"}
                evidence = attempt_audit(run, ("candidate", branch, source), [repo / "build"])
                self.assertEqual(evidence["selection"]["requested_targets"], targets)
                self.assertEqual(evidence["selection"]["effective_targets"], targets)
                self.assertEqual(evidence["config"]["build.yml"]["content"], config)
                self.assertEqual(evidence["config"]["build.yml"]["blob_sha"],
                                 git("rev-parse", f"{source}:build.yml"))
                self.assertIsNone(evidence["planned_targets"])
                captures.append(evidence)
            self.assertNotEqual(captures[0]["config"]["build.yml"]["blob_sha"],
                                captures[1]["config"]["build.yml"]["blob_sha"])
            self.assertEqual(captures[0]["selection"]["effective_targets"], first)
            self.assertEqual(captures[1]["selection"]["effective_targets"], second)


if __name__ == "__main__":
    unittest.main()
