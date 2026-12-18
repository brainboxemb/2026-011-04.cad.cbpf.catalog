"""Right clamp with adjustable identification lettering."""
from cbpf import Parameter
from busprint_clamp import BusPrintRightClamp

label_size_mm = Parameter("label_size_mm", 5)
engraving_depth_mm = Parameter("engraving_depth_mm", 0.6)
BusPrintRightClamp(
    label_size_mm=label_size_mm, engraving_depth_mm=engraving_depth_mm,
).with_appearance("#FFA500")
