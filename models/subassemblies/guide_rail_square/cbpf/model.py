"""One guide rail square with open and closed configurations."""
from cbpf import Parameter
from guide_rail_square import GuideRailSquare

slide_travel_mm = Parameter("slide_travel_mm", 0)

model = GuideRailSquare(slide_travel_mm=slide_travel_mm)
model.configure(
    active="Closed",
    columns=(slide_travel_mm,),
    rows={"Closed": (0,), "Open": (20,)},
)
model.with_exploded_view("Exploded", moves=[
    (model.child("Sliding Jaw"), (0, -55, 20)),
    (model.child("Festool Guide Rail"), (0, 0, 35)),
]).show_assembled()
