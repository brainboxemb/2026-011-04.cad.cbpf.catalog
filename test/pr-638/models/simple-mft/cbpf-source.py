"""Standalone presentation of the reusable SimpleMFT component."""
from cbpf import Material
from simple_mft import SimpleMFT

MDF = Material("MDF", density_g_cm3=0.70, color="#C8A46A")

# Collect a fixed component; its reusable factory still accepts design dimensions.
SimpleMFT.with_material(MDF)()
