"""locked view of the rotary mount."""
from festool_ct15_hose_garage import ClampPosition, CT15HoseGarageMount

model = CT15HoseGarageMount(position=ClampPosition.LOCKED, show_vacuum=False)
