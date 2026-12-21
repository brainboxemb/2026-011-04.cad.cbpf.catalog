# MFT corner support — Change 0249

The handed open frames connect the original rail corner to the measured
M8 insert. Short/long arms are 75/145 mm, wall 5 mm, foot 6 mm and height
33 mm. The diagonal cross web uses the existing 6 mm rib width in Y,
with an 8 mm rise toward the pad. Both windows retain R2 corners.
The front pad center is (34,118); rear swaps X/Y. Four Ø8.5 rail
bores retain stations 12.5 and 62.5, at local Z=19.5. The Ø18 driver
access leaves a flat 5 mm seat below the Ø8.5 bore. R2 rounds the profile
corners, R18 retains the outer rail seat, 0.8 mm bevels finish the exposed
rims and 0.4 mm bevels finish the bore mouths.

Independent CadQuery reference volume: 106440.77072947191 mm³. Reference source
`rail_corner_bracket/reference/m8_corner_reference.py` reproduces the
geometry and edit states. Standalone contracts verify envelopes, material,
cylindrical axes, open window, tool access and edit/restore geometry.
The full assembly verifies both handed insert axes, unchanged rails and
inserts, physical clearance and edited assembly placement. The original
closed corner and earlier STEP remain immutable historical references.
Physical bolt and washer fit, strength, creep and slicer behaviour are open.

The four rail bores have a locally clear Ø8.5 shaft envelope for 26 mm (-1 to 25 mm along each axis). A distant rib need not leave an infinite line of sight. The independent solid intersection and bidirectional center/radial native rays verify this finite requirement; real bolt and driver clearance remains open.
