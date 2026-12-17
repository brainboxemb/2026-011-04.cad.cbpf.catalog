"""Verify the compact guide seats follow the installed stock height."""
from math import isclose, pi

from cad_model_build.snapshot_batch import query


def _near(actual, expected, tolerance=0.01):
    assert isclose(actual, expected, abs_tol=tolerance, rel_tol=0), (
        f"Expected {expected}, observed {actual}")


def _support_volume(thickness):
    # Independent rectangular shelf and flange, less two through countersinks.
    radius, head_radius, wall = 2.25, 4.5, 5
    cone_depth = head_radius - radius
    hole = pi * ((wall-cone_depth)*radius**2
                 + cone_depth*(head_radius**2 + head_radius*radius + radius**2)/3)
    return 60*23*thickness + 60*5*18 - 2*hole


def _check_fit(state, stock):
    guide = state.part("Guide rail")
    _near(guide.minimum[0], 321.9)
    _near(guide.maximum[0], 506.1)
    _near(guide.minimum[2], 18 + stock)
    _near(guide.maximum[2], 28.5 + stock)
    _near(guide.volume, 357418.96, 0.05)
    stop = state.part("Stop block")
    _near(stop.maximum[0], 317.4)
    _near(guide.minimum[0] - stop.maximum[0], 4.5)
    for side in ("Front", "Rear"):
        board = state.part(f"{side} bearing")
        support = state.part(f"{side} guide support")
        _near(board.minimum[0], 317.9)
        _near(board.maximum[0], 501.1)
        _near(board.maximum[2], 18)
        _near(support.minimum[0], 321.9)
        _near(support.maximum[0], 381.9)
        _near(support.minimum[2], 0)
        _near(support.maximum[2], guide.minimum[2])
        _near(support.size[1], 23)
        _near(support.volume, _support_volume(stock), 0.05)
        # Shelf lies across the full 18 mm wooden edge; the 5 mm flange
        # sits outside the board, not inside it.
        if side == "Rear":
            _near(support.minimum[1], board.minimum[1])
            _near(support.maximum[1], board.maximum[1] + 5)
        else:
            _near(support.minimum[1], board.minimum[1] - 5)
            _near(support.maximum[1], board.maximum[1])


def test_stock_height_moves_supports_and_guide_together(model):
    heights = (6, 22, 18)
    changes = tuple(("workpiece_thickness_mm", height) for height in heights)
    for height, state in zip(heights, model.edit_sequence(changes), strict=True):
        _check_fit(state, height)
        result = query(model.backend, "inspect.interference", {"budget_s": 120})
        assert result["checked"] == len(model.contract["assembly"]["placements"])
        assert not result["unchecked"] and not result["budget_exceeded"]
        assert not result.get("truncated", False) and not result["interferences"]
        model.edits[-1]["checks"].append({"kind": "guide_support_fit",
            "stock_height_mm": height, "result": result})
