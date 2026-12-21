"""Guide-length edits, source comparison and fit of the installed MFT."""
from __future__ import annotations

from typing import TYPE_CHECKING

from dataclasses import asdict
from hashlib import sha256
from models.assemblies.simple_mft_assembly.verify.mft_profiles import profiles, verify_known_profile
from models.assemblies.simple_mft_assembly.verify.rail_profiles import verify_rail_pair, verify_historical_left
from models.components.simple_mft.verify.worktop_geometry import NOMINAL, check_board
from math import isclose, pi, sqrt
from pathlib import Path
from tempfile import TemporaryDirectory

from cad_model_build.reference_verification import reference_bytes
from cad_model_build.snapshot_batch import query

if TYPE_CHECKING:
    from cad_model_build.model_probe import NativeModelProbe

REFERENCE = {
    "file": "reference/production-reference.step",
    "git_blob": "bd448bd374ceb9560e8eb011d239a93a6c8813a8",
    "tolerance_mm": 0.05, "volume_tolerance_mm3": 0.05, "spacing_mm": 1,
}


def test_native_assembly_edits(model: NativeModelProbe) -> None:
    """Verify the guide adjustment and the original reference."""
    changes = (("guide_rail_length_mm", 820), ("guide_rail_length_mm", 800))
    thickness = 18  # Independent installed MDF stock dimension.
    for (_, length), state in zip(changes, model.edit_sequence(changes), strict=True):
        _check_edited_placements(state, model.contract, length)
        _check_work_surface(state, length, thickness)
        _check_support_rails(state)
        _check_left_corners(state)
        _check_seam_supports(state)
        _check_clearance(model)
    _check_stock_height_preserves_lateral_guide_stops(model)
    _check_hierarchy(model)
    _check_exploded_view(model)
    _check_original_reference(model)


def _check_stock_height_preserves_lateral_guide_stops(model):
    heights = (6, 22, 18)
    # Independent finished-solid reconstruction, recorded in Change 0204.
    volume = 17163.596793233 + 7*(399+279-7.5)
    changes = tuple(("workpiece_thickness_mm", height) for height in heights)
    for stock, state in zip(heights, model.edit_sequence(changes), strict=True):
        _check_edited_placements(state, model.contract, 800, stock)
        guide = state.part("Guide rail")
        near(guide.minimum[0], 436.3)
        near(guide.maximum[0], 620.5)
        fence = state.part("Rear fence")
        near(fence.size[0], 800)
        near(fence.maximum[2]-18, 20)
        # Right face of the fully supported leftmost 40 mm stop.
        near(guide.maximum[0] - (fence.minimum[0]+state.part("Stop block").size[0]), 1000)
        near(guide.maximum[0] - state.part("Upper rail").maximum[0], 5)
        near(guide.maximum[0] - state.part("Lower rail").maximum[0], 5)
        near(guide.minimum[2], 18+stock)
        near(guide.maximum[2], 28.5+stock)
        near(state.part("Stop block").maximum[0], 380.5)
        for side in ("Front", "Rear"):
            board = state.part(f"{side} bearing")
            stop = state.part(f"{side} guide stop")
            near(board.minimum[0], 415.3)
            near(board.size[0], 200)
            near(guide.maximum[0]-board.maximum[0], 5.2)
            near(board.maximum[2], 18)
            near(stop.minimum[0], 413.3)
            near(stop.maximum[0], 480.3)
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
            # is a 183 mm² chamfered face at the top of the wood.
            head_bottom = [face for face in faces
                           if face.get("plane_normal") is not None
                           and isclose(face["plane_normal"][2], -1, abs_tol=1e-8)
                           and isclose(face["centroid"][2], board.maximum[2], abs_tol=0.01)]
            assert len(head_bottom) == 1, head_bottom
            near(head_bottom[0]["area"], 183, 0.05)
            near(head_bottom[0]["centroid"][0], guide.minimum[0]-11.5)
            near(head_bottom[0]["centroid"][1],
                 stop.origin[1] + (-3.979963570 if side == "Rear" else 3.979963570))
            head_top = [face for face in faces
                        if face.get("plane_normal") is not None
                        and isclose(face["plane_normal"][2], 1, abs_tol=1e-8)
                        and isclose(face["centroid"][2], stop.maximum[2], abs_tol=0.01)]
            assert len(head_top) == 1, head_top
            near(head_top[0]["area"], 293.656854249, 0.05)
            assert min(stop.maximum[2], guide.maximum[2]) > guide.minimum[2]
            assert min(stop.maximum[1], guide.maximum[1]) > max(stop.minimum[1], guide.minimum[1])
        result = query(model.backend, "inspect.interference", {"budget_s": 120})
        assert result["checked"] == len(model.contract["assembly"]["placements"])
        assert not result["unchecked"] and not result["budget_exceeded"]
        assert not result.get("truncated", False) and not result["interferences"]
        model.edits[-1]["checks"].append({"kind": "lateral_guide_stop_fit",
            "stock_height_mm": stock, "result": result})



