# Festool CT 15 upper housing — verification

The three reference components reproduce the main dimensions of the supplied OpenSCAD v0.1 project. All source dimensions are provisional. The model describes a purchased product, so the CAD document exposes no editable product dimensions; update the reference constants when measurements become available.

## CAD checks

| Check | Expected result | Method |
| --- | --- | --- |
| Upper frame | 405 × 300 × 34 mm; one closed body | Native body bounds and volume |
| Closed lid | 332 × 236 mm; bottom Z=28.5 mm; grip top Z=45.6 mm | Native body bounds and volume |
| Latch | 46 × 35 × 5 mm; separate closed body | Native body bounds and volume |
| Body count | Three closed solids | Native body measurements |
| Product parameters | None | Native parameter table |

The dimensional tolerance is 0.01 mm for checking the modeled geometry, not a measurement accuracy claim. The volume tolerance is 0.1 mm³. Nominal volumes were independently calculated by integrating the planar section areas defined by the original source dimensions. For a rounded rectangle of width W, depth D and radius R, the area is W×D − (4−π)R². For the lid the sections change at local Z=4.5, 5.9, 7.3, 8.1, 10.4 and 17.1 mm. The three grip sections are combined as planar unions and the overlap with the surround is counted only once. The initial rounded latch is a full envelope, without the thumb recess. The expected frame retains the original 6 mm cavity floor and shallow front notch.

## Physical verification

Measure the real handle opening, grip length and transverse section (including its underside curvature), height relative to the lid, and available clearance beneath the grip. Check the lid edges, hinge, latch and surrounding frame. No physical fit, load, or collision-free movement is established by the CAD checks.

The original lid R14 and frame cavity R15 overlap slightly at the corners at nominal placement. The source also places the simplified green latch above the rim. These provisional dimensions are retained rather than silently corrected. The frame floor is a placeholder for the complex underside seen in the supplied photographs. The visual panel grooves, thumb recess, hinge hardware, shell openings and underside ribs are omitted. No clamp design should rely on these simplified areas.
