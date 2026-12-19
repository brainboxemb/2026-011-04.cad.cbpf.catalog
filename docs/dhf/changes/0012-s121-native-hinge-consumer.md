# Native Hinge consumer on CBPF S121

| Field | Value |
| --- | --- |
| Status | Accepted on DEV; included in MAIN S121 promotion |

## Objective

Adopt actual native revolute motion for the supplied Hinge design.

## Previous situation and problem

The catalog needed actual joint behavior, not a static pose surrogate or duplicate generic engine tests.

## Implemented changes

Restored canonical public Hinge source with original JSON/SC and independent leaf evidence; corrected bottom-rim normal to −X. Added reusable explicit joint_motion expectation for initial native snap/grounding, declared drives, limits, saved nondefault pose and restoration. Activated only after S121 accepted and focused evidence.

## Verification method

Unit wrong/malformed joint/pose/body/limit tests; full native two-body source transform, six drives including 0/90/180 degrees, clamp limits, stable IDs, 90-degree save/reopen, restore 60 degrees.

## Verification results

First 47881061239 passed native creation and 220 tests but verifier wrongly assumed mocked frame snap instead of actual point snap. Corrected exact point schema preserving axes/origin. Diagnostic 47881575015 passed 220 tests and six drives, native 0.926 s, joint motion 0.172 s. Exact #116 47884010826 and permanent DEV passed; included in #125.

## Deviations and limitations

Initial failure was catalog verifier defect, not CBPF/SolidCraft geometry failure. No geometry or tolerance change. No physical load qualification.

## Conclusion and acceptance

Accepted #116 at bbf76692217bcc8247dac23d5c741763ff667518.

## Remaining work

Use model-owned explicit motion checks and actual persisted native contract; retain historical source pose.

## Evidence

Historical runs: [47881061239](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/47881061239), [47881575015](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/47881575015), [47884010826](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/47884010826), [47884236688](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/47884236688), [47884255189](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/47884255189), [47895627498](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/47895627498).

The [original byte-identical inventory record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/c3e95a6ad453bf5a9f3161b463570ffb0b4f93b3/docs/dhf/changes/0012-s121-native-hinge-consumer.md) is preserved in the immutable Git tree. Its historical scope, exact numbers, acceptance conditions and chronology remain available without modification. The current canonical file is a retrospective engineering review. Integration and historical CI metadata were checked; no historical tests were rerun.

## Original acceptance contract

The following historical conditions are not new implementation instructions. See the immutable original for its complete wording and recorded results.

### Intent
Actual catalog adoption of upstream S120 #412/#628 (included in S121).
The accepted upstream native test already proves generic joint behavior;
the catalog independently checks the supplied design geometry, actual
occurrences, exact historical 60 degree transform and intended motion.
Do not add another engine test suite or approximate the joint with a pose.

### Design
- Restore canonical cbpf/model.py using the accepted public Hinge source.
  Original source JSON/SC and independent leaf evidence are preserved.
- Correct the previously inferred frame direction: the bottom-rim normal
  is -X, not the +X extrusion direction.
- Existing verification supports parameter edits but not native joint
  edits. Add a reusable explicit joint_motion expectation, separate from
  parameter checks. Baseline verifies the actual native initial joint,
  independent grounded/moving components, snap frames and geometry.
  Full verification opens the saved model, drives the declared angles,
  checks limits, rigid geometry and poses, saves/reopens a nondefault
  state, and restores the original pose in an isolated session.
  No implicit test, hardcoded model name, duplicated generic source test
  or reduction of other owners' verification.
- Keep process:false on the first diagnostic; no publication until accepted
  S121 integration and full native consumer qualification.

### Acceptance
- [x] Unit tests with malformed/wrong joint, pose, body and limit evidence.
- [x] Focused full Hinge native run: exactly two closed independent bodies,
  source transform, native joint, 0/90/180 angles, clamping, stable identity,
  90-degree save/reopen and restoration to 60 degrees.
- [x] Activate the owner only after actual evidence and S121 DEV acceptance.
- [ ] Review exact source and current catalog impact; merge only by policy.
