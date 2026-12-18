"""Verify the full drilling template with edited drill diameters."""
from pathlib import Path
from runpy import run_path

exercise = run_path(str(Path(__file__).parent / "template_checks.py"))["exercise"]


def test_drill_bit(model):
    exercise(model)