def _check_hierarchy(model):
    """The native occurrence paths must preserve the mechanical groups."""
    def path(label):
        return tuple(model.labels[label]["path"])

    work = path("Worktop")[:-1]
    frame = path("Upper rail")[:-1]
    fence = path("Rear fence")[:-1]
    stop = path("Stop block")[:-1]
    root = path("Guide rail")[:-1]
    assert len({work, frame, fence}) == 3
    assert work[:-1] == frame[:-1] == fence[:-1] == root
    assert path("Right extension")[:-1] == work
    for label in ["Upper rail","Lower rail","Left rail lower","Left rail upper","Left rail coupler","Lower left bracket","Upper left bracket","Lower left insert","Upper left insert","Lower seam support","Upper seam support"]:
        assert path(label)[:-1] == frame
    for label in ["Rear fence", "Rear bearing", "Rear guide stop", "Rear bearing M8 bolt 1", "Rear bearing M8 channel nut 1", "Rear bearing M8 bolt 2", "Rear bearing M8 channel nut 2", "Front bearing", "Front guide stop", "Front bearing M8 bolt 1", "Front bearing M8 channel nut 1", "Front bearing M8 bolt 2", "Front bearing M8 channel nut 2", "Rear fence M8 bolt 1", "Rear fence M8 channel nut 1", "Rear fence M8 bolt 2", "Rear fence M8 channel nut 2", "Rear fence M8 bolt 3", "Rear fence M8 channel nut 3"]:
        assert path(label)[:-1] == fence
    assert stop[:-1] == fence
    assert path("M6 clamp screw")[:-1] == stop
    assert path("Bench dog")[:-1] == root


