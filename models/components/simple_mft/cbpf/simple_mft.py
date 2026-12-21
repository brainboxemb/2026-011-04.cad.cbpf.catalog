"""Simple MFT worktop; centered XY, underside at local Z=0.

Retain the photo-derived top layout and measured underside fixing locations.
Represent the existing metal inserts by their nominal M8 thread interfaces.
"""

from math import sqrt

from cbpf import *


@component
class SimpleMFT:
    """Photo-derived worktop geometry, without consumer presentation."""

    width_mm = 805
    depth_mm = 555
    thickness_mm = 18
    hole_diameter_mm = 20
    hole_pitch_mm = 76
    corner_chamfer_mm = 30
    hole_chamfer_mm = 1  # Shared upper lead-in for dog holes and clamp slots.

    COLUMNS = 9
    ROWS = 7
    SLOT_WIDTH_MM = 24
    SLOT_CENTER_DISTANCE_MM = 80
    FIXING_SIDE_OFFSET_MM = 52
    FIXING_END_OFFSET_MM = 136
    FIXING_DEPTH_MM = 10  # Provisional usable thread depth.

    def build(self):
        board = Box(
            self.width_mm,
            self.depth_mm,
            self.thickness_mm,
            anchor=BOTTOM,
        )

        # Bevel only the four stock corners, before introducing cut edges.
        board = board.chamfer(self.corner_chamfer_mm, edges=Edges.VERTICAL)
        board = self._dog_holes(board)
        board = self._clamp_slots(board)
        return self._underside_fixings(board)

    def _dog_holes(self, board):
        """Cut one lead-in bore, then repeat the 46 finished dog holes."""
        radius_mm = self.hole_diameter_mm / 2
        chamfer_mm = self.hole_chamfer_mm

        # XZ radial section; the axis is local Z and the stock starts at Z=0.
        #   top Z=h     |-----------+  mouth radius r+c
        #               |          /   45 degree entry
        #               |         |    bore radius r
        #   bottom Z=0  |---------+
        # The lower-left grid station remains present; the center does not.
        with Sketch(
            "Dog hole section",
            plane=Plane.XZ,
            origin=(
                -(self.COLUMNS - 1) / 2 * self.hole_pitch_mm,
                -(self.ROWS - 1) / 2 * self.hole_pitch_mm,
                0,
            ),
        ) as profile:
            Path2D([
                Start(0, 0),
                Right(radius_mm),
                Up(self.thickness_mm - chamfer_mm),
                LineBy(chamfer_mm, chamfer_mm),
                Left(radius_mm + chamfer_mm),
                Close(),
            ])

        bore = profile.revolve(axis=Axis.Z)
        board = board - bore

        # Reserve three diagonal stations per quadrant for the slots and
        # omit the five central cross stations to leave a solid center.
        return board.rectangular_pattern(
            bore,
            count=(self.COLUMNS, self.ROWS),
            spacing=self.hole_pitch_mm,
            alignment="start",
            suppress=[
                (1, 0), (1, 6), (7, 0), (7, 6),
                (2, 1), (2, 5), (6, 1), (6, 5),
                (3, 2), (3, 4), (5, 2), (5, 4),
                # Central cross.
                (4, 2), (3, 3), (4, 3), (5, 3), (4, 4),
            ],
        )

    def _clamp_slots(self, board):
        """Cut and chamfer one slot, then repeat the finished opening."""
        pitch_mm = self.hole_pitch_mm
        # Inner slot begins at grid ring 1. Outer slot ends at ring 3.
        along_axis = self.SLOT_CENTER_DISTANCE_MM / sqrt(2)
        slot_spacing_mm = 2 * sqrt(2) * pitch_mm - self.SLOT_CENTER_DISTANCE_MM

        with Sketch("Clamp slot", plane=board.face(Faces.TOP)) as slot:
            SlotCenterToCenter2D(
                (0, 0), (along_axis, along_axis), self.SLOT_WIDTH_MM,
            ).move(x=pitch_mm, y=pitch_mm)

        slot_cut = slot.extrude(through_all=True)
        with feature("Clamp slot"):
            board = board - slot_cut

        finished_slot = board.chamfer(
            self.hole_chamfer_mm,
            edges=Edges.from_operation("Clamp slot", faces=(Faces.TOP,)),
        )

        # Repeat both operations together. The original slot stays in place.
        upper_right = finished_slot.linear_pattern(
            [slot_cut, finished_slot],
            count=2,
            spacing=slot_spacing_mm,
            direction=Vector(1, 1, 0),
        )

        # Reflect the two finished slots, then the four upper slots.
        upper_half = upper_right.mirror(
            Plane.YZ, source=[slot_cut, finished_slot, upper_right],
        )
        return upper_half.mirror(
            Plane.XZ, source=[slot_cut, finished_slot, upper_right, upper_half],
        )

    def _underside_fixings(self, board):
        """Locate the four existing M8 inserts from the board edges."""
        x = half(self.width_mm) - self.FIXING_SIDE_OFFSET_MM
        y = half(self.depth_mm) - self.FIXING_END_OFFSET_MM
        # The outer insert geometry is not measured. Keep only the nominal
        # threaded core and cosmetic M8 designation, opening from below.
        hole = ThreadedHole(
            thread="M8", d=6.8, depth=self.FIXING_DEPTH_MM,
            thread_depth=self.FIXING_DEPTH_MM, direction=Axis.Z,
        ).at(-x, -y, 0)
        board = board + hole
        return board.rectangular_pattern(
            hole, count=(2, 2), spacing=(2 * x, 2 * y),
        )
