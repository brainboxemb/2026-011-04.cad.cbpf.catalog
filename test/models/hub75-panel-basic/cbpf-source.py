"""Fixed clearance envelope in the established cabinet-facing world frame."""
import hub75_panel


def create():
    # Keep the existing Basic artifact datum: centered X/Y, bottom Z=0.
    # Both component representations themselves share the same local XY/Z frame.
    return hub75_panel.Hub75Panel(render_detail=hub75_panel.RenderDetail.BASIC).at(
        y=7.25, z=159.855, rotation=(90, 0, 0),
    )


model = create()
