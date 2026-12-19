# Change 0063 — HUB75 coupler source quality

| Field | Value |
| --- | --- |
| Status | Accepted on DEV (historical scope) |

## Objective

Use physical coupler names and give shared tube interface geometry a common owner.

## Previous situation and problem

Common interfaces lived under Edge; vague names, boolean dispatch and unused fit argument obscured construction.

## Implemented changes

Renamed four component classes and twelve rail/receiver entries. Moved shared interface geometry into tube_interfaces.py. Kept Edge reinforcement and Corner clearance local, removed unused argument and documented physical sections and frame stages.

## Verification method

Inspected imports and independent reference/verification expectations; ran ten coupler and five Display Frame cases.

## Verification results

All 15 cases and 21 edits passed (134.00 s CAD, 145.35 s pipeline; three workers and six process starts). A scan of 61 other active model files found no obsolete imports. Permanent gates passed without parked CAD owners.

## Deviations and limitations

Connector call limit and script syntax error interrupted preparation. Shared mounting dimensions still depended on Center/Edge modules; tangent geometry and numeric edge picks remained. No performance gain demonstrated.

## Conclusion and acceptance

Accepted via [#311](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/311) at `c4c234e255c6990af0a8e8aa083921c50769ad5a`. Source improvement, not completion of all coupler quality work.

## Remaining work

Move genuinely shared dimensions under their actual owner (0064); address selection capability through upstream #752.

## Evidence

Historical runs: [48341120482](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48341120482), [48341844824](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48341844824), [48341875733](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48341875733), [48341850049](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48341850049). See the [accepted delivery review](../history/reviews/step0036-coupler-source-quality.md) for the gate table.

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/8c896090da7876c2401c515df70f167c853807d3/docs/dhf/changes/0063-step0036-coupler-source-quality.md) preserves the complete original decisions, requirements, detailed measurements and evidence. Integration status was checked against the historical PRs. Historical results were taken from retained records; no historical tests were rerun.

## Original acceptance contract

The following initial scope and requirements are retained as historical conditions, not new implementation instructions. The review above identifies later accepted or rejected decisions.

Step0036; #310, #133. Base DEV 619b93da; CBPF S128.

### Objective and limits

Make complete coupler names, shared tube geometry ownership and construction
sequence clear to a model author. Document the actual local mounting frame,
rail and receiver sections, clearances and stations in source. Preserve geometry,
feature order, parameter contracts, variant IDs and physical presentation.
No new CAD API, changed reference, tolerance, activation or publication.

### Checkpoints

1. Inventory source and consumers, native name witnesses and metadata.
2. Rename four physical component classes; no compatibility alias.
3. Move shared tube construction to the coupler owner root; keep rear support
   and corner-specific work in their respective modules. Remove unused fit
   argument on male rail path and dispatch by explicit physical construction.
4. Review exact formulas, order and diagrams; retain numerical entry picks
   pending semantic selector capability.
5. Full existing ten coupler and five Display Frame cases; independent geometry
   and all declared edits must pass, unchanged except exact class-name witnesses.
6. Integrate via /merge; check permanent DEV gates before retrospective.
