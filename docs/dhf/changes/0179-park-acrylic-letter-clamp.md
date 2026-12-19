# Change 0179 — Park the acrylic letter clamp owner

| Field | Value |
| --- | --- |
| Status | Accepted on DEV |

## Objective

Exclude the inactive acrylic clamp owner from ordinary catalog builds without deleting it.

## Previous situation and problem

The maintainer was not actively using the three comparison variants.

## Implemented changes

Changed only owner activation to process: false; retained all sources, variant definitions, WIP/Low and independent verification.

## Verification method

Inspect owner config and selection; run CI/Pages module tests and normal permanent gates, no requested CAD generation.

## Verification results

Exact #490 CI 49555069742 and permanent DEV 49555237840/49555259586 passed; ordinary selected no CAD work. All three variants parked by one owner flag.

## Deviations and limitations

Successful CI did not refresh the durable DEV inventory; stale published acrylic variants blocked later MFT TEST publication. Corrected separately in 0180. No geometry deletion or physical acceptance.

## Conclusion and acceptance

Accepted at a04ca45c844418729e5fb5a64514e672c2b2bcec.

## Remaining work

Reactivate only through reviewed change when development resumes; refresh published inventory through ordinary pipeline.

## Evidence

Historical runs: [49555069742](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49555069742), [49555237840](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49555237840), [49555259586](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49555259586).

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/7abf4b3fa3f2c64b70378abcccb0f6e6a5fb5069/docs/dhf/changes/0179-park-acrylic-letter-clamp.md) preserves all initial and revised requirements, owner decisions, detailed measurements, rejected alternatives and chronology. No historical tests were rerun.

## Original acceptance contract

The following initial conditions are historical, not new implementation instructions. Later accepted decisions supersede these where identified above; the immutable record retains every subsequent condition.

| Field | Value |
|---|---|
| Status | Original proposal; see review above for actual acceptance |
| Author | ChatGPT |
| Decision | Maintainer request, 2026-12-15 |
| Issue | #455 |
| Base | DEV `953410c87d84f4149cab4e26a4ed48eadb77fa9d` |
| Dependencies | Existing model-local CI activation policy |

### Summary

Disable the acrylic letter clamp owner by default with `process: false`. Keep all three source variants and their verification files for future development.

### Problem and behaviour

The maintainer is not actively using this design. Ordinary catalog runs should not process it; an explicit parked-owner investigation remains possible.

### Requirements and verification

| ID | Requirement | Check |
|---|---|---|
| R1 | Set only the acrylic letter clamp owner's activation to false. | Inspect the owner configuration and CI discovery selection. |
| R2 | Preserve all model source, variant definitions, metadata and verification files. | Review the PR diff. |
| R3 | Keep all other owners' activation unchanged. | Run CI module selection tests and review the diff. |

### Out of scope

Geometry changes, deleting model files, changing the catalog's activation policy or promoting to MAIN.

### Rollout

Reserve the change, edit the owner configuration, verify selection, then integrate through the normal DEV merge gate.

### Risks and rollback

The active catalog may no longer list or regenerate the parked owner under its ordinary publication policy. Restore `process: true` through a later reviewed change when development resumes. Existing source and verification remain available.
