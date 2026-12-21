"""Standalone festool guide rail."""
from models.components.guide_rail.cbpf.component import GuideRail, GuideRailProfile
from models.components.guide_rail.cbpf.materials import ALUMINIUM

model = GuideRail.with_material(ALUMINIUM).instance(profile=GuideRailProfile.FESTOOL)
