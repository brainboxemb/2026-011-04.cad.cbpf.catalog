"""Standalone presentation of the reusable SimpleMFT component."""
from cbpf import Material
from simple_mft import SimpleMFT

MDF = Material("MDF", density_g_cm3=0.70, color="#C8A46A")

model = SimpleMFT.with_material(MDF)()
