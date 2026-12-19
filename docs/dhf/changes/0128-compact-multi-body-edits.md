# Change 0128 — Compact multi-body placement edits

| Field | Value |
| --- | --- |
| Status | Accepted on DEV (historical scope) |

## Objective

Express independent rigid translation of a multi-body occurrence without repeating its complete geometry.

## Previous situation and problem

V1 Detailed verification needed 3697 YAML lines because compact edit expansion rejected multi-body placements.

## Implemented changes

Extended existing compact edit expansion with explicit translation_mm vector. Shifts nominal frame origin and body world bounds only; retains axes, volume, closure, appearance and ownership. Restricts shorthand to supported simple geometry, refuses mixed/unsupported/nonfinite or malformed input; retains old formats.

## Verification method

Added positive/negative expansion tests and compared all 24 old/new states, 552 placements and 15 translated occurrences from the accepted independent source. Ran build suite and both V1 variants, then permanent catalog gates.

## Verification results

Sidecar 3697→1228 lines (66.8% reduction). All non-coordinate fields identical, max coordinate difference 0 mm. Candidate 306 build tests and both variants passed, 81.24 s CAD / 95.11 s pipeline. Permanent 53 baseline cases 160.33 / 172.53 s; 53 full cases 502.97 / 514.78 s. Six earlier V1 PNG/STEP blobs unchanged.

## Deviations and limitations

Reduced source duplication is not measured CAD performance improvement. Broad permanent selection was necessary for shared build-module change. No new CAD edit or geometry proof based on candidate output.

## Conclusion and acceptance

Accepted via [#400](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/400) at `d2ef57d0f760d8e709ed19a80735428c2500954a`; build `86664fda9459df3185c830b695d3b179dfd34e35`.

## Remaining work

Reuse same independent compact contract for V2; keep unsupported predicates explicitly refused.

## Evidence

Historical runs: [48591078493](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48591078493), [48591711344](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48591711344), [48591731807](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48591731807), [48591716900](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48591716900).

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/9b6d3c98bb052432e6e514c005df94b200d8642d/docs/dhf/changes/0128-compact-multi-body-edits.md) preserves the complete original decisions, requirements, measurements and evidence. Results above are drawn from that record. No historical tests were rerun.

## Original acceptance contract

The following original scope and requirements are retained as historical conditions, not new implementation instructions.

Issue #39; actual V1 Detailed consumer introduced by 0127/#399. DEV `8719ec4b8087403c61d6ff29e0395a74308493c1`; retain CBPF S128 / SolidCraft 0.57.0. No merge before predecessor permanent acceptance.

### Objective and limits

The accepted full PR uses 3697 lines of V1 Detailed expectation YAML because compact placement edits reject multi-body placements. Extend the existing compact edit expansion (not a new test framework) to express a rigid translation of a named multi-body occurrence from its nominal world frame. `translation_mm: [dx, dy, dz]` is an explicit independent expected displacement, shifting the origin and each body's world bounds; axes, volumes, closure, appearance and ownership remain identical. Only a fixed multi-body placement with simple body geometry/appearance fields can use this shorthand; reject unsupported world-space geometric predicates, mixed edits, nonfinite values, missing labels and malformed fields. Existing single-body edit syntax and explicit multi-body assembly states remain valid. No changes to CAD, CI orchestration, renderer, reference assets or required checks.

### Acceptance

1. Existing unit suite and new positive/negative witnesses: mixed single/multi-body assembly, nonzero signed shifts, untouched nominal state, restore, unchanged unrelated metadata, same expanded body inventory, invalid vector/rotation/fields, unsupported geometry predicates. No permissive fallback.
2. Convert V1 Detailed sidecar to nominal rows plus existing sparse cabinet patches and explicit panel translations. Compare every expanded state against the previously accepted explicit source (23 placements, 58 bodies, 24 edits and five selected reopens); all frames, bounds, volumes, identities, appearance and existing bracket witnesses equal within original tolerances; no candidate-observation data. Record line reduction.
3. Full selected V1 Basic/Detailed and build-module tests pass; independent permanent qualification required (build module changes may affect all owners). No extra native edit, new model, dependency or tolerance. Keep existing Basic YAML unchanged. V2 work follows accepted simplification.
