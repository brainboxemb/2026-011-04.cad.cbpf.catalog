"""Guide rail square in its nominal closed position."""
from guide_rail_square import GuideRailSquare

model = GuideRailSquare()
model.with_exploded_view("Exploded", moves=[
    (model.child("Sliding Jaw"), (0, -55, 20)),
    (model.child("Festool Guide Rail"), (0, 0, 35)),
]).show_assembled()
