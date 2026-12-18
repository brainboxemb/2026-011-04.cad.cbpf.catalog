"""Full drilling template for the fixed mounting interface."""
from cbpf import Parameter
from busprint_drill_template import BusPrintDrillTemplate

drill_bit_mm = Parameter("drill_bit_mm", 2.3)
BusPrintDrillTemplate(drill_bit_mm=drill_bit_mm).with_appearance("#DC143C")
