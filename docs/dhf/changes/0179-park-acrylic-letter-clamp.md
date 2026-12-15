# Change 0179 — Park the acrylic letter clamp owner

| Field | Value |
|---|---|
| Status | Requested |
| Author | ChatGPT |
| Decision | Maintainer request, 2026-12-15 |
| Issue | #455 |
| Base | DEV `953410c87d84f4149cab4e26a4ed48eadb77fa9d` |
| Dependencies | Existing model-local CI activation policy |

## Summary

Disable the acrylic letter clamp owner by default with `process: false`. Keep all three source variants and their verification files for future development.

## Problem and behaviour

The maintainer is not actively using this design. Ordinary catalog runs should not process it; an explicit parked-owner investigation remains possible.

## Requirements and verification

| ID | Requirement | Check |
|---|---|---|
| R1 | Set only the acrylic letter clamp owner's activation to false. | Inspect the owner configuration and CI discovery selection. |
| R2 | Preserve all model source, variant definitions, metadata and verification files. | Review the PR diff. |
| R3 | Keep all other owners' activation unchanged. | Run CI module selection tests and review the diff. |

## Out of scope

Geometry changes, deleting model files, changing the catalog's activation policy or promoting to MAIN.

## Rollout

Reserve the change, edit the owner configuration, verify selection, then integrate through the normal DEV merge gate.

## Risks and rollback

The active catalog may no longer list or regenerate the parked owner under its ordinary publication policy. Restore `process: true` through a later reviewed change when development resumes. Existing source and verification remain available.

## Open questions

None; physical model qualification remains deferred.
