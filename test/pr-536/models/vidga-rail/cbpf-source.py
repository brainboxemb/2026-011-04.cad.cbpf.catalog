"""Standalone reference model of the proposed VIDGA fence track."""
from cbpf import *
from vidga_rail import VidgaRail

ALUMINIUM = Material("Aluminium", density_g_cm3=2.7, color="#C4C8CB")

model = VidgaRail().with_material(ALUMINIUM)
