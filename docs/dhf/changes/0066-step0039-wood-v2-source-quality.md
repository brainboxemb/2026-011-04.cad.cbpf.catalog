# Change 0066 — Wood LED Display V2 source quality

| Field | Value |
| --- | --- |
| Status | Accepted on DEV (historical scope) |

## Objective

Separate cabinet parts, frame assembly and material ownership without changing panel layout.

## Previous situation and problem

Entry source mixed physical responsibilities and unnecessarily converted fixed slot constants.

## Implemented changes

Moved SideBoard/RearBoard to V2Parts, WoodFrameV2 to V2Assemblies and shelf/divider values to V2Materials. Divided frame build into three physical stages and removed num() only for fixed constants. Retained existing parameters, placements and reference.

## Verification method

Ran original 26-body design with 14 parameters, 28 edit/restore states and seven edited reopens against existing independent geometry and fit checks.

## Verification results

Exact candidate passed one case and 28 edits; permanent DEV checks passed. The retained original review does not give a separate original CAD/pipeline duration; later cabinet revisions have their own measured results.

## Deviations and limitations

No new physical fit or electrical proof. Later display integration, zero edit telemetry and scheduling observations concern subsequent changes, not this source refactor. No controlled speedup.

## Conclusion and acceptance

Accepted via [#317](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/317) at `ab3d2577c5199bff8bab60e19348ba4074f8498b`. Corrects stale pending status.

## Remaining work

Review expensive detailed assembly generation and repeated checks under #10 using equivalent inventories. Keep V1 and V2 design ownership separate.

## Evidence

Historical runs: [48345339994](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48345339994), [48346800263](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48346800263), [48346820747](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48346820747). See the [accepted delivery review](../history/reviews/step0039-wood-v2-source-quality.md) for the gate table.

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/8c896090da7876c2401c515df70f167c853807d3/docs/dhf/changes/0066-step0039-wood-v2-source-quality.md) preserves the complete original decisions, requirements, detailed measurements and evidence. Integration status was checked against the historical PRs. Historical results were taken from retained records; no historical tests were rerun.

## Original acceptance contract

The following initial scope and requirements are retained as historical conditions, not new implementation instructions. The review above identifies later accepted or rejected decisions.

Step0039; #316, #133 A08/A14/A16. Base DEV 603e3b9b; S128.

### Objective and limits

Keep the final entrypoint as the final cabinet assembly. Place physical
SideBoard/RearBoard definitions and their fixed geometry in the existing
V2Parts module, WoodFrameV2 in V2Assemblies, and the shelf/divider
material values in V2Materials. Remove redundant numeric evaluation
of fixed uppercase slot constants. Explain the physical stack, clear
bays, depth datums and hand-slot alignment with source diagrams.

No cross-design sharing with V1, changed geometry, feature sequence,
occurrence/definition names, public parameters, material properties,
independent verification, reference or process/publication changes.

### Checkpoints

1. Inspect actual V2 source and S128 numeric conversion contract.
2. Relocate existing classes and materials; split frame build into
   physical construction stages with original placement expressions.
3. Review exact source diff, named assembly/part ownership and diagrams.
4. Full existing V2 acceptance: 26 bodies, 14 parameters, 28 edit/restore
   states, seven edited reopens, nominal independent reference and fit.
5. Integrate via /merge; permanent gates and review.
