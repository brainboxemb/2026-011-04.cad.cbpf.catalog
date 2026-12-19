# Change 0055 — MFT corner subassembly quality

Step0028, #288. Reserved on DEV bab787a693ddfc0facf692676a89b9378ec264b9; S128.

| Field | Value |
| --- | --- |
| Status | Accepted on DEV (historical scope) |

## Objective

Clarify short linked-rail corner datums and verify linked components after edits.

## Previous situation and problem

Placement calculations and shared rail dimensions needed explicit ownership; generic bracket nonidentity did not identify the approved screwdriver-access change.

## Implemented changes

Kept compact build, shared rail width and named installation datums. Added frame, envelope and complete interference checks at each edit and selected reopen. Localized historical bracket delta via R7 cylinder, axial centroid, area and two cap losses; retained sampled comparison and original volume delta.

## Verification method

Ran 150→85→175→150 mm sequence and 85 mm reopen, linked definition, volume, bore, suppression and interference checks; retained four-body original STEP and two additional rail openings per rail.

## Verification results

Full passed in 13.62 s CAD / 27.06 s pipeline. Two sampled comparisons 5.47 s, parameter changes 1.54 s, six interference observations 0.83 s, STEP import 0.58 s. Permanent gates passed.

## Deviations and limitations

Localized checks did not yet justify removing sampled comparison. Recorded operation timings not controlled before/after evidence; no physical fit proof.

## Conclusion and acceptance

Accepted on DEV at `6bad628b147be9e38d925ea92d3fc88fff580e64` through [PR #289](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/289). Four-body contract, reference and limits unchanged.

## Remaining work

Establish equivalent independent localized boundary evidence before eliminating comparison; measure under comparable conditions.

## Evidence

Historical runs: [48317793778](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48317793778), [48318089024](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48318089024), [48318104716](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48318104716). See the [accepted delivery review](../history/reviews/step0028-mft-corner-assembly-quality.md) for the detailed gate table.

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/b2437a0fca83d9dcddab47ef646480becc3dd70a/docs/dhf/changes/0055-step0028-mft-corner-assembly-quality.md) preserves the complete original decisions, requirements and evidence. Results above are drawn from that record and the accepted delivery review. No historical tests were rerun.

## Original acceptance contract

The following historical scope and requirements are retained; they are not new implementation instructions.

### Objective

Review the short linked rail corner as a real assembly, with readable
shared installation datums and accurate edited-state evidence. Identify
the approved bracket screwdriver-access difference explicitly, not just
a generic nonidentity result.

### Acceptance

- Four closed bodies, original frames, materials and one editable rail
  length, shared native definition and transverse switch. Preserve
  150 → 85 → 175 → 150 mm and edited 85 mm save/reopen.
- Check every frame and envelope and complete interference at each edit,
  plus the existing volume, bore and suppression checks.
- Preserve the original four-body STEP, exact two additional rail
  openings per rail, insert comparison and bracket nonidentity/volume
  delta. Add independent localized driver-access surface observations.
  Do not remove the sampled comparison without complete equivalent
  boundary evidence.
- No physical design, tolerance, upstream pin, reference bytes, shared
  infrastructure, process flag or publication change.

### Checkpoints

Source and verification review before launching the full exact owner
qualification; policy integration, permanent gates and retrospective.
