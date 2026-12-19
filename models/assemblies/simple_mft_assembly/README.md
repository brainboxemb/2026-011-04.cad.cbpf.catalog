# Simple MFT assembly

The assembly combines the reusable perforated MFT worktop with a right-hand
extension, a steel support frame, a wooden fence and an adjustable stop.
The saw guide sits on the workpiece.

- [Product description and current dimensions](page.md)
- [Assembly entry point](cbpf/model.py)
- [Independent layout and acceptance requirements](verify/verification.md)
- [Retained original assembly reference](reference/README.md)

The work surface is 1000 × 555 mm. Two long rails and two equal left cross
sections form the support frame; the left sections meet at a printed coupler.
Both left corner brackets use the standard hole pattern. The worktop,
guide rail, mounting rail and bench dog are reusable component owners.
MFT-specific frame and fence parts remain local to this assembly.

The generated assembly and separate part targets are defined in [ci.yml](ci.yml).
Do not use the CAD model as proof of physical blade clearance or loaded strength.
