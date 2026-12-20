from pathlib import Path
from runpy import run_path

check_fit_datums = run_path(str(Path(__file__).parents[1] / "gauge_checks.py"))["check_fit_datums"]


def test_fit_datums(model):
    check_fit_datums(model)
