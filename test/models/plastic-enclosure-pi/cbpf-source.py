"""Rounded Raspberry Pi 4 enclosure with the restored connector layout."""
from cbpf import *


@component
class PlasticEnclosurePi:
    """Open case, mounting posts, connector openings, vents and engraving."""

    board_width_mm = 85
    board_depth_mm = 56
    height_mm = 24
    wall_mm = 2
    corner_radius_mm = 5

    CASE_ALLOWANCE_MM = 10
    RIM_RADIUS_MM = 1
    POST_OUTER_D_MM = 6
    POST_BORE_D_MM = 2.5
    POST_HEIGHT_MM = 4
    POST_SEED_X_MM = -39
    POST_SEED_Y_MM = -24.5
    POST_PITCH_X_MM = 58
    POST_PITCH_Y_MM = 49

    VENT_WIDTH_MM = 3
    VENT_LENGTH_MM = 28
    VENT_PITCH_MM = 7
    VENT_COUNT = 5
    VENT_CENTER_X_MM = -8
    VENT_FIRST_Y_MM = -14
    LABEL_DEPTH_MM = 0.6
    LABEL_HEIGHT_MM = 6

    def build(self):
        """Form the case, add the posts and cut the functional openings."""
        enclosure = self._shell()
        enclosure = self._mounting_posts(enclosure)
        enclosure = self._front_ports(enclosure)
        enclosure = self._right_ports(enclosure)
        enclosure = self._floor_vents(enclosure)
        return self._engrave_label(enclosure)

    def _shell(self):
        """Round the outer corners, hollow the case and round the rim."""
        enclosure = Box(
            self.board_width_mm + self.CASE_ALLOWANCE_MM,
            self.board_depth_mm + self.CASE_ALLOWANCE_MM,
            self.height_mm,
            anchor=BOTTOM,
            name="PlasticEnclosurePi",
        )
        enclosure = enclosure.fillet(self.corner_radius_mm, edges=Edges.VERTICAL)
        enclosure = enclosure.shell(self.wall_mm, open=Faces.TOP)
        return enclosure.fillet(
            self.RIM_RADIUS_MM,
            edges=Edges.between(Faces.OUTER_BACK, Faces.RIM_TOP),
            tangent_chain=True,
        )

    def _mounting_posts(self, enclosure):
        """Join one annular post to the floor and repeat its mounting grid."""
        # Top view: fixed PCB mounting centers on the inner floor.
        #  +----------------------------------+  +Y
        #  |    o-----------------------o     |
        #  |    |    POST_PITCH_X_MM    |     |
        #  |    |                       |     |  POST_PITCH_Y_MM
        #  |    o-----------------------o     |
        #  +----^-----------------------------+  -> +X
        #       seed: (POST_SEED_X_MM, POST_SEED_Y_MM)
        # Keep the board's retained mounting pattern fixed as the case grows.
        with Sketch("Mounting post", plane=enclosure.face(Faces.INNER_BOTTOM)) as post:
            Circle2D(d=self.POST_OUTER_D_MM).move(x=self.POST_SEED_X_MM, y=self.POST_SEED_Y_MM)
            Circle2D(d=self.POST_BORE_D_MM).move(x=self.POST_SEED_X_MM, y=self.POST_SEED_Y_MM)
        standoff = post.extrude(self.POST_HEIGHT_MM)
        enclosure = enclosure + standoff
        return enclosure.rectangular_pattern(
            standoff, count=(2, 2), spacing=(self.POST_PITCH_X_MM, self.POST_PITCH_Y_MM),
        )

    def _front_ports(self, enclosure):
        """Cut the USB-C and two micro-HDMI openings through the front wall."""
        USB_C_WIDTH_MM = 10
        HDMI_WIDTH_MM = 8
        PORT_HEIGHT_MM = 4
        PORT_CENTER_Z_MM = 9.5
        USB_C_X_MM = -31.3
        HDMI_FIRST_X_MM = -16.5
        HDMI_SECOND_X_MM = -3

        # Front elevation in the attached face sketch:
        #            USB-C      HDMI 1      HDMI 2
        #            [----]      [--]        [--]   Z=PORT_CENTER_Z_MM
        #            ------------------------------------------> X
        # The centers are fixed by the retained connector layout.
        with Sketch("Pi ports", plane=enclosure.face(Faces.OUTER_FRONT)) as ports:
            Rectangle2D(USB_C_WIDTH_MM, PORT_HEIGHT_MM).move(x=USB_C_X_MM, y=PORT_CENTER_Z_MM)
            Rectangle2D(HDMI_WIDTH_MM, PORT_HEIGHT_MM).move(x=HDMI_FIRST_X_MM, y=PORT_CENTER_Z_MM)
            Rectangle2D(HDMI_WIDTH_MM, PORT_HEIGHT_MM).move(x=HDMI_SECOND_X_MM, y=PORT_CENTER_Z_MM)
        # Cut only this wall, not the opposite wall of the case.
        return enclosure - ports.extrude(-self.wall_mm)

    def _right_ports(self, enclosure):
        """Cut the shared USB and Ethernet opening through the right wall."""
        PORT_WIDTH_MM = 50
        PORT_HEIGHT_MM = 14
        PORT_CENTER_Z_MM = 15
        with Sketch("USB and Ethernet", plane=enclosure.face(Faces.OUTER_RIGHT)) as ports:
            Rectangle2D(PORT_WIDTH_MM, PORT_HEIGHT_MM).move(y=PORT_CENTER_Z_MM)
        return enclosure - ports.extrude(-self.wall_mm)

    def _floor_vents(self, enclosure):
        """Pattern five rectangular ventilation openings through the floor."""
        # The underside reverses local Y. The row is centered about Y=0,
        # and each slot's long direction is X.
        with Sketch("Floor vents", plane=enclosure.face(Faces.OUTER_BOTTOM)) as vents:
            seed = Rectangle2D(self.VENT_LENGTH_MM, self.VENT_WIDTH_MM).move(
                x=self.VENT_CENTER_X_MM, y=self.VENT_FIRST_Y_MM,
            )
            vents.linear_pattern(
                seed,
                count=self.VENT_COUNT,
                spacing=self.VENT_PITCH_MM,
                direction=Axis.Y,
            )
        return enclosure - vents.extrude(through_all=True)

    def _engrave_label(self, enclosure):
        """Recess the text into the inner floor from the unique rim plane."""
        # Posts divide the inner floor face; the rim remains a stable
        # sketch support. Cut through the open cavity and 0.6 mm into the floor.
        with Sketch("Pi 4 engraving", plane=enclosure.face(Faces.RIM_TOP)) as label:
            Text2D("Pi 4", height=self.LABEL_HEIGHT_MM, font="DejaVu Sans Bold").move(x=-9, y=18)
        return enclosure - label.extrude(
            -(self.height_mm - self.wall_mm + self.LABEL_DEPTH_MM),
        )


PETG = Material("PETG", density_g_cm3=1.27, color="#2a8696")
model = PlasticEnclosurePi.with_material(PETG)()
