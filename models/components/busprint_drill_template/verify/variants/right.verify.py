"""Verify the right end drilling template with edited drill diameters."""
from pathlib import Path
from runpy import run_path

exercise = run_path(str(Path(__file__).parents[1] / "template_checks.py"))["exercise"]


def test_drill_bit(model):
    exercise(model)
