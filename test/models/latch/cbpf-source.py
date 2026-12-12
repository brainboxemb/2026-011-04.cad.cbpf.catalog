"""Standalone presentation of the reusable Latch."""
from latch import Latch

STEEL = ("Galvanized steel", 7.85, "#B7BDC2")
SPRING_STEEL = ("Spring steel", 7.85, "#9EA5AB")

model = Latch(steel=STEEL, spring_steel=SPRING_STEEL)