def _check_exploded_view(model):
    """Check the persisted view, displayed geometry and restored physical assembly."""
    offsets = {
        "Worktop": (0, 0, 140),
        "Right extension": (150, 0, 140),
        "Upper rail": (0, 500, -470),
        "Lower rail": (0, -220, 0),
        "Left rail lower": (-170, -60, 0),
        "Left rail upper": (-170, 60, 0),
        "Left rail coupler": (-240, 0, -50),
        "Lower left bracket": (-310, -210, -75),
        "Upper left bracket": (-310, 210, -405),
        "Lower left insert": (-230, -145, -30),
        "Upper left insert": (-230, 145, -250),
        "Lower seam support": (0, -180, -100),
        "Upper seam support": (0, 180, -100),
        "Guide rail": (300, 0, 530),
        "Rear fence": (0, 310, 170),
        "Rear bearing": (0, 310, 170),
        "Rear guide stop": (0, 310, 210),
        "Rear bearing M8 bolt 1": (0, 410, 100),
        "Rear bearing M8 channel nut 1": (0, 180, -80),
        "Rear bearing M8 bolt 2": (0, 410, 100),
        "Rear bearing M8 channel nut 2": (0, 180, -80),
        "Front bearing": (0, -310, 170),
        "Front guide stop": (0, -310, 210),
        "Front bearing M8 bolt 1": (0, -410, 100),
        "Front bearing M8 channel nut 1": (0, -180, -80),
        "Front bearing M8 bolt 2": (0, -410, 100),
        "Front bearing M8 channel nut 2": (0, -180, -80),
        "Rear fence M8 bolt 1": (0, 410, 100),
        "Rear fence M8 channel nut 1": (0, 180, -80),
        "Rear fence M8 bolt 2": (0, 410, 100),
        "Rear fence M8 channel nut 2": (0, 180, -80),
        "Rear fence M8 bolt 3": (0, 410, 100),
        "Rear fence M8 channel nut 3": (0, 180, -80),
        "Stop block": (0, 310, 250),
        "M6 clamp screw": (0, 420, 250),
        "Bench dog": (0, -180, 550),
    }

    def physical_transforms():
        tree = query(model.backend, "component.list", {})
        return {row["id"]: row["transform"]
                for component in tree["components"]
                for row in component.get("occurrences", [])}

    (view,) = query(model.backend, "explode.list", {})["views"]
    assert view["name"] == "Assembly review"
    wanted_moves = {model.labels[label]["path"][-1]: delta
                    for label, delta in offsets.items()}
    assert len(view["moves"]) == len(wanted_moves) == 36
    assert {identity: tuple(delta) for identity, delta in view["moves"]} == wanted_moves

    physical = physical_transforms()
    bom = query(model.backend, "assembly.bom", {})
    before = {body.name: body for body in model.engine.measure()}
    assert len(before) == 36
    mass = query(model.backend, "assembly.mass_properties", {"every_placement": True})
    names_by_path = {tuple(row["path"]): row["bodies"][0]["name"]
                     for row in mass["occurrences"] if row["bodies"]}
    moves_by_body = {names_by_path[tuple(model.labels[label]["path"])]: delta
                     for label, delta in offsets.items()}
    assert set(moves_by_body) == set(before)
    try:
        query(model.backend, "explode.show", {"view": view["id"]})
        displayed = {body.name: body for body in model.engine.measure()}
        assert displayed.keys() == before.keys()
        for name, body in displayed.items():
            source = before[name]
            assert body.closed and source.closed
            near(body.volume_mm3, source.volume_mm3, 0.05)
            for actual, nominal, shift in zip(body.minimum, source.minimum,
                                               moves_by_body[name], strict=True):
                near(actual, nominal + shift)
            for actual, nominal, shift in zip(body.maximum, source.maximum,
                                               moves_by_body[name], strict=True):
                near(actual, nominal + shift)
        assert physical_transforms() == physical
        assert query(model.backend, "assembly.bom", {}) == bom
    finally:
        query(model.backend, "explode.show", {"view": None})

    restored = {body.name: body for body in model.engine.measure()}
    assert restored.keys() == before.keys()
    for name, body in restored.items():
        source = before[name]
        assert body.closed and source.closed
        near(body.volume_mm3, source.volume_mm3, 0.05)
        for actual, expected in zip(body.minimum + body.maximum,
                                    source.minimum + source.maximum, strict=True):
            near(actual, expected)
    assert physical_transforms() == physical
    assert query(model.backend, "assembly.bom", {}) == bom
    _check_clearance(model)
    model.edits[-1]["checks"].append({
        "kind": "exploded_presentation", "view": view["name"],
        "moves": offsets, "displayed_bodies": len(displayed),
        "physical_transforms_unchanged": True, "bom_unchanged": True,
        "assembled_state_restored": True,
    })


def _check_edited_placements(state, contract, length, stock=18):
    """Check all physical frames and envelopes after each guide edit."""
    # Only the guide changes length or height. All other nominal envelopes stay fixed.
    nominal_guide = contract["parameters"]["guide_rail_length_mm"]["value"]
    length_delta = length - nominal_guide
    tolerance = contract["tolerance_mm"]
    for expected in contract["assembly"]["placements"]:
        label = expected["label"]
        part = state.part(label)
        minimum = list(expected["minimum"])
        maximum = list(expected["maximum"])
        origin = list(expected["frame"]["origin"])
        if label == "Guide rail":
            minimum[1] -= length_delta / 2
            maximum[1] += length_delta / 2
            minimum[2] += stock - 18
            maximum[2] += stock - 18
            origin[2] += stock - 18

        for actual, wanted in ((part.minimum, minimum), (part.maximum, maximum),
                               (part.origin, origin)):
            for measured, value in zip(actual, wanted, strict=True):
                near(measured, value, tolerance)
        for axis in ("x", "y", "z"):
            for actual, wanted in zip(part.placement["frame"][axis],
                                      expected["frame"][axis], strict=True):
                near(actual, wanted, 1e-8)
        part.observations.append({
            "kind": "edited_placement", "label": label,
            "frame": part.placement["frame"],
            "minimum": part.minimum, "maximum": part.maximum,
        })


