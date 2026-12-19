# Change 0122 — Wood LED Display V2 assembly review

| Field | Value |
| --- | --- |
| Status | Accepted on DEV (historical scope) |

## Objective

Add the corresponding stored review view to the independent V2 cabinet.

## Previous situation and problem

V2's cabinet/storage and panel layers were hidden in ordinary assembly presentation.

## Implemented changes

Declared the four group moves within V2, retaining stationary eight frame bodies including shelf/dividers. Used existing adapter and gallery, not V1 model code or new renderer.

## Verification method

Reused recess state for exact group movements, all 26 displayed/restored bounds and volumes, unchanged physical transforms/BOM and complete restored interference; retained 28 edits, seven reopens and independent reference.

## Verification results

Candidate 28 edits and 14 checks passed in 36.30 s CAD / 50.85 s pipeline; permanent full 47.58 / 62.23 s. Inspected V2 PNG `235b4cbf2d1f5a4b1a5dc07efe0bea31d69acf9e`, build `756b0df474b6c3b69c353ec5ca55889ee9590e94`; ordinary PNG and STEP unchanged.

## Deviations and limitations

Initial composition obscured portions of layers/storage; superseded by 0123. No physical or electrical design change or speed comparison.

## Conclusion and acceptance

Accepted via [#393](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/393) at `3619d4ae42a249c8713320fb5d774cb9f90456ba`.

## Remaining work

Improve composition without changing physical geometry.

## Evidence

Historical runs: [48578978056](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48578978056), [48579398790](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48579398790), [48579426139](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48579426139), [48579405244](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48579405244).

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/9b6d3c98bb052432e6e514c005df94b200d8642d/docs/dhf/changes/0122-wood-v2-exploded-view.md) preserves the complete original decisions, requirements, measurements and evidence. Results above are drawn from that record. No historical tests were rerun.

## Original acceptance contract

The following original scope and requirements are retained as historical conditions, not new implementation instructions.

Catalog #40. Follow the qualified V1 consumer (0121) and the accepted live capture adapter (0120). DEV base `648b06ef09f2b2dae3975ee71b1dbb59d4b1e7e0`. Exact CBPF S128 / SolidCraft 0.57.0. No integration before 0121 permanent gates pass.

### Objective and limits

Declare the same four named group movements as V1 on the independent V2 assembly. The V2 wood frame, including shelf and dividers, remains stationary. The existing display groups separate in world Y; the model owns the presentation only. Retain all V2 physical geometry, definition identities, parameters, independent references and tolerances. No V1 source import, no new generic helper or renderer, no Detailed representation substitution or cable routing. Use the existing snapshot configuration and gallery.

### Acceptance

- V2-01–V2-08 remain green: 26 physical bodies, 28 existing edit/restore transactions, seven edited reopens, 14 named checks and independent STEP/profile comparison including the retained rear-board correction.
- V2-09 reuses the panel-recess changed state: exact native stored group IDs, all 26 displayed bounds and volumes, stationary eight frame bodies, unchanged physical transforms and BOM, and restored envelopes and complete interference. No extra parameter transaction. Saved/exported model remains assembled.
- Candidate full qualification and predecessor permanent acceptance before governed integration. Inspect actual generated DEV PNG and gallery provenance after publication; visual quality is distinct from geometry acceptance.
