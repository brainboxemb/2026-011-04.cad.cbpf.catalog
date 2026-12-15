"""Standalone MFT fence stop for assembled and exploded review."""
from mft_fence_stop_assembly import MFTFenceStopAssembly

model = MFTFenceStopAssembly()
model.with_exploded_view("Stop assembly", moves=[
    (model.child("Fence stop shoe"), (0, 0, -18)),
    (model.child("Fence stop screw"), (0, 0, 22)),
])
