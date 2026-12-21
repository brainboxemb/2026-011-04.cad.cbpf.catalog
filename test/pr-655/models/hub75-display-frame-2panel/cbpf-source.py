"""Original fixed-Medium two-panel display without tube hardware."""
from cbpf import *
from hub75_display_frame import DisplayFrameGeometry


@assembly
class Hub75StandardDisplay(DisplayFrameGeometry):
    _tube_supported = False


model = Hub75StandardDisplay()
