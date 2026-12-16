"""Native assembly edits, source comparison and fit of the current installed dog."""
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
    """Verify all root edits and the original reference with explicit design deltas."""
    # Both original root settings remain native; no recompile of model source.
    changes = (("guide_rail_length_mm", 820), ("guide_rail_length_mm", 800),
               ("worktop_thickness_mm", 20), ("worktop_thickness_mm", 18))
    length = model.contract["parameters"]["guide_rail_length_mm"]["value"]
    thickness = model.contract["parameters"]["worktop_thickness_mm"]["value"]
    for (name, value), state in zip(changes, model.edit_sequence(changes), strict=True):
        if name == "guide_rail_length_mm":
            length = value
        else:
            thickness = value
        _check_edited_placements(state, model.contract, length, thickness)
        _check_work_surface(state, length, thickness)
        _check_support_rails(state)
        _check_left_corners(state)
        _check_seam_supports(state)
        _check_low_fence_back_support(state, thickness)
        _check_fence(state, thickness)
        _check_clearance(model)
    _check_hierarchy(model)
    _check_exploded_view(model)
    _check_original_reference(model)


def _check_hierarchy(model):
    """The native occurrence paths must preserve the mechanical groups."""
    def path(label):
        return tuple(model.labels[label]["path"])

    work = path("Worktop")[:-1]
    frame = path("Upper rail")[:-1]
    fence = path("Fence rail")[:-1]
    stop = path("Fence stop")[:-1]
    root = path("Guide rail")[:-1]
    assert len({work, frame, fence}) == 3
    assert work[:-1] == frame[:-1] == fence[:-1] == root
    assert path("Right extension")[:-1] == work
    for label in ["Upper rail","Lower rail","Left rail lower","Left rail upper","Left rail coupler","Lower left bracket","Upper left bracket","Lower left insert","Upper left insert","Lower seam support","Upper seam support"]:
        assert path(label)[:-1] == frame
    for label in ["Fence rail","Fence cap","Fence saddle 1","Fence saddle 2","Fence saddle 3","Low fence back support"]:
        assert path(label)[:-1] == fence
    assert stop[:-1] == fence
    assert path("Fence stop nut")[:-1] == path("Fence stop screw")[:-1] == stop
    assert path("Bench dog")[:-1] == root


