"""Verify the fixed rail stops locate, rather than carry, the guide."""
from math import isclose
from cad_model_build.snapshot_batch import query


def near(actual, expected, tolerance=0.01):
    assert isclose(actual, expected, abs_tol=tolerance, rel_tol=0), (
        f"Expected {expected}, observed {actual}")


def test_stock_height_preserves_lateral_guide_stops(model):
    heights = (6, 22, 18)
    # Independent finished-solid reconstruction, recorded in Change 0204.
    volume = 17163.596793233
    changes = tuple(("workpiece_thickness_mm", height) for height in heights)
    for stock, state in zip(heights, model.edit_sequence(changes), strict=True):
        guide = state.part("Guide rail")
        near(guide.minimum[0], 321.9)
        near(guide.minimum[2], 18+stock)
        near(guide.maximum[2], 28.5+stock)
        near(state.part("Stop block").maximum[0], 305.4)
        for side in ("Front", "Rear"):
            board = state.part(f"{side} bearing")
            stop = state.part(f"{side} guide stop")
            near(board.minimum[0], 307.9)
            near(board.maximum[2], 18)
            near(stop.minimum[0], 305.9)
            near(stop.maximum[0], 365.9)
            near(stop.origin[0], guide.minimum[0])
            near(stop.maximum[2]-board.maximum[2], 25)
            near(stop.minimum[2], -16)
            near(stop.size[1], 16)
            near(stop.volume, volume, 0.05)
            # The plate datum stays flush; the upright extends 8 mm inward.
            near(stop.origin[1], board.maximum[1] if side == "Rear" else board.minimum[1])
            near(stop.minimum[1] if side == "Rear" else stop.maximum[1],
                 stop.origin[1] + (-8 if side == "Rear" else 8))
            # The horizontal arm has a 42 x 7 mm top face at wood height.
            # Only the upright projects above the wood.
            faces = query(model.backend, "model.faces", {"body": stop.body["name"]})["faces"]
            arm_top = [face for face in faces
                       if face.get("plane_normal") is not None
                       and isclose(face["plane_normal"][2], 1, abs_tol=1e-8)
                       and isclose(face["centroid"][2], board.maximum[2], abs_tol=0.01)
                       and face["centroid"][0] > guide.minimum[0]]
            assert len(arm_top) == 1, arm_top
            near(arm_top[0]["area"], 42*7, 0.05)
            near(arm_top[0]["centroid"][0], guide.minimum[0]+21)
            # Only the upright straddles the board side. Its underside
            # is a 127 mm² chamfered face at the top of the wood.
            head_bottom = [face for face in faces
                           if face.get("plane_normal") is not None
                           and isclose(face["plane_normal"][2], -1, abs_tol=1e-8)
                           and isclose(face["centroid"][2], board.maximum[2], abs_tol=0.01)]
            assert len(head_bottom) == 1, head_bottom
            near(head_bottom[0]["area"], 127, 0.05)
            near(head_bottom[0]["centroid"][0], guide.minimum[0]-8)
            near(head_bottom[0]["centroid"][1],
                 stop.origin[1] + (-3.971128609 if side == "Rear" else 3.971128609))
            head_top = [face for face in faces
                        if face.get("plane_normal") is not None
                        and isclose(face["plane_normal"][2], 1, abs_tol=1e-8)
                        and isclose(face["centroid"][2], stop.maximum[2], abs_tol=0.01)]
            assert len(head_top) == 1, head_top
            near(head_top[0]["area"], 195.656854249, 0.05)
            assert min(stop.maximum[2], guide.maximum[2]) > guide.minimum[2]
            assert min(stop.maximum[1], guide.maximum[1]) > max(stop.minimum[1], guide.minimum[1])
        result = query(model.backend, "inspect.interference", {"budget_s": 120})
        assert result["checked"] == len(model.contract["assembly"]["placements"])
        assert not result["unchecked"] and not result["budget_exceeded"]
        assert not result.get("truncated", False) and not result["interferences"]
        model.edits[-1]["checks"].append({"kind": "lateral_guide_stop_fit",
            "stock_height_mm": stock, "result": result})
