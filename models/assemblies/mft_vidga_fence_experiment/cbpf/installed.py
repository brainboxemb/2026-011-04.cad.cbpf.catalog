"""Show the experimental fence on the accepted MFT, without a saw guide."""
from cbpf import *
from mft_work_surface_assembly import MFTWorkSurfaceAssembly
from mft_support_frame_assembly import MFTSupportFrameAssembly
from mft_vidga_fence import MFTVidgaFenceExperiment
import mft_dimensions as d


@assembly
class MFTVidgaInstalledReview:
    """Reuse the accepted MFT structure and replace only its fence for review."""

    worktop_thickness_mm = 18

    def build(self):
        MFTWorkSurfaceAssembly.instance(
            name="Work surface", worktop_thickness_mm=self.worktop_thickness_mm,
        ).at()
        MFTSupportFrameAssembly.instance(name="Support frame").at()
        MFTVidgaFenceExperiment.instance(
            name="VIDGA fence", worktop_thickness_mm=self.worktop_thickness_mm,
        ).at(x=d.FENCE_START_X_MM, y=d.FENCE_EDGE_Y_MM)


model = MFTVidgaInstalledReview()
