from copy import deepcopy
import math
import unittest

from cad_model_build.profile_verification import prism_expectation, verify_prism_geometry


def line(x, y):
    return {"line": [x, y]}


def arc(x, y, cx, cy, sweep):
    return {"arc": {"end": [x, y], "center": [cx, cy], "sweep_deg": sweep}}


ROUNDED = {"id": "rounded", "axis": "y", "extent": [0, 100], "loops": [{
    "start": [-430, 0], "segments": [line(430, 0), arc(434, 4, 430, 4, 90),
        line(434, 12), line(-434, 12), line(-434, 4), arc(-430, 0, -430, 4, 90)]}]}
SLOT = {"id": "slot", "axis": "x", "extent": [-434, -422], "loops": [
    {"start": [0, 12], "segments": [line(120, 12), line(120, 456), line(0, 456), line(0, 12)]},
    {"start": [70, 189], "segments": [line(70, 361), arc(100, 361, 85, 361, -180),
                                     line(100, 189), arc(70, 189, 85, 189, -180)]}]}


def observations(expected):
    body = {"name": "fixture", "closed": True, "minimum": expected["minimum"],
            "maximum": expected["maximum"], "volume_mm3": expected["volume_mm3"]}
    faces = [{"surface_type": "plane", "plane_normal": n, "centroid": center[0] if center else p, "area": a}
             for n, p, a, *center in expected["faces"]]
    faces.extend({"surface_type": "cylinder", "area": a,
                  "cylinder": {"axis": n, "origin": p, "radius": r}}
                 for n, p, r, a in expected.get("cylinders", []))
    edges = [{"start": a, "end": b, "mid": tuple((x+y)/2 for x, y in zip(a, b)),
              "length": math.dist(a, b)} for a, b in expected["edges"]]
    edges.extend({"start": b, "end": a, "mid": m, "length": l}
                 for a, b, m, l in expected.get("arc_edges", []))
    return body, faces, edges


class BoundaryTests(unittest.TestCase):
    def test_rounded_rectangle_independent_formula(self):
        e = prism_expectation(ROUNDED)
        self.assertAlmostEqual(e["volume_mm3"], 100*(868*12-2*16*(1-math.pi/4)), places=6)
        self.assertEqual(e["minimum"], (-434, 0, 0))
        self.assertEqual(e["maximum"], (434, 100, 12))
        self.assertEqual(len(e["faces"]), 6)
        self.assertEqual(len(e["cylinders"]), 2)
        self.assertEqual(len(e["edges"])+len(e["arc_edges"]), 18)
        self.assertAlmostEqual(e["arc_edges"][0][3], 2*math.pi)
        self.assertAlmostEqual(e["arc_edges"][0][2][0], 430+math.sqrt(8))
        self.assertAlmostEqual(e["arc_edges"][0][2][2], 4-math.sqrt(8))
        self.assertAlmostEqual(e["cylinders"][0][3], 200*math.pi)
        verify_prism_geometry(*observations(e), e, .05)

    def test_slot_internal_loop_independent_formula(self):
        e = prism_expectation(SLOT)
        self.assertAlmostEqual(e["volume_mm3"], 12*(120*444-30*172-math.pi*15**2), places=6)
        self.assertEqual(e["minimum"], (-434, 0, 12))
        self.assertEqual(e["maximum"], (-422, 120, 456))
        self.assertEqual(len(e["faces"]), 8)
        self.assertEqual(len(e["cylinders"]), 2)
        self.assertEqual(len(e["edges"])+len(e["arc_edges"]), 24)
        verify_prism_geometry(*observations(e), e, .05)

    def test_moved_slot_and_curved_face_mutations_are_rejected(self):
        expected = prism_expectation(SLOT)
        shifted = deepcopy(SLOT)
        hole = shifted["loops"][1]
        hole["start"][0] += 1
        for segment in hole["segments"]:
            if "line" in segment:
                segment["line"][0] += 1
            else:
                segment["arc"]["center"][0] += 1
                segment["arc"]["end"][0] += 1
        other = prism_expectation(shifted)
        self.assertEqual(expected["minimum"], other["minimum"])
        self.assertEqual(expected["maximum"], other["maximum"])
        self.assertAlmostEqual(expected["volume_mm3"], other["volume_mm3"])
        with self.assertRaises(RuntimeError):
            verify_prism_geometry(*observations(other), expected, .05)
        for change in ("radius", "axis", "center", "area", "arc_midpoint", "arc_length"):
            with self.subTest(change=change):
                b, f, e = observations(expected)
                if change == "radius":
                    f[-1]["cylinder"]["radius"] += .1
                elif change == "axis":
                    f[-1]["cylinder"]["axis"] = [0, 1, 0]
                elif change == "center":
                    f[-1]["cylinder"]["origin"] = [-434, 86, 189]
                elif change == "area":
                    f[-1]["area"] += 1
                elif change == "arc_midpoint":
                    e[-1]["mid"] = (0, 0, 0)
                elif change == "arc_length":
                    e[-1]["length"] += .1
                with self.assertRaises(RuntimeError):
                    verify_prism_geometry(b, f, e, expected, .05)

    def test_invalid_boundary_contracts(self):
        for change in ("axis", "depth", "open", "sweep", "endpoint", "repeat", "orientation", "mixed"):
            with self.subTest(change=change):
                p = deepcopy(ROUNDED)
                loop = p["loops"][0]
                if change == "axis": p["axis"] = "xy"
                elif change == "depth": p["extent"] = [100, 0]
                elif change == "open": loop["segments"].pop()
                elif change == "sweep": loop["segments"][1]["arc"]["sweep_deg"] = 270
                elif change == "endpoint": loop["segments"][1]["arc"]["end"] = [434, 5]
                elif change == "repeat": loop["segments"][2]["line"] = [-430, 0]
                elif change == "orientation": p = {**p, "loops": [{"start": [0, 0], "segments": [line(0, 1), line(1, 1), line(1, 0), line(0, 0)]}]}
                elif change == "mixed": p["xz"] = []
                with self.assertRaises(RuntimeError):
                    prism_expectation(p)
