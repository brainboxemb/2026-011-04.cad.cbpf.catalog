# Change 0240 — Generate one default Wood LED Display variant per cabinet

| Field | Value |
| --- | --- |
| Status | Requested |
| Date | 2026-12-20 |
| Issue | [#10 — Build cost](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/10) |
| DEV base | `7006bd62aaac82a2e77df5fc9eb19a840ab232cc` |

## Objective

Avoid generating two representations of each V1 and V2 cabinet on every normal build. The maintainer requested one active variant per cabinet for now. Keep Basic active because its simplified panel envelopes are intended for cabinet layout; park Detailed, retaining its original source, independent verification and public ID for later reactivation.

## Changes and acceptance

- Both owner-local CI files retain the Basic target only. The inactive Detailed entry is documented beside the list, not a qualification case or an additional owner.
- Match the existing single-entry Remote descriptor contract. Retain the Detailed source, metadata, tests and references; do not modify any CAD geometry.
- Label the remaining variant Basic and explain that the Detailed representation is not currently generated.
- Explicitly build only `wood-leddisplay-v1` and `wood-leddisplay-v2` at full profile on TEST. Verify both active targets and their descriptions.
- On permanent DEV, verify the same two targets and existing affected software checks. Verify that both Detailed outputs are absent from the published inventory while other output remains. No new CI mechanism or MAIN promotion.

Reactivation restores the existing Detailed CI entry and two-entry project descriptor. Existing historical artifacts remain in Git history. Physical integration work remains outside this change.
