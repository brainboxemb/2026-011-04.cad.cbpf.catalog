"""Standalone Guide Rail (800 mm) using the assembly's component definition."""
from models.components.guide_rail.cbpf.component import GuideRail, GuideRailProfile
from models.components.guide_rail.cbpf.materials import ALUMINIUM

model = GuideRail.with_material(ALUMINIUM).instance(profile=GuideRailProfile.FESTOOL, length_mm=800)
