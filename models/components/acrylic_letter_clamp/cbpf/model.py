from acrylic_letter_clamp import AcrylicLetterClamp

model = AcrylicLetterClamp()

# Separate the displayed parts along the guide's insertion axis.
model.with_exploded_view("Exploded", moves=[
    (model.child("Right Jaw"), (35, 0, 0)),
    (model.child("Left Jaw"), (-35, 0, 0)),
    (model.child("Acrylic Character"), (0, 0, 32)),
    (model.child("Wooden Slat"), (0, 0, -20)),
]).show_assembled()
