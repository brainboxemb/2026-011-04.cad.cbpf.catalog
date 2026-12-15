from copy import deepcopy
from dataclasses import dataclass
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import Mock, patch

from cad_model_build.joint_verification import (
    drive_joint, verify_current_joint, verify_saved_joint,
)


IDENTITY = [[1,0,0,0],[0,1,0,0],[0,0,1,0],[0,0,0,1]]
TURN = [[-1,0,0,0],[0,-1,0,0],[0,0,1,0],[0,2,0,1]]
FRAME = {"origin":[0,1,0], "z":[-1,0,0], "x":[0,0,-1]}


@dataclass
class Body:
    name: str
    minimum: tuple
    maximum: tuple
    volume_mm3: float = 1
    closed: bool = True


def state(angle, requested=None):
    return {"requested_deg": angle if requested is None else requested, "value_deg": angle,
            "fixed_transform": IDENTITY, "moving_transform": IDENTITY if angle == 60 else TURN,
            "bodies": [{"minimum":[0,0,0], "maximum":[1,1,1], "volume_mm3":1,"closed":True},
                       {"minimum":[-1,0,0], "maximum":[0,1,1], "volume_mm3":1,"closed":True}]}


def fixture(angle=60):
    current = state(angle)
    joint = {"id": 9, "name":"Hinge", "type":"revolute", "flip":False,
             "errors":[], "conflicts":[], "dofs":["angle"],
             "values":[{"value":angle, "unit":"deg", "limits":[0,180]}]}
    for key, occurrence, component, z in (("a",2,1,[-1,0,0]),("b",4,3,[1,0,0])):
        joint[key] = {"occurrence":occurrence,"component":component,"resolves":True,
                      "snap":{"type":"point","point":FRAME["origin"],"z":FRAME["z"],"x":FRAME["x"]},
                      "frame":{"origin":[0,1,0],"z":z}}
    tree = {"components":[{"id":0,"bodies":[]},
        {"id":1,"bodies":["one"],"occurrences":[{"id":2,"grounded":True,"transform":IDENTITY}]},
        {"id":3,"bodies":["two"],"occurrences":[{"id":4,"grounded":False,
                                                 "transform":current["moving_transform"]}]}]}
    measured = [dict(name="one",**current["bodies"][0]),
                dict(name="two",**current["bodies"][1])]
    contract = {"tolerance_mm":0.0001,"tolerance_mm3":0.01,"unordered_bodies":True,
                "bodies":current["bodies"],
                "joint_motion":{"name":"Hinge","kind":"revolute","limits_deg":[0,180],
                    "local_frame":FRAME,"initial":state(60),"reopen_after":0,
                    "states":[state(90),state(180,181),state(0,-1),state(60)]}}
    return joint,tree,measured,contract


class JointVerificationTests(TestCase):
    def test_correct_native_initial_and_independent_geometry(self):
        joint,tree,measured,contract=fixture()
        with patch("cad_model_build.joint_verification.query",
                   side_effect=[{"joints":[joint]},tree]):
            actual=verify_current_joint(None,measured,contract)
        self.assertEqual(actual["identity"],[9,2,4,1,3])

    def test_wrong_native_joint_pose_ownership_or_geometry_is_rejected(self):
        for fault in ("angle","limit","linked","ground","transform","volume","snap","snap_type","duplicate"):
            with self.subTest(fault=fault):
                joint,tree,measured,contract=deepcopy(fixture())
                if fault=="angle": joint["values"][0]["value"]=59
                elif fault=="limit": joint["values"][0]["limits"]=[0,181]
                elif fault=="linked": joint["b"]["component"]=1
                elif fault=="ground": tree["components"][2]["occurrences"][0]["grounded"]=True
                elif fault=="transform": tree["components"][2]["occurrences"][0]["transform"]=[[0]*4]*4
                elif fault=="volume": measured[1]["volume_mm3"]=1.2
                elif fault=="snap": joint["b"]["snap"]["z"]=[1,0,0]
                elif fault=="snap_type": joint["b"]["snap"]["type"]="frame"
                joints=[joint,joint] if fault=="duplicate" else [joint]
                with patch("cad_model_build.joint_verification.query",
                           side_effect=[{"joints":joints},tree]), self.assertRaises(RuntimeError):
                    verify_current_joint(None,measured,contract)

    def test_explicit_limit_evidence_required(self):
        response={"joint":9,"errors":[],"conflicts":[],"stopped_by_contact":None,
                  "stopped_by_loop":None,"values":[{"value":180}],
                  "held":[{"requested":181,"value":180}],"warnings":["limit"]}
        with patch("cad_model_build.joint_verification.query",return_value=response):
            self.assertEqual(drive_joint(None,9,state(180,181)),response)
        with patch("cad_model_build.joint_verification.query",
                   return_value={**response,"held":[]}), self.assertRaises(RuntimeError):
            drive_joint(None,9,state(180,181))

    def test_full_motion_reopens_nondefault_and_restores(self):
        import json
        current=[60]
        saved_angles={}
        _,_,_,contract=fixture()
        engine=Mock()
        engine.measure.side_effect=lambda:[Body(**b) for b in fixture(current[0])[2]]
        engine.save.side_effect=lambda path:saved_angles.update({str(path):current[0]})
        batch=Mock()
        batch.session.return_value=(engine,None)
        def native(_,cmd,args):
            if cmd=="doc.open":
                current[0]=saved_angles.get(args["path"],60)
                return {}
            if cmd=="joint.inspect": return {"joints":[fixture(current[0])[0]]}
            if cmd=="component.list": return fixture(current[0])[1]
            if cmd=="joint.drive":
                requested=args["value"]
                current[0]=max(0,min(180,requested))
                held=[] if requested==current[0] else [{"requested":requested,"value":current[0]}]
                return {"joint":9,"errors":[],"conflicts":[],"stopped_by_contact":None,
                        "stopped_by_loop":None,"values":[{"value":current[0]}],
                        "held":held,"warnings":["limit"] if held else []}
            raise AssertionError(cmd)
        with TemporaryDirectory() as tmp:
            batch.workspace=Path(tmp)
            evidence=Path(tmp)/"joint.json"
            with patch("cad_model_build.joint_verification.query",side_effect=native), \
                 patch("cad_model_build.joint_verification.reset_document"):
                verify_saved_joint(saved=Path(tmp)/"initial.sc",batch=batch,
                                   contract=contract,baseline={"identity":[9,2,4,1,3]},
                                   evidence=evidence)
            report=json.loads(evidence.read_text())
        self.assertEqual(report["status"],"passed")
        self.assertIn("reopened",report["states"][0])
        self.assertEqual(report["states"][0]["reopened"]["joint"]["values"][0]["value"],90)
        self.assertEqual(current[0],60)
