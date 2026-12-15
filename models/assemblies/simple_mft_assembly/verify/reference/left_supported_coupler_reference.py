"""Independent straight rail support; optional STEP from the new assembly."""
from math import pi, sqrt
import sys
import cadquery as cq


def support():
    """Finished L-section and peaked fastening holes, independent of CBPF."""
    outline = [(-17.2,0),(4.2,0),(5,.8),(5,32.2),(4.2,33),
               (0,33),(0,6),(-17.2,6),(-18,5.2),(-18,.8)]
    body = cq.Workplane("XZ").polyline(outline).close().extrude(60,both=True)
    for station,r in ((-47,4.25),(47,4.25),(-22,3.3),(22,3.3)):
        d, z = r/sqrt(2), 19.5
        cut = (cq.Workplane("YZ").moveTo(station-d,z+d)
               .threePointArc((station,z-r),(station+d,z+d))
               .lineTo(station,z+2*d).close().extrude(5))
        body = body.cut(cut)
    return body.val()


def rail_section():
    """Unperforated rail in the support frame, with exact folded radii."""
    def pt(w,h):
        return (-h,19.5+w)
    a, b = 2.5/sqrt(2), 1.25/sqrt(2)
    return (cq.Workplane("XZ")
            .moveTo(*pt(-7.5,18)).lineTo(*pt(-11,18))
            .threePointArc(pt(-11-a,15.5+a),pt(-13.5,15.5))
            .lineTo(*pt(-13.5,2.5))
            .threePointArc(pt(-11-a,2.5-a),pt(-11,0))
            .lineTo(*pt(11,0))
            .threePointArc(pt(11+a,2.5-a),pt(13.5,2.5))
            .lineTo(*pt(13.5,15.5))
            .threePointArc(pt(11+a,15.5+a),pt(11,18))
            .lineTo(*pt(7.5,18)).lineTo(*pt(7.5,16.75))
            .lineTo(*pt(11,16.75))
            .threePointArc(pt(11+b,15.5+b),pt(12.25,15.5))
            .lineTo(*pt(12.25,2.5))
            .threePointArc(pt(11+b,2.5-b),pt(11,1.25))
            .lineTo(*pt(-11,1.25))
            .threePointArc(pt(-11-b,2.5-b),pt(-12.25,2.5))
            .lineTo(*pt(-12.25,15.5))
            .threePointArc(pt(-11-b,15.5+b),pt(-11,16.75))
            .lineTo(*pt(-7.5,16.75)).close().extrude(60,both=True).val())


def overlap(a,b):
    return abs(a.intersect(b).Volume())


def check_section():
    bracket, rail = support(), rail_section()
    assert bracket.isValid() and len(bracket.Solids()) == 1
    assert rail.isValid()
    volume = 120*(23*6+5*27-4*.8**2/2)-10*(4.25**2+3.3**2)*(3*pi/4+1)
    assert abs(bracket.Volume()-volume)<1e-6
    assert abs(rail.Volume()-120*(55*1.25+pi*(2.5**2-1.25**2)))<1e-6
    assert overlap(bracket,rail)<1e-6
    # Deliberately move into each seat to demonstrate actual bearing surfaces.
    web = overlap(bracket.translate((-.01,0,0)),rail)
    foot = overlap(bracket.translate((0,0,.01)),rail)
    assert web>24 and foot>15
    print("Volume", bracket.Volume(), "web witness", web, "foot witness", foot)


def check_actual(path):
    parts = cq.importers.importStep(path).solids().vals()
    assert len(parts)==22 and all(s.isValid() for s in parts)
    nominal = support().translate((-384.5,0,-33))
    actual, = [s for s in parts if abs(s.Volume()-nominal.Volume())<.01]
    assert abs(nominal.cut(actual).Volume())<1e-5
    assert abs(actual.cut(nominal).Volume())<1e-5
    assert all(overlap(actual,s)<1e-5 for s in parts if s is not actual)
    rails = [s for s in parts if abs(s.Volume()-20410.90615091673)<.01]
    assert len(rails)==2
    for rail in rails:
        assert overlap(actual.translate((-.01,0,0)),rail)>0.1
        assert overlap(actual.translate((0,0,.01)),rail)>0.1


if __name__=="__main__":
    check_section()
    if len(sys.argv)>1:
        check_actual(sys.argv[1])