def _check_exploded_view(model):
    """Check the persisted view, displayed geometry and restored physical assembly."""
    offsets = {
        "Worktop": (0, 0, 140),
        "Right extension": (150, 0, 140),
        "Guide rail": (300, 0, 530),
        "Bench dog": (0, -180, 550),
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
        "Fence rail": (0, 310, 170),
        "Fence cap": (0, 310, 225),
        "Fence saddle 1": (0, 260, -40),
        "Fence saddle 2": (0, 260, -40),
        "Fence saddle 3": (0, 260, -40),
        "Low fence back support": (0, 260, -40),
        "Fence stop": (0, 310, 250),
        "Fence stop nut": (0, 310, 215),
        "Fence stop screw": (0, 310, 295),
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
    assert len(view["moves"]) == len(wanted_moves) == 24
    assert {identity: tuple(delta) for identity, delta in view["moves"]} == wanted_moves

    physical = physical_transforms()
    bom = query(model.backend, "assembly.bom", {})
    before = {body.name: body for body in model.engine.measure()}
    assert len(before) == 24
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


def _check_edited_placements(state, contract, length, thickness):
    """Check all twenty-four physical frames and envelopes in the actual edited state."""
    # The nominal YAML is an independent world-space design contract. Only
    # guide length and the worktop upper datum change in this edit sequence.
    thickness_delta = thickness - contract["parameters"]["worktop_thickness_mm"]["value"]
    nominal_guide = contract["parameters"]["guide_rail_length_mm"]["value"]
    length_delta = length - nominal_guide
    tolerance = contract["tolerance_mm"]
    for expected in contract["assembly"]["placements"]:
        label = expected["label"]
        part = state.part(label)
        minimum = list(expected["minimum"])
        maximum = list(expected["maximum"])
        origin = list(expected["frame"]["origin"])
        if label in ("Worktop", "Right extension"):
            maximum[2] += thickness_delta
        elif label in ("Guide rail", "Bench dog", "Fence rail", "Fence cap", "Fence stop", "Fence stop nut", "Fence stop screw"):
            minimum[2] += thickness_delta
            maximum[2] += thickness_delta
            origin[2] += thickness_delta
        if label.startswith("Fence saddle ") or label == "Low fence back support":
            maximum[2] += thickness_delta
        if label == "Guide rail":
            minimum[1] -= length_delta / 2
            maximum[1] += length_delta / 2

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
    """Verify the changed stock and guide volumes, plus the installed dog."""
    guide, board = state.part("Guide rail"), state.part("Worktop")
    extension, dog = state.part("Right extension"), state.part("Bench dog")
    near(guide.size[1], length)
    near(guide.minimum[2], thickness+8.5)
    near(guide.volume, 268064.22 * length / 600, 0.05)
    near(board.maximum[2], thickness)
    # Worktop geometry is independently checked here. The full assembly
    # material inventory is already checked at nominal and baseline reopen;
    # a standalone material assertion cannot inspect one of twenty-four bodies.
    check_board(board, {**NOMINAL, "thickness_mm": thickness})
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
    """Check the identical corner interfaces and their standard bolt stations."""
    lower_insert = state.part("Lower left insert")
    upper_insert = state.part("Upper left insert")
    assert lower_insert.component == upper_insert.component
    assert state.part("Lower left bracket").component == state.part("Upper left bracket").component
    for side, positions in (("Lower", (12.5, 62.5)), ("Upper", (12.5, 62.5))):
        bracket = state.part(f"{side} left bracket")
        insert = state.part(f"{side} left insert")
        near(bracket.volume, 58804.35659717896, 0.05)
        near(bracket.maximum[2], 0)
        near(insert.volume, 6544.030830062914, 0.05)
        near(insert.maximum[2], -0.2)
        bracket.require_bores([
            *({"axis": "y", "point_mm": [p, 0, 19.5], "radius_mm": 4.25}
              for p in positions),
            *({"axis": "x", "point_mm": [0, p, 19.5], "radius_mm": 4.25}
              for p in (12.5, 62.5)),
            {"axis": "z", "point_mm": [20, 20, 0], "radius_mm": 7},
            {"axis": "z", "point_mm": [20, 20, 33], "radius_mm": 2.75},
        ])
    # Both rail patterns start at their respective outside corners.


def _check_seam_supports(state):
    """Check linked supports and both rail and wood screw axes."""
    lower = state.part("Lower seam support")
    upper = state.part("Upper seam support")
    assert lower.component == upper.component
    for part in (lower, upper):
        near(part.minimum[0], 365.5)
        near(part.maximum[0], 440.5)
        near(part.maximum[2], 0)
        near(part.volume, 56659.98315766949, 0.05)
        part.require_bores([
            *({"axis": "y", "point_mm": [x, 0, 19.5], "radius_mm": 4.25}
              for x in (12.5, 62.5)),
            *({"axis": "z", "point_mm": [x, 22, 0], "radius_mm": 7}
              for x in (25, 50)),
            *({"axis": "z", "point_mm": [x, 22, 33], "radius_mm": 2.75}
              for x in (25, 50)),
        ])
    near(lower.origin[0]+12.5, -384.5+762.5)
    near(lower.origin[0]+62.5, -384.5+812.5)
    near(upper.origin[0]-62.5, -384.5+762.5)
    near(upper.origin[0]-12.5, -384.5+812.5)


def _check_low_fence_back_support(state, thickness):
    """Back the steel without covering the cap or moving the guide."""
    part = state.part("Low fence back support")
    fence = state.part("Fence rail")
    guide = state.part("Guide rail")
    near(part.size[0], 100)
    near(part.minimum[2], -25)
    near(part.maximum[2], thickness+6)
    near(part.maximum[1], fence.maximum[1]+12)
    near(part.minimum[1], fence.maximum[1]-2.5)
    near(fence.maximum[0]-part.maximum[0], 5)
    near(guide.maximum[0]-part.maximum[0], 10)
    near(guide.minimum[2]-part.maximum[2], 2.5)
    near(part.volume, 59289.03958466885+1200*(thickness-18), 0.05)
    part.require_bores([
        {"axis": "y", "point_mm": [x, 0, -13.5], "radius_mm": 4.25}
        for x in (-25,25)
    ])


def _check_fence(state, thickness):
    """Check the shared fence datum, mounting axes and stop position."""
    fence = state.part("Fence rail")
    stop = state.part("Fence stop")
    saddles = [state.part(f"Fence saddle {i}") for i in (1, 2, 3)]
    assert len({part.component for part in saddles}) == 1
    near(fence.minimum[1], 250.5)
    near(fence.maximum[1], 277.5)
    near(fence.minimum[1] - 228, 22.5)
    near(fence.minimum[2], thickness)
    near(fence.minimum[0], -498.9)
    near(fence.maximum[0], 501.1)
    guide = state.part("Guide rail")
    cap = state.part("Fence cap")
    shoulder = -498.9+800
    near(guide.minimum[0]-shoulder, 20.8)
    # The steel and cap must finish before the modeled right edge.
    near(guide.maximum[0]-fence.maximum[0], 5)
    near(guide.minimum[2]-cap.maximum[2], .5)
    near(cap.minimum[0], shoulder-50)
    near(cap.maximum[0], fence.maximum[0])
    near(cap.size[0], 250)
    near(cap.size[1], 27)
    near(cap.minimum[2]-thickness, 1.55)
    near(cap.maximum[2]-thickness, 8)
    # Independent section integrals: web-side locator and upper tongue,
    # then the two beveled cover wings along the 200 mm low section.
    tongue = 21.6*1.15+24.1*5.3
    wings = 2*(1.45*1.9-.4**2/2)
    near(cap.volume, 250*tongue+200*wings, .05)
    rounds = [12.5+50*i for i in range(20)]
    longitudinal = [37.5+100*i for i in range(10)]
    transverse = [87.5+100*i for i in range(10)]
    area = (20*pi*6.25**2 + 10*(3.6*6.4+pi*3.2**2)
            + 10*(6.6*8.4+pi*4.2**2))
    stock_area = 55*1.25+pi*(2.5**2-1.25**2)
    removed_section = 2*1.25*(9.5+3.5)+pi*(2.5**2-1.25**2)/2
    near(fence.volume, 1000*stock_area-1.25*area-200*removed_section, .05)
    # Check actual steel heights on opposite sides of the shoulder,
    # excluding the cap from these ray queries.
    picks = query(fence.backend, "view.pick", {
        "rays": [{"origin": [x,y,thickness+30], "dir": [0,0,-1]}
                 for x,y in ((291.1,253.5),(311.1,251),(491.1,251))],
        "bodies": [fence.body["name"]], "clouds": False,
    })
    assert len(picks["hits"]) == 3 and all(picks["hits"])
    for hit, height in zip(picks["hits"], (18,6,6), strict=True):
        near(hit["point"][2], thickness+height, .0001)
    fence.require_bores([
        *({"axis": "z", "point_mm": [0,y,0], "radius_mm": 6.25} for y in rounds),
        *({"axis": "z", "point_mm": [0,y+dy,0], "radius_mm": 3.2}
          for y in longitudinal for dy in (-1.8,1.8)),
        *({"axis": "z", "point_mm": [x,y,0], "radius_mm": 4.2}
          for y in transverse for x in (-3.3,3.3)),
    ])
    # Independent CadQuery guide and chamfer reference, including the
    # slot and central nut relief in the 14.5 mm locating ridge.
    for part, origin_x in zip(saddles, (-290,-40,210), strict=True):
        near(part.origin[0], origin_x)
        near(part.volume, 49251.00916045553 + (thickness-18)*711.36, 0.05)
        near(part.size[0], 50)
        near(part.maximum[1], 297.5)
        near(part.maximum[2], thickness+23)
        near(part.minimum[1] - stop.maximum[1], 2.0)
        part.require_bores([
            *({"axis": "y", "point_mm": [0,0,z], "radius_mm": 4.25}
              for z in (-16.5, -10.5)),
        ])
    # The stop, square nut and screw occupy the front side only.
    nut = state.part("Fence stop nut")
    screw = state.part("Fence stop screw")
    near(stop.volume, 37139.57856283387, 0.05)
    near(nut.volume, (13*13-pi*4.1**2)*6.5, 0.05)
    near(screw.volume, pi*(4**2*16+12**2*8), 0.05)
    near(nut.maximum[1], 267.5)
    near(screw.maximum[1], 273)
    near(stop.size[0], 60)
    near(nut.size[0], 13)
    near(thickness+18-1.25-nut.maximum[2], 0.35)
    near(256.5-nut.minimum[1], 2.0)
    stop.require_bores([
        {"axis": "z", "point_mm": [0,10.5,18], "radius_mm": 4.25},
    ])
    nut.require_bores([
        {"axis": "z", "point_mm": [0,10.5,9.9], "radius_mm": 4.1},
    ])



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
    assert len(candidates) == 24 and all(body.closed for body in candidates)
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
        assert len(bodies) == 31
        names = {b.name for b in candidates}
        remaining = [b for b in bodies if b.name not in names]
        expected_profiles, used_profiles = profiles(), set()
        used_rails = set()
        for candidate in original_candidates:
            # The guide is shown raised for the low fence review pose.
            # Compare the historical pose explicitly, not by weakening bounds.
            guide_lift = 8.5 if candidate.name == guide_name else 0
            (reference,) = [b for b in remaining if all(
                isclose(a-(guide_lift if axis == 2 else 0), e,
                        abs_tol=0.0001, rel_tol=0)
                for key in ("minimum", "maximum")
                for axis, (a, e) in enumerate(zip(
                    getattr(candidate, key), getattr(b, key), strict=True))
            )]
            remaining.remove(reference)
            assert reference.closed
            profile = verify_known_profile(model.backend, candidate, reference,
                                           expected_profiles, used_profiles,
                                           guide_lift_mm=guide_lift)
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
