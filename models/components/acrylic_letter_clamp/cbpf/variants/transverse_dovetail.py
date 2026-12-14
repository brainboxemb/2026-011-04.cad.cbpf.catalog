from acrylic_letter_clamp import TransverseAcrylicLetterClamp

model = TransverseAcrylicLetterClamp()

# Separate the displayed parts along the guide's insertion axis.
model.with_exploded_view("Exploded", moves=[
    (model.child("Right Jaw"), (35, 0, 0)),
    (model.child("Left Jaw"), (-35, 0, 0)),
    (model.child("Right Rail"), (15, 0, 0)),
    (model.child("Left Rail"), (-15, 0, 0)),
    (model.child("Center Bridge"), (0, 0, 17)),
    (model.child("Acrylic Character"), (0, 0, 38)),
    (model.child("Wooden Slat"), (0, 0, -20)),
]).show_assembled()
