"""Verify thickness changes of the installed fence and MFT."""
from models.assemblies.mft_vidga_fence_experiment.verify.fence_height import verify_fence_height


def test_fence_height(model):
    """The fence follows the board; the original mounting axes stay fixed."""
    verify_fence_height(model)
