"""Exploded latch study."""
from festool_ct15_hose_garage import ClampPosition, CT15LatchStudy

model = CT15LatchStudy(position=ClampPosition.LOCKED, exploded=True)
