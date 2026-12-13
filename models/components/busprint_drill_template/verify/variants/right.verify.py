"""Verify the right end drilling template in edited CAD states."""
from pathlib import Path
from runpy import run_path

exercise = run_path(str(Path(__file__).parents[1] / "template_checks.py"))["exercise"]


def test_pcb_length(model):
    exercise(model)
