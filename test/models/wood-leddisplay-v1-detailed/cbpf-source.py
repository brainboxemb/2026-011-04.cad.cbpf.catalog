"""V1 cabinet with measured detailed HUB75 panel geometry."""
import hub75_panel
import wood_display_v1


model = wood_display_v1.Hub75DisplayCase(render_detail=hub75_panel.RenderDetail.DETAILED)
wood_display_v1.add_assembly_review(model)
