# Change 0120 — Live exploded snapshot selection

| Field | Value |
| --- | --- |
| Status | Accepted on DEV (historical scope) |

## Objective

Capture a named exploded view in the existing live CAD session.

## Previous situation and problem

The old checkpoint/reopen rendering path lost the selected presentation, even though snapshot configuration carried exploded_view.

## Implemented changes

Reused persistent SnapshotBatch to resolve exact name, select observed ID, capture PNG and restore assembled in finally. Removed invalid exploded checkpoint path; ordinary camera fallback retained. Added one MFT gallery image.

## Verification method

Unit checks cover missing/ambiguous name, unsupported camera, ordering and failed-capture restoration. Ran full MFT and build suite, inspected exact durable PNG and ordinary image identities.

## Verification results

303 build tests, MA-01–06 and four edits passed: 63.31 s CAD / 81.41 s pipeline. Permanent ordinary 52 cases 106.62 / 119.79 s; full 52 cases 431.08 / 442.62 s. Actual DEV HTML and manifest reference build `8876c74f6a2f4bec67aba87a9143dd664b2b2c6a`; exploded PNG `21bd686fa2fd143451716203a771eca506fd8b50`; four ordinary PNGs unchanged.

## Deviations and limitations

Initial candidate cancelled after missing gallery declaration corrected. First image occludes far corner hardware. Public HTTP independently unverified. Full-catalog times are not isolated adapter cost or a controlled speed comparison.

## Conclusion and acceptance

Accepted via [#391](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/391) at `0c718439679bc46d6be8090bcd6ce376fb6b55f8`. Issue #45 closed for live capture.

## Remaining work

Template #113 remains separate; improve MFT composition in 0124/0125.

## Evidence

Historical runs: [48575643448](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48575643448), [48575867248](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48575867248), [48576461482](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48576461482), [48576492316](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48576492316), [48576466045](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48576466045).

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/9b6d3c98bb052432e6e514c005df94b200d8642d/docs/dhf/changes/0120-live-exploded-snapshot.md) preserves the complete original decisions, requirements, measurements and evidence. Results above are drawn from that record. No historical tests were rerun.

## Original acceptance contract

The following original scope and requirements are retained as historical conditions, not new implementation instructions.

Catalog #45; first real consumer #390 (Change 0119); template #113. DEV base `e9660bc63ab3b48f981f52ff6cd0b23df0bfe3a0`. Retain exact CBPF S128 / SolidCraft 0.57.0.

### Objective and limits

The existing snapshot configuration already carries `exploded_view`. The old CLI checkpoint/reopen renderer cannot preserve the active view, as demonstrated by accepted CBPF S123 native save/reopen tests. Reuse the existing persistent CBPF SnapshotBatch to resolve the named view, select its observed ID, capture the PNG in the same session and restore assembled in finally. Remove the invalid exploded checkpoint path; ordinary camera fallback remains unchanged. This is a correction to the catalog's CBPF-specific adapter, not a second renderer or change to template/Pages schema. Template #113 retains the analogous owner-layer issue.

### Acceptance

- Exact named selection (missing/ambiguous name fails), supported native camera only for explicit explosion, no silent ordinary fallback. Restore assembled even if selection/render fails. No extra SolidCraft process or model save.
- Existing ordinary snapshots and exports stay on their original path. Retain the existing unit suite and add ordering, missing/ambiguous name, unsupported camera and failed-capture restoration witnesses. Update the obsolete checkpoint mock, not the physical acceptance criteria.
- Declare one model-local Simple MFT exploded snapshot using its already qualified Assembly review view; preserve ordinary snapshots and all model/verification/reference bytes. Full MFT check plus build-module suite. Inspect actual image evidence and native presentation metadata. If image bytes cannot be retrieved or visually reviewed, disclose that separately. No HUB75-specific logic.
- Exact candidate green before governed integration; prior Change 0119 permanent gates must pass. Preserve permanent independent qualification and automatic publication policy; no PR publication. Assess actual generated DEV artifact and Pages path after integration.
