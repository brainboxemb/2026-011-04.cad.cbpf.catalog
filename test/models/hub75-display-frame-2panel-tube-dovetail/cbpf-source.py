"""Fixed-Medium receiver frame with plain couplers and Free clamps."""
from cbpf import *
from hub75_display_frame import DisplayFrameGeometry


@assembly
class Hub75TubeDisplay(DisplayFrameGeometry):
    _receiver = True
    _reference_pattern = False


model = Hub75TubeDisplay()
