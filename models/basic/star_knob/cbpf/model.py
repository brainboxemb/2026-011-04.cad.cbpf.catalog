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
from star_knob import StarKnob, add_star_knob_drawing


model = StarKnob().with_appearance("#FFD000")
add_star_knob_drawing(model)
