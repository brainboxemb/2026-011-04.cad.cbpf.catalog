"""Verify the fixed rail stops locate, rather than carry, the guide."""
from math import isclose, pi
from cad_model_build.snapshot_batch import query


def near(actual, expected, tolerance=0.01):
    assert isclose(actual, expected, abs_tol=tolerance, rel_tol=0), (
        f"Expected {expected}, observed {actual}")


def test_stock_height_preserves_lateral_guide_stops(model):
    heights = (6, 22, 18)
    hole = pi*(5.75*2.25**2+2.25*(4.5**2+4.5*2.25+2.25**2)/3)
    volume = 8*(16*59+44*23-4*(4-pi))-16+16*3*3+2*3*14-3*hole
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
            near(stop.size[1], 11)
            near(stop.volume, volume, 0.05)
            # The plate datum remains flush; the local lips reach 3 mm inward.
            near(stop.origin[1], board.maximum[1] if side == "Rear" else board.minimum[1])
            near(stop.minimum[1] if side == "Rear" else stop.maximum[1],
                 stop.origin[1] + (-3 if side == "Rear" else 3))
            assert min(stop.maximum[2], guide.maximum[2]) > guide.minimum[2]
            assert min(stop.maximum[1], guide.maximum[1]) > max(stop.minimum[1], guide.minimum[1])
        result = query(model.backend, "inspect.interference", {"budget_s": 120})
        assert result["checked"] == len(model.contract["assembly"]["placements"])
        assert not result["unchecked"] and not result["budget_exceeded"]
        assert not result.get("truncated", False) and not result["interferences"]
        model.edits[-1]["checks"].append({"kind": "lateral_guide_stop_fit",
            "stock_height_mm": stock, "result": result})
