# Mounting Rail M8

Reusable folded steel rail with an editable stock length and a standard
round-hole/slot pattern. See [product dimensions](page.md) and the
[independent verification specification](verify/verification.md).

The default length is 250 mm. For 50 mm stock, construct a valid rail first
and then shorten it:

```python
model = MountingRailM8()
model.set(length_mm=50)
```

All initial patterns need one complete profile. The transverse cut is
suppressed automatically when it no longer fits. The same rail definition
serves the MFT assembly; the short-stock case is verification-only.

The [independent production reference](reference/README.md) records the
original STEP and toolchain. The current length-driven design deliberately
adds two complete openings at 250 mm; the verification contract defines
the difference. Check actual purchased rail dimensions and loading separately.
