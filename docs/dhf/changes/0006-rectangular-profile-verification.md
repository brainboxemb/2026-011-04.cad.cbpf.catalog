# Issue #10 — Rectangular profiles, second bounded replacement

| Field | Value |
| --- | --- |
| Status | Accepted on DEV |

## Objective

Extend full independent profile checks to known rectangular display components.

## Previous situation and problem

Six additional dense comparisons represented independently specified rectangular boards, shelf/dividers and BASIC panel envelopes.

## Implemented changes

Added 16 physical rectangular profiles, bringing total to 26 across both cabinets. Preserved original reference assets, complex body comparisons, historical rear correction and all edit checks.

## Verification method

Independent world-positioned exact boundary expectations; local CadQuery roundtrip of 16 solids, then both full native owners.

## Verification results

Exact #112 47876494358 passed 26/26 profile pairs, 49/49 bodies, 52 edits and 12 edited reopens. Sampled RPCs 21→9 and samples 246960528→108262968 (56.16% eliminated). Profile phase 0.1473 s, remaining compare 102.69 s, native wall 213.60 s. Permanent DEV passed.

## Deviations and limitations

Known rectangular profiles are not bounds-only shortcut. Different runner/scope prevents causal timing claim. No new geometry or tolerance.

## Conclusion and acceptance

Accepted #112 at 5cc56a3ea776293b521c5839669922185efebfb9.

## Remaining work

Use complete independent boundaries for later curved profiles (0008).

## Evidence

Historical runs: [47866080365](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/47866080365), [47876494358](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/47876494358), [47877517294](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/47877517294), [47877540154](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/47877540154).

The [original byte-identical inventory record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/c3e95a6ad453bf5a9f3161b463570ffb0b4f93b3/docs/dhf/changes/0006-rectangular-profile-verification.md) is preserved in the immutable Git tree. Its historical scope, exact numbers, acceptance conditions and chronology remain available without modification. The current canonical file is a retrospective engineering review. Integration and historical CI metadata were checked; no historical tests were rerun.

## Original acceptance contract

The following historical conditions are not new implementation instructions. See the immutable original for its complete wording and recorded results.

### Purpose
Extend the now accepted profile verifier from the glazing to the remaining
explicitly rectangular display components. Do not invent a generic bounds-only
shortcut. Each physical profile is an independent design expectation.

### Scope
- V1: two plywood side boards (12 × 100 × 362 mm), rear board
  (868 × 9 × 374 mm), five BASIC panel envelopes.
- V2: shelf (844 × 110 × 12 mm), two lower dividers (12 × 110 × 70 mm),
  five BASIC panel envelopes.
- Each panel: 159.7 × 14.5 × 319.71 mm, 160 mm pitch; independent world
  positions use the retained design datums (center Z 193/275 mm).
- 16 additional physical profiles, 26 total across both displays.
  Preserve rounded boards, V2 hand slots, brackets and source correction.
  No compiler, tool, common verifier, model geometry, tolerance or asset change.
- Qualify exactly the two owners, not the entire catalog in the PR.
  Use the existing accepted complete independent profile verifier.

### Prior evidence and expected effect
The paired S119 reports from 47866080365 show six additional direct comparisons
of these rectangular components, totaling 72,650,712 bidirectional samples.
If the new profiles pass, the pair should retain 9 sampled RPCs (including
the historical V2 correction), compared with 21 before #111.
This is a work-count target, not a wall-time promise.
Independent CadQuery 2.8 generated and STEP-reimported all 16 proposed
rectangular solids; all passed the exact accepted profile verifier locally.
No claim of native qualification from this diagnostic.

### Acceptance
- [x] Both complete native display qualifications pass, all 26 physical
  profile pairs pass with both actual and immutable reference evidence.
- [x] Remaining sampled checks and historical correction pass; all 52 native
  edits and 12 edited reopens retained.
- [x] Check sample counts and profile timings, report comparable scope.
- [x] Merge by policy only after the actual qualification.
