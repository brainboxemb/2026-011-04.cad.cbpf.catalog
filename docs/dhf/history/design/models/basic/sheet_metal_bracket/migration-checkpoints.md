# Historical S107 migration checkpoints

`production-reference.step` is the unchanged production CAD build's
`build:dev/models/sheet-metal-bracket/model.step` Git blob
`c6323c6ebe53cfcdc5f5af10e0578235ab646326`. It predates the S106 port.
The original supplied SolidCraft JSON and SC are retained in the model owner's reference directory.
The fixed edge picks, sheet rule and feature sequence are copied from that
source, not reverse-engineered from the new candidate.

Accepted and activated on dev via PR #7. The earlier process-disabled
notes below are historical evidence. See [migration report](qualification.md)
for final qualification, timing and review.

Transferred from the historical diagnostic PR brainboxemb/2026-011-02.cad.solidcraft#497 at d05b06c2117a5ab3949d1f23ddc40b308e4357a4. Current S107 CBPF pin is retained. The source change is namespace-only; independent reference and parked status remain unchanged.

## Recorded S107 evidence

Reconciled branch e048702c, focused full run 47660380857: all ten native
input parameters, three edit/restore pairs, closed baseline and unchanged
original STEP passed. Maximum STEP surface deviation 3.0316726906676195e-10
mm, volume delta 1.4588295016437769e-9 mm³. Native 5.77 s, host pipeline
28.16 s. Long flange height 30→35 increases max X by 5·cot(60°) and max Z
by 5 mm; restoration returns the original envelope and volume. The formula
is a candidate corner-intersection contract, not evidence that the source
model was independently edited. Additional hem edit and native command
inventory checks are requested; keep process:false until reviewed.

Run 47660692398 at 99ed5e9a passed all eight edit/restore states and the
native sheet feature inventory (one rule, three sheet.flange, one sheet.hem).
The 8→10 mm hem extension adds exactly 240 mm³, consistent with the full
60 mm hem width and 2 mm thickness, with the original outer envelope unchanged.
Native 5.47 s, pipeline 19.15 s. Tighten this analytic volume check and probe
the separate end flange and shared sheet-rule thickness. Keep default STEP
and tolerances unchanged. No activation before these tests are evaluated.

Run 47660860942 at fdb46327 passed six edit/restore pairs including the
separate end flange and the shared thickness rule (2→2.5→2); all ten
parameter definitions, native feature counts and unchanged STEP passed.
Native 5.90 s, pipeline 20.51 s. Extend only the missing authored angle,
bend-radius and K-factor edit contracts, plus one actual edited reopen of
the thickness state, without repeating any existing parameter transaction.
The angle checks prove geometric change and restoration, not a fully
independent edited STEP shape. These remaining tests precede activation.

Run 47661289639 at 8e97dffc passed all ten edit/restore pairs (20 native
transactions), exact default STEP, native history, and the representative
edited thickness save/reopen before restoration. Bend R2.5/4.5 surfaces
and K factor 0.45→0.44 were independently inspected. Native 9.63 s, host
27.77 s. The angle edits show native geometry changes and exact restore;
these are not separately exported edited STEP references. Request the
activation candidate with the native four-bend flat-pattern inventory
checked on the existing K-factor states. No new parameter transactions or
upstream change. Only the single bracket owner is selected for full CI.

Activation candidate 5579e279 / run 47661604990 passed all 20 edits, native
STEP and real native flat-pattern inspection with four bends. Default
flat bounding size 147.172436292×113.047786842×2 mm; the K=.45 state gives
147.256212096×113.110618696×2 mm. The independent bend allowance formula
BA = radians(angle) * (R + K*t) matches both states, including the inherited
0.01 mm-gap hem (R=.005). Encode that formula and the 90/90/60/180-degree
source bend inventory as the final model-owned check. This qualifies native
flat-pattern observation, not DXF/PDF manufacturing export or physical
fabrication. No changes to model geometry or original STEP.
