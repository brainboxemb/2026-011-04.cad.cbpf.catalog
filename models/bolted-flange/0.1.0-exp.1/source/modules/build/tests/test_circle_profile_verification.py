from copy import deepcopy
from math import dist, pi
from unittest import TestCase

from cad_model_build.profile_verification import prism_expectation, verify_prism_geometry


PROFILE = {"id":"plate","axis":"z","extent":[0,2],"loops":[
    {"start":[0,0],"segments":[{"line":[10,0]},{"line":[10,10]},{"line":[0,10]},{"line":[0,0]}]},
    {"circle":{"center":[2,3],"radius":1}},
]}


def observed(cx=2,cy=3,azimuth=(0,1)):
    area=100-pi
    body={"closed":True,"minimum":[0,0,0],"maximum":[10,10,2],"volume_mm3":2*area}
    faces=[{"surface_type":"plane","plane_normal":normal,"centroid":center,"area":size}
           for normal,center,size in (
               ([0,0,-1],[5,5,0],area),([0,0,1],[5,5,2],area),
               ([0,-1,0],[5,0,1],20),([1,0,0],[10,5,1],20),
               ([0,1,0],[5,10,1],20),([-1,0,0],[0,5,1],20))]
    faces.append({"surface_type":"cylinder","cylinder":{"axis":[0,0,1],
        "origin":[cx,cy,0],"radius":1},"area":4*pi})
    corners=[(0,0),(10,0),(10,10),(0,10)]
    edges=[]
    def line(a,b):
        edges.append({"start":a,"end":b,"mid":[(x+y)/2 for x,y in zip(a,b)],"length":dist(a,b)})
    for a,b in zip(corners,corners[1:]+corners[:1]):
        line((*a,0),(*b,0))
        line((*a,2),(*b,2))
        line((*a,0),(*a,2))
    dx,dy=azimuth
    for z in (0,2):
        edges.append({"start":[cx+dx,cy+dy,z],"end":[cx+dx,cy+dy,z],
                      "mid":[cx-dx,cy-dy,z],"length":2*pi})
    line((cx+dx,cy+dy,0),(cx+dx,cy+dy,2))
    return body,faces,edges


class CircleProfileTests(TestCase):
    def test_complete_circle_arbitrary_seam_azimuth(self):
        expected=prism_expectation(PROFILE)
        self.assertAlmostEqual(expected["volume_mm3"],2*(100-pi))
        for azimuth in ((0,1),(1,0),(-1,0)):
            verify_prism_geometry(*observed(azimuth=azimuth),expected,0.05)

    def test_equal_volume_shifted_circle_is_rejected(self):
        with self.assertRaises(RuntimeError):
            verify_prism_geometry(*observed(cx=3,cy=3),prism_expectation(PROFILE),0.05)

    def test_bad_circle_edge_or_seam_is_rejected(self):
        expected=prism_expectation(PROFILE)
        for defect in ("circumference","mid","seam","missing"):
            with self.subTest(defect=defect):
                body,faces,edges=deepcopy(observed())
                if defect=="circumference": edges[-3]["length"]+=0.1
                elif defect=="mid": edges[-3]["mid"]=[2,3,0]
                elif defect=="seam": edges[-1]["end"]=[2,2,2]
                elif defect=="missing": edges.pop()
                with self.assertRaises(RuntimeError):
                    verify_prism_geometry(body,faces,edges,expected,0.05)

    def test_invalid_full_circle_contract(self):
        for loops in ([{"circle":{"center":[2,3],"radius":1}}],
                      [PROFILE["loops"][0],{"circle":{"center":[2,3],"radius":0}}],
                      [PROFILE["loops"][0],{"circle":{"center":[2,3],"radius":float("nan")}}]):
            with self.subTest(loops=loops),self.assertRaises(RuntimeError):
                prism_expectation({**PROFILE,"loops":loops})
