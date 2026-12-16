"""MFT-specific SimpleMFTRightExtension geometry shared by the assembly and standalone target."""
from cbpf import *
import mft_dimensions as d

@component
class SimpleMFTRightExtension:
    """Plain right-hand extension with its underside at local Z=0."""

    width_mm = 195
    depth_mm = 555
    thickness_mm = 18

    def build(self):
        return Box(self.width_mm, self.depth_mm, self.thickness_mm, anchor=BOTTOM)