def _check_work_surface(state, length, thickness):
    """Verify fixed stock, the changed guide volume and the installed dog."""
    guide, board = state.part("Guide rail"), state.part("Worktop")
    extension, dog = state.part("Right extension"), state.part("Bench dog")
    near(guide.size[1], length)
    near(guide.minimum[2], thickness+18)
    near(guide.volume, 268064.22 * length / 600, 0.05)
    near(board.maximum[2], thickness)
    # Worktop geometry is independently checked here. The full assembly
    # material inventory is already checked at nominal and baseline reopen;
    # a standalone material assertion cannot inspect one of the assembly bodies.
    check_board(board, NOMINAL)
    near(extension.maximum[2], thickness)
    near(extension.volume, 195 * 555 * thickness, 0.05)
    near(dog.origin[2], thickness)
    near(dog.volume, 11654.439532946024, 0.05)


def _check_support_rails(state):
    """Check linked rail identity, complete opening axes and section volume."""
    upper, lower, left_lower, left_upper = (state.part(label) for label in
        ("Upper rail", "Lower rail", "Left rail lower", "Left rail upper"))
    assert upper.component == lower.component != left_lower.component
    assert left_lower.component == left_upper.component
    for rail, length_axis, rail_length in ((upper, 0, 1000),
            (lower, 0, 1000), (left_lower, 1, 259.5), (left_upper, 1, 259.5)):
        near(rail.maximum[2], 0)
        near(rail.minimum[2], -27)
        near(rail.size[length_axis], rail_length)
        # Independently enumerate every complete profile and its arc axes.
        rounds = [12.5 + 50 * i for i in range(41)
                  if 12.5 + 50 * i + 6.25 <= rail_length]
        longitudinal = [37.5 + 100 * i for i in range(21)
                        if 42.5 + 100 * i <= rail_length]
        transverse = [87.5 + 100 * i for i in range(21)
                      if 91.7 + 100 * i <= rail_length]
        assert len(rounds) + len(longitudinal) + len(transverse) == (40 if rail_length == 1000 else 10)
        stations = ([(0, y, 6.25) for y in rounds]
                    + [(0, y + dy, 3.2) for y in longitudinal for dy in (-1.8, 1.8)]
                    + [(x, y, 4.2) for y in transverse for x in (-3.3, 3.3)])
        area = (len(rounds) * pi * 6.25**2
                + len(longitudinal) * (3.6 * 6.4 + pi * 3.2**2)
                + len(transverse) * (6.6 * 8.4 + pi * 4.2**2))
        near(rail.volume, (55 * 1.25 + pi * (2.5**2 - 1.25**2))
             * rail_length - 1.25 * area, 0.05)
        rail.require_bores([
            {"axis": "z", "point_mm": [x, y, 0], "radius_mm": radius}
            for x, y, radius in stations
        ])


    coupler = state.part("Left rail coupler")
    # Integrate the L-section, four exposed bevels and peaked openings.
    # Each opening consists of a 270-degree sector and tangent roof.
    section = 23*6 + 5*27 - 4*0.8**2/2
    holes = 2*(4.25**2+3.3**2)*(3*pi/4+1)
    near(coupler.volume, 120*section - 5*holes, 0.05)
    near(coupler.size[2], 33)
    near(coupler.size[0], 23)
    near(coupler.size[1], 120)
    # The fixing wall starts at the outer back-web surface; the foot
    # spans the whole rail depth and seats both rail bottoms at Z=-27.
    for rail in (left_lower, left_upper):
        near(coupler.origin[0], rail.maximum[0])
        near(coupler.minimum[0], rail.minimum[0])
        near(coupler.minimum[2]+6, rail.minimum[2])
        near(coupler.maximum[2], rail.maximum[2])
    coupler.require_bores([
        *({"axis": "x", "point_mm": [0,y,19.5], "radius_mm": 4.25} for y in (-47,47)),
        *({"axis": "x", "point_mm": [0,y,19.5], "radius_mm": 3.3} for y in (-22,22)),
    ])
    near(left_lower.maximum[1], 0)
    near(left_upper.minimum[1], 0)
    near(259.5-212.5, 47)
    near(259.5-237.5, 22)


