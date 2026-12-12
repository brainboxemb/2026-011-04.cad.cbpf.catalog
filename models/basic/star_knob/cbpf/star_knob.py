"""Tutorial star knob with six grip reliefs and lower finishing.

Related issues (open upstream capabilities):
- Crown arc radius and center alignment:
  https://github.com/brainboxemb/lib.py.cad.cbpf/issues/957
- Blind hole drill point (118 degrees):
  https://github.com/brainboxemb/lib.py.cad.cbpf/issues/967
  https://github.com/brainboxemb/lib.py.cad.scpf/issues/1070
- Bottom face/datum selection and numeric edge picks:
  https://github.com/brainboxemb/lib.py.cad.cbpf/issues/968
- Named profile edges after revolve:
  https://github.com/brainboxemb/lib.py.cad.cbpf/issues/972
- Grouped detached sketch cut and fillet pattern:
  https://github.com/brainboxemb/lib.py.cad.cbpf/issues/975
- General capability audit:
  https://github.com/brainboxemb/lib.py.cad.cbpf/issues/947

Catalog review:
  https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/437
  https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/438
"""
from enum import Enum
from math import cos, radians, sin

from cbpf import *


class GripFinish(Enum):
    STANDARD = "standard"
    LUXURY = "luxury"


@component
class StarKnob:
    overall_height_mm = 35
    head_diameter_mm = 54
    stem_diameter_mm = 28
    head_rim_height_mm = 16
    crown_radius_mm = 130
    relief_radius_mm = 17
    relief_inner_radius_mm = 22
    relief_extrusion_mm = 40
    bore_diameter_mm = 10
    bore_depth_mm = 20
    shoulder_fillet_mm = 2
    bottom_chamfer_mm = 1
    grip_finish = GripFinish.STANDARD
    grip_side_fillet_mm = 2
    grip_top_fillet_mm = 2

    def build(self):
        knob = self._revolve_blank()
        knob = self._cut_grip_reliefs(knob)
        if self.grip_finish is GripFinish.LUXURY:
            knob = self._round_grip_top(knob)
        knob = self._finish_lower_edges(knob)
        # CBPF #967 / SCPF #1070: flat floor until drill-point support.
        # CBPF #968: replace absolute entry with .on(knob.bottom).
        return knob + Hole(
            d=self.bore_diameter_mm, depth=self.bore_depth_mm,
        ).at(0, 0, 0)

    def _shoulder_height(self):
        """Height of the stem below the straight head rim."""
        ratio = (self.head_diameter_mm / 2) / self.crown_radius_mm
        return self.overall_height_mm - self.head_rim_height_mm - (
            self.crown_radius_mm * (1 - cadmath.sqrt(1 - ratio * ratio))
        )

    def _revolve_blank(self):
        """Turn the stem, head rim and circular crown from one profile."""
        head_r = self.head_diameter_mm / 2
        stem_r = self.stem_diameter_mm / 2
        radius = self.crown_radius_mm
        ratio = head_r / radius

        # CBPF #957: replace calculated arc points with radius/center intent.
        # The crown is a circular arc centered on the rotation axis.
        mid_z = self.overall_height_mm - radius * (
            1 - cadmath.sqrt(1 - ratio * ratio / 4)
        )
        shoulder_z = self._shoulder_height()

        # XZ radial section (before scallops, bore and edge finishing).
        #   Z=35  +---------.
        #         |          `---+  R130 crown
        #         |              |  16 mm rim height
        #         |       +------+
        #         |       |         stem radius 14
        #   Z=0   +-------+
        #         axis             head radius 27
        with Sketch("Outer profile", plane=Plane.XZ) as profile:
            Path2D([
                Start(0, 0),
                Right(stem_r),
                Up(shoulder_z),
                Right(head_r - stem_r),
                Up(self.head_rim_height_mm),
                ArcTo(through=(head_r / 2, mid_z),
                      end=(0, self.overall_height_mm)),
                Close(),
            ])

        return profile.revolve(axis=Axis.Z)

    def _cut_grip_reliefs(self, knob):
        """Cut one grip relief and repeat it around the turning axis."""
        if self.grip_finish is GripFinish.LUXURY:
            return self._pattern_rounded_relief(knob)
        # The tutorial replaces the projected arc by a complete circle.
        # R17 and the innermost radius of 22 mm locate the circle center.
        with Sketch("Grip relief", plane=Plane.XY) as relief:
            Circle2D(r=self.relief_radius_mm).move(
                y=self.relief_inner_radius_mm + self.relief_radius_mm
            )

        cutter = relief.extrude(self.relief_extrusion_mm)
        cut = knob - cutter
        return cut.circular_pattern(
            source=cut, count=6, angle=360, axis=Axis.Z,
        )

    def _pattern_rounded_relief(self, knob):
        """Repeat one cylindrical relief and its two rounded junctions."""
        # Same circular geometry as the standard sketch cut.
        # CBPF #975: the detached extruded cutter cannot yet be grouped.
        cutter = Cylinder(
            r=self.relief_radius_mm, h=self.relief_extrusion_mm,
            anchor=Anchor.BOTTOM,
        ).move(y=self.relief_inner_radius_mm + self.relief_radius_mm)
        cut = knob - cutter
        rounded = self._round_grip_sides(cut)
        return rounded.circular_pattern(
            source=(cut, rounded), count=6, angle=360, axis=Axis.Z,
        )

    def _round_grip_sides(self, knob):
        """Round only the two vertical junctions of the initial relief."""
        return knob.fillet(
            self.grip_side_fillet_mm, edges=Edges.VERTICAL,
            name="grip_side_fillet",
        )

    def _round_grip_top(self, knob):
        """Round the continuous crown perimeter after the repeated reliefs."""
        # The crown is spherical, not a planar TOP face. Pick a point
        # inside a surviving top land, away from the circular seam.
        # CBPF #972 / #968: replace numeric picks with semantic lineage
        # when supported for the revolved and patterned contour.
        radius = num(self.head_diameter_mm / 2)
        rim_z = num(self._shoulder_height() + self.head_rim_height_mm)
        angle = radians(2)
        return knob.fillet(
            self.grip_top_fillet_mm,
            edges=[(radius * cos(angle), radius * sin(angle), rim_z)],
            tangent_chain=True, name="grip_top_fillet",
        )

    def _finish_lower_edges(self, knob):
        """Round the shoulder and bevel the outer bottom edge."""
        stem_r = self.stem_diameter_mm / 2
        shoulder_z = self._shoulder_height()
        # CBPF #968 / #972: replace fixed picks with bottom or named edges.
        # Chamfer before drilling so the bore rim is never selected.
        knob = knob.fillet(
            self.shoulder_fillet_mm,
            edges=[(num(stem_r), 0, num(shoulder_z))],
        )
        return knob.chamfer(
            self.bottom_chamfer_mm, edges=[(num(stem_r), 0, 0)],
        )


