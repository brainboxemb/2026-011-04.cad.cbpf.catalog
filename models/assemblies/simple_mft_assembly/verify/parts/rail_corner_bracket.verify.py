from pathlib import Path
from runpy import run_path

check_corner = run_path(str(Path(__file__).with_name("corner_support_checks.py")))["check_corner"]


def test_corner(model):
    check_corner(model)
