"""Lock the exact previously accepted artifact path inventories."""
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from cad_model_ci.workflow_evidence import evidence_paths, write_outputs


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


if __name__ == "__main__":
    unittest.main()
