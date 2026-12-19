# Change 0137 — Revolved HUB75 coupler reference holes

| Field | Value |
| --- | --- |
| Status | Accepted on DEV |

## Objective

Adopt the geometry-equivalent rear reference-hole construction proven in 0136.

## Previous situation and problem

Separate cylinder/cone operations obscured the manufactured tapered blind section; prior diagnostic established geometry equivalence.

## Implemented changes

Transferred six exact qualified source/command-expectation blobs. One positioned XY radial profile and direct revolve per seed; Ø3 entry, Ø2 floor, 0.5 mm tapered lower section and bounded blind depth. Center shares cutter with Edge/Corner. Original layout and normal 15-case inventory retained.

## Verification method

Verified exact diagnostic blob identity and unchanged independent reference/parameter contracts; ran normal ten couplers and five actual frame cases, then permanent gates.

## Verification results

Diagnostic passed 25 full cases. Exact acceptance CI and permanent ordinary/independent DEV and cleanup all passed. Historical record and checked metadata do not provide isolated acceptance CAD/pipeline timings.

## Deviations and limitations

Different-host diagnostic timing is descriptive, not isolated speedup. No temporary cases integrated, no new physical design or MAIN promotion implied. Live publication not independently checked during rewrite.

## Conclusion and acceptance

Accepted via [#419](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/419) at `1cb22786ff24250295e1e7c599400460f6d554d6`.

## Remaining work

Separate mounting-seat and locator tests; retain actual independent geometry and existing consumer scope.

## Evidence

Historical runs: [48848776650](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48848776650), [48887411379](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48887411379), [48889203586](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48889203586), [48889219558](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48889219558), [48889206666](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48889206666).

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/3ba41aebe0c90442702320116b93ecaabdafd243/docs/dhf/changes/0137-coupler-revolved-reference-holes.md) preserves the complete original decisions, requirements, measurements and detailed evidence, including subsequent decisions that superseded the initial proposal. Integration and diagnostic disposition were checked against historical PR and available CI metadata. No historical tests were rerun.

## Original acceptance contract

The following original scope and requirements are retained as historical conditions, not new implementation instructions. Where later maintainer decisions changed the initial contract, the review above identifies that disposition and the original record retains the full chronology.

Catalog step0045, issue #415, starting DEV `0992e93de867239b3b758db9a1d73fc091c5ac9c`. Maintainer approval 2026-12-11. Adopt the geometry-equivalent rear reference-hole construction already fully qualified in diagnostic #417 / Change 0136. CBPF S139 `242fa0f5c08fbdad76bca3350ce2688b62c3aefe`, SolidCraft 0.61.0, Docker v0.3.14 unchanged.

### Scope and checkpoints

1. Read the model authoring skill, pinned guide and public revolve, rectangular-pattern and Path2D contracts. Preserve local XZ mounting datum and +Y blind-hole depth. Shared rear hole profile has Ø3 entry, Ø2 flat floor, 0.5 mm tapered lower section and total depth min(2, base_depth-0.7). One positioned XY section and one direct subtractive revolve per seed; keep original lane, pitch, count, reversals and handedness. Center reuses the same physical cutter helper as Edge and Corner.
2. Transfer the two exact qualified model source files and four independent command-count updates from #417. No physical design change, STEP replacement, parameter or tolerance change, mounting screw seat or locator change. Preserve ten public coupler variants, all existing consumer cases and existing verification policy. Do not retain diagnostic-only CI inventory changes. Retained patterned standalone contracts were explicitly exercised in the exact 25-case diagnostic; require the full normal 15-case coupler/display-frame selection on the acceptance branch. No additional public or permanent internal variants.
3. Full build tests, all ten ordinary couplers and five actual frame cases, including both patterned assemblies. All existing nominal, parameter, independent reference and consumer checks must pass. Confirm exact source equivalence to diagnostic and reference bytes unchanged. No causal performance claim from different runners.
4. Green candidate via repository /merge, permanent DEV ordinary and independent impacted gates and exact published DEV scope. No MAIN promotion. Record final review after acceptance. Mounting seats and locator revolutions remain separate tests, not assumed qualified.
