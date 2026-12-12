"""V2 cabinet with measured detailed HUB75 panel geometry."""
import hub75_panel
import wood_display_v2


model = wood_display_v2.Hub75DisplayCaseV2(render_detail=hub75_panel.RenderDetail.DETAILED)
wood_display_v2.add_assembly_review(model)
