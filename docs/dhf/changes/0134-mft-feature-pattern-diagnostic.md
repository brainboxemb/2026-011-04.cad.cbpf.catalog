# Change 0134 — Simple MFT S139 feature-pattern diagnostic

| Field | Value |
| --- | --- |
| Status | Research completed; closed unmerged |

## Objective

Compare three S139 constructions for the actual worktop's chamfered dog-hole pattern.

## Previous situation and problem

The previous unchamfered board needed a top lead-in. Grouping a hole and chamfer, countersink and revolved cut were possible alternatives with differing feature history.

## Implemented changes

Created three temporary qualification-only variants sharing the same independent stock/slot design and trial 0.5 mm × 45-degree bevel. Retained the original baseline, 51 bores, eight slots and 12 omitted grid stations.

## Verification method

Checked all bore centers, open axes, 51 cones, 16 slot caps, analytical volume delta, eight trial edits and final saved reopen, using unchanged geometry limits. Ran all four selected cases.

## Verification results

309 tests and four cases passed. Concurrent case durations: original 27.08 s, grouped 118.24 s, countersink 77.03 s, revolve 22.16 s. Batch 118.71 s CAD / 129.53 s pipeline.

## Deviations and limitations

Concurrent case timings do not establish an isolated speedup. Trial bevel is an assumed physical dimension; original unchamfered STEP is not an equivalent current reference. No product or assembly change in diagnostic.

## Conclusion and acceptance

Research [#413](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/413) closed unmerged. Maintainer selected revolve on 11 December; deliver chosen approach separately in 0135.

## Remaining work

Retain all diagnostic evidence; require actual worktop and consumer geometry before adoption.

## Evidence

Historical runs: [48841135312](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48841135312).

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/3ba41aebe0c90442702320116b93ecaabdafd243/docs/dhf/changes/0134-mft-feature-pattern-diagnostic.md) preserves the complete original decisions, requirements, measurements and detailed evidence, including subsequent decisions that superseded the initial proposal. Integration and diagnostic disposition were checked against historical PR and available CI metadata. No historical tests were rerun.

## Original acceptance contract

The following original scope and requirements are retained as historical conditions, not new implementation instructions. Where later maintainer decisions changed the initial contract, the review above identifies that disposition and the original record retains the full chronology.

Issue #286, upstream CBPF #939; independent from pin-only #411 / Change 0133. Start from accepted DEV S138 `6a2fce2ec734004a17aaa72556beea69b4b5009f`, trial pin S139 `242fa0f5c08fbdad76bca3350ce2688b62c3aefe`, SolidCraft 0.61.0. Diagnostic branch only; never merge this draft as product geometry. Preserve existing source, assemblies, YAML, verification and pinned STEP unchanged.

### Objective and limits

Compare three public S139 feature-pattern constructions at actual MFT dimensions: Hole + top chamfer group using named operation rim, CountersinkHole, and subtractive revolve of a radial section. Each uses one 9 x 7 pattern with the same twelve reserved diagonal locations, 76 mm pitch, 51 through Ø20 bores and 8 unchanged 24 x 80 mm slots; 805 x 555 x 18 mm stock and 20 mm external corner chamfer. The 0.5 mm x 45 degree top bevel is a trial dimension, not approved fabrication geometry. Internal qualification-only variants under the existing owner; no extra public model, no assembly change, no new verification framework.

### Checkpoints and acceptance

1. Read exact pinned API and upstream extended worktop witness; reserve change before source work. Use actual model design and existing verification specification, independent from candidate source.
2. Add three non-public probes, sharing only trial construction and independent verification; use exact existing slot construction. Keep original accepted worktop and its independent STEP comparison intact; the trial's intentional cone geometry cannot be declared equal to historical STEP. Verify nominal volume is original volume minus 51*pi*c^2*(r+c/3), all original dimensions, all 51 bore centers and open axes, 16 unchanged half-cylinder slot ends and exactly 51 conical surfaces. Bounds <=0.0001 mm, volume <=0.05 mm3, cylindrical wall and cone checks at existing limits. Command witnesses: one rectangular feature pattern, one seed operation (two for grouped) and one slot extrusion. Use existing build and verification tools only.
3. Run full selected owner including original baseline and the three qualification-only variants. Repeat previous six dimension edits and independent pitch edit; add chamfer edit, save and reopen the changed design and independently verify. Compare measured build timings within the same candidate, without a speed claim until controlled.
4. Review evidence, note any exact backend or authoring failure. Do not merge this diagnostic. Only after results and approved physical bevel design, move chosen construction onto fresh accepted DEV and qualify actual assembly and historical geometry delta. No weakening original checks.