def _check_left_corners(state):
    """Check the handed corners, unchanged inserts and all four rail axes."""
    lower_insert = state.part("Lower left insert")
    upper_insert = state.part("Upper left insert")
    assert lower_insert.component == upper_insert.component
    lower = state.part("Lower left bracket")
    upper = state.part("Upper left bracket")
    assert lower.component != upper.component
    for bracket, insert, x, y in ((lower, lower_insert, 34, 118),
                                  (upper, upper_insert, 118, 34)):
        near(bracket.volume, 103559.93202487352, 0.05)
        near(bracket.maximum[2], 0)
        near(insert.volume, 6544.030830062914, 0.05)
        near(insert.maximum[2], -0.2)
        bracket.require_bores([
            *({"axis": "y", "point_mm": [p, 0, 19.5], "radius_mm": 4.25}
              for p in (12.5, 62.5)),
            *({"axis": "x", "point_mm": [0, p, 19.5], "radius_mm": 4.25}
              for p in (12.5, 62.5)),
            {"axis": "z", "point_mm": [x, y, 0], "radius_mm": 9},
            {"axis": "z", "point_mm": [x, y, 33], "radius_mm": 4.25},
        ])
    near(lower.origin[0]+34, -350.5)
    near(lower.origin[1]+118, -141.5)
    near(upper.origin[0]+34, -350.5)
    near(upper.origin[1]-118, 141.5)


def _check_seam_supports(state):
    """Check the handed support axes against the measured board inserts."""
    lower = state.part("Lower seam support")
    upper = state.part("Upper seam support")
    assert lower.component != upper.component
    for part, x in ((lower, 35), (upper, 90)):
        near(part.minimum[0], 315.5)
        near(part.maximum[0], 440.5)
        near(part.maximum[2], 0)
        near(part.volume, 94152.32520618026, 0.05)
        part.require_bores([
            *({"axis": "y", "point_mm": [station, 0, 19.5], "radius_mm": 4.25}
              for station in (12.5, 112.5)),
            {"axis": "z", "point_mm": [x, 118, 0], "radius_mm": 9},
            {"axis": "z", "point_mm": [x, 118, 33], "radius_mm": 4.25},
        ])
    near(lower.origin[0]+35, 350.5)
    near(upper.origin[0]-90, 350.5)
    near(lower.origin[1]+118, -141.5)
    near(upper.origin[1]-118, 141.5)
    near(lower.origin[0]+12.5, -384.5+712.5)
    near(lower.origin[0]+112.5, -384.5+812.5)
    near(upper.origin[0]-112.5, -384.5+712.5)
    near(upper.origin[0]-12.5, -384.5+812.5)


def _check_clearance(model):
    """Require a complete native interference observation after each root edit."""
    # Nominal contacts are empty: no unintended overlapping material is allowed.
    result = query(model.backend, "inspect.interference", {"budget_s": 120})
    assert result["checked"] == len(model.contract["assembly"]["placements"])
    assert not result["unchecked"] and not result["budget_exceeded"]
    assert not result.get("truncated", False) and not result["interferences"]
    model.edits[-1]["checks"].append({"kind": "edited_interference", "result": result})


def near(a, b, tol=0.01):
    """Assert an independently derived numerical relationship."""
    assert isclose(a, b, abs_tol=tol, rel_tol=0), (a, b)