def add_star_knob_drawing(model, *, luxury=False):
    """Attach the nominal technical drawing to the completed knob."""
    # Model-space picks identify nominal geometry, not driving dimensions.
    title = "Star Knob — Luxury" if luxury else "Star Knob — Standard"
    part_number = "star-knob-luxury" if luxury else "star-knob"
    model.with_drawing(
        name="Star Knob Luxury Drawing" if luxury else "Star Knob Drawing",
        scale="1:1",
        gap_mm=16,
        views={
            "front": DrawingView(at=(65, 102)),
            "top": DrawingView(at=(65, 165), tangent_edges=luxury),
            "right": DrawingView(at=(151, 102)),
            "iso": DrawingView(at=(225, 152), visual_style="shaded"),
        },
        properties={
            "part_number": part_number,
            "description": "Star Knob technical drawing",
        },
        title_block={
            "title": title,
            "identification_number": part_number,
            "general_tolerances": "Not specified (reference only)",
            "material": "Unspecified",
            "mass": "Not specified",
            "document_status": "Reference",
        },
        notes=(
            DrawingNote(
                "NOMINAL DESIGN NOTES (mm)\n"
                "1. HEAD Ø54; STEM Ø28; HEIGHT 35; STRAIGHT RIM 16.\n"
                "2. CROWN R130; 6× R17 RELIEFS AT R39, INNER R22.\n"
                "3. UNDERSIDE BLIND BORE Ø10 × 20, FLAT FLOOR.\n"
                "4. SHOULDER R2; LOWER BEVEL 1 × 45° (PROVISIONAL).\n"
                "5. DRILL POINT NOT MODELED; MATERIAL UNSPECIFIED."
                + ("\n6. GRIP SIDE AND UPPER PERIMETER FILLETS R2." if luxury else ""),
                at=(14, 53),
                cap_mm=1.6,
            ),
        ),
        dimensions=(
            DrawingDimension.radial(
                "top", (26.89725684847713, 2.3532050541867706,
                        30.534855717446064 if luxury else 32.165246824751605),
                diameter=True, offset_mm=10, decimals=0,
            ),
        ) + (() if luxury else (
            DrawingDimension.linear(
                "front", (9.845244015121775, -25.141025641025642, 16.165246824751605),
                (9.845244015121775, -25.141025641025642, 32.165246824751605),
                direction="vertical", offset_mm=12, decimals=0,
            ),
        )),
    )

