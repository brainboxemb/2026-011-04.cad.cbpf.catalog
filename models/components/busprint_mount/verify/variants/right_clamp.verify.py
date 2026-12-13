"""Verify the right clamp's editable engraving."""
from pathlib import Path
from runpy import run_path

exercise = run_path(str(Path(__file__).parents[1] / "clamp_lettering.py"))["exercise"]


def test_engraving(model):
    exercise(model, "right")