def _check_original_reference(model: NativeModelProbe) -> None:
    """Verify the immutable original assembly and documented design differences."""
    candidates = model.engine.measure()
    assert len(candidates) == 36 and all(body.closed for body in candidates)
    # Select the six retained physical occurrences by their checked paths,
    # not by excluding volumes of new parts. The support design may change
    # without changing which components have a historical reference.
    labels = ("Worktop", "Right extension", "Guide rail",
              "Upper rail", "Lower rail", "Bench dog")
    mass = query(model.backend, "assembly.mass_properties", {"every_placement": True})
    paths = {tuple(model.labels[label]["path"]) for label in labels}
    selected = [row for row in mass["occurrences"] if tuple(row["path"]) in paths]
    assert len(selected) == len(paths) == len(labels) == 6
    assert all(len(row["bodies"]) == 1 for row in selected)
    historical_names = {row["bodies"][0]["name"] for row in selected}
    guide_path = tuple(model.labels["Guide rail"]["path"])
    guide_name, = [row["bodies"][0]["name"] for row in selected
                   if tuple(row["path"]) == guide_path]
    original_candidates = [b for b in candidates if b.name in historical_names]
    assert len(original_candidates) == 6
    source = Path(__file__).resolve().parents[1] / "cbpf" / "model.py"
    data = reference_bytes(source, REFERENCE)
    with TemporaryDirectory(prefix="mft-reference-", dir=model.saved.parent) as tmp:
        target = Path(tmp) / "production-reference.step"
        target.write_bytes(data)
        imported = query(model.backend, "file.insert_step", {
            "path": str(target.resolve()), "name": "OriginalMFT", "link": False,
        })
        assert imported["content_sha256"] == sha256(data).hexdigest()
        bodies = model.engine.measure()
        assert len(bodies) == 43
        names = {b.name for b in candidates}
        remaining = [b for b in bodies if b.name not in names]
        expected_profiles, used_profiles = profiles(), set()
        used_rails = set()
        for candidate in original_candidates:
            # The guide is shown raised for the low fence review pose.
            # Compare the historical pose explicitly, not by weakening bounds.
            guide_lift = 18 if candidate.name == guide_name else 0
            guide_shift = 114.4 if candidate.name == guide_name else 0
            (reference,) = [b for b in remaining if all(
                isclose(a-(guide_lift if axis == 2 else guide_shift if axis == 0 else 0), e,
                        abs_tol=0.0001, rel_tol=0)
                for key in ("minimum", "maximum")
                for axis, (a, e) in enumerate(zip(
                    getattr(candidate, key), getattr(b, key), strict=True))
            )]
            remaining.remove(reference)
            assert reference.closed
            profile = verify_known_profile(model.backend, candidate, reference,
                                           expected_profiles, used_profiles,
                                           guide_lift_mm=guide_lift, guide_shift_mm=guide_shift)
            if profile is not None:
                model.edits[-1]["checks"].append(profile)
                print(f"Simple MFT independent profile: {profile['profile']}", flush=True)
                continue
            if isclose(candidate.volume_mm3, 11654.439532946024, abs_tol=0.05, rel_tol=0):
                # The historical dog predates the accepted logo and Installed state.
                # Do not silently relax the historical STEP gate for the other six.
                # The independent current Installed volume is from the component's
                # CadQuery oracle. Check the current logo's native surface too.
                near(candidate.minimum[2], -2)
                near(candidate.maximum[2], 38)
                points = [(0, 2), (-sqrt(3), -1), (sqrt(3), -1),
                          (0, 0), (0, -2), (-sqrt(3), 1), (sqrt(3), 1),
                          (0, 4), (2 * sqrt(3), 0), (-2 * sqrt(3), 0), (5, 0)]
                heights = [38, 38, 38, 37.4, 37.4, 37.4, 37.4, 37.4, 37.4, 37.4, 38]
                picks = query(model.backend, "view.pick", {
                    "rays": [{"origin": [304+x, -228+y, 43], "dir": [0, 0, -1]}
                             for x, y in points],
                    "bodies": [candidate.name], "clouds": False,
                })
                assert len(picks["hits"]) == len(heights) and all(picks["hits"])
                for hit, z in zip(picks["hits"], heights, strict=True):
                    near(hit["point"][2], z, 0.0001)
                # The old sampled result was not an assertion: the approved
                # current logo/installed geometry intentionally differs.
                # Retain exact original stock signature and archived comparison,
                # and the independent current geometry and eleven logo picks.
                near(reference.volume_mm3, 11711.202666878027, 0.05)
                model.edits[-1]["checks"].append({
                    "kind": "current_installed_dog_with_approved_logo",
                    "candidate": asdict(candidate), "historical_reference": asdict(reference),
                    "migration_evidence_run": 47880199845, "logo_hits": picks["hits"],
                })
                continue
            rail = verify_rail_pair(model.backend, candidate, reference)
            assert rail is not None, "Unrecognized original MFT rail"
            assert rail["position"] not in used_rails
            used_rails.add(rail["position"])
            model.edits[-1]["checks"].append(rail)
            print(f"Simple MFT independent folded rail: {rail['position']}", flush=True)
        assert used_rails == {"upper", "lower"}
        assert used_profiles == set(expected_profiles), "Missing independent MFT profiles"
        (historical_left,) = remaining
        model.edits[-1]["checks"].append(verify_historical_left(model.backend, historical_left))
