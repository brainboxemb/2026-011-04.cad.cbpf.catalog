"""Star Knob with rounded grip sides and upper perimeter."""
from star_knob import GripFinish, StarKnob, add_star_knob_drawing


model = StarKnob(grip_finish=GripFinish.LUXURY).with_appearance("#FFD000")

add_star_knob_drawing(model, luxury=True)
