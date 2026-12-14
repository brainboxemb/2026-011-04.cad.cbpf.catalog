"""Check the first provisional cabinet-width relationship against source datums."""
from math import isclose


def test_width_side_stations(model):
    nominal_width = model.contract["parameters"]["panel_width_mm"]["value"]
    reference = {row["label"]: row for row in model.contract["assembly"]["placements"]}
    right = ("Right support", "Right side panel", "Right cover insert",
             "Right upper handle panel", "Right recessed cover",
             "Right front handle bracket", "Right rear handle bracket")
    left = ("Left support", "Left side panel", "Left stepped cover",
            "Left upper handle panel", "Left front handle bracket", "Left rear handle bracket")
    tolerance = model.contract["tolerance_mm"]
    for width, state in zip((420, nominal_width),
                            model.edit_sequence((("panel_width_mm", 420),
                                                 ("panel_width_mm", nominal_width))),
                            strict=True):
        shift = (width - nominal_width) / 2
        for labels, direction in ((right, 1), (left, -1), (("Stepped block",), 0)):
            for label in labels:
                part = state.part(label)
                expected = reference[label]
                for actual, original in ((part.origin, expected["frame"]["origin"]),
                                         (part.minimum, expected["minimum"]),
                                         (part.maximum, expected["maximum"])):
                    for axis in range(3):
                        target = original[axis] + (direction * shift if axis == 0 else 0)
                        assert isclose(actual[axis], target, abs_tol=tolerance, rel_tol=0), label
                assert isclose(part.volume, expected["volume_mm3"],
                               abs_tol=model.contract["tolerance_mm3"], rel_tol=0), label
        assert state.part("Right support").component == state.part("Left support").component
        for label in ("Base panel", "Rear panel", "Upper panel", "Fastener rail",
                      "Perforated panel", "Upper cross panel", "Lower cross panel"):
            assert isclose(state.part(label).size[0], width, abs_tol=tolerance, rel_tol=0), label
