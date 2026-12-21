from pathlib import Path
from runpy import run_path

check_edits_and_access = run_path(
    str(Path(__file__).with_name("seam_support_checks.py"))
)["check_edits_and_access"]


def test_support(model):
    check_edits_and_access(model)
