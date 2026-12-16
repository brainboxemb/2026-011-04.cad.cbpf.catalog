# Change 0199 — Show concise model information and a compact design license

| Field | Value |
| --- | --- |
| Status | Development candidate |
| Author | ChatGPT, at maintainer request, 2026-12-16 |
| Decision | Keep the website focused on the physical model; keep software licensing in the repository |
| Issue | #492 (license presentation); maintainer feedback on MFT and Mounting Rail M8 |
| Base revision | bb6571651fb7cc9cbbe794d127caa7491194d828 |
| Dependencies | Changes 0185, 0191; current independent Pages renderer |

## Summary

Show the applicable model license as one short linked label near the file links. Store the label in the model's model.yml. Rewrite model descriptions for engineers who want to understand the physical part and its use rather than the development history.

## Problem and behaviour

| Current | Intended |
| --- | --- |
| A full license panel repeats repository software terms on every model page | One CC BY-NC-SA 4.0 link beside the model files; full terms remain in the repository |
| License display comes from a global policy | Each model owner declares its design license; variants inherit it |
| Descriptions repeat construction, test and migration details | A short purpose, practical dimensions and limitations; detailed evidence stays in verification records |

## Requirements and verification

| ID | Requirement | Method and expected result |
| --- | --- | --- |
| R1 | Model.yml owns the optional design license identifier. | Model metadata and Hugo fixture: declared license renders; absent license renders nothing; variants inherit the owner value. |
| R2 | Show one linked license label near model files, not a full panel or MIT text. | Rendered page inspection: one CC BY-NC-SA 4.0 label; no software license paragraph. |
| R3 | Keep repository license scope, third-party notices and release metadata unchanged. | Exact source diff; no changes to LICENSE.md, LICENSE.policy.json or release logic; retained license tests pass. |
| R4 | Review the catalog's public descriptions, prioritizing Mounting Rail M8 and MFT. | Compare edited text with existing dimensions, intended use and limitations; retain references and independent specifications. |
| R5 | Preserve CAD geometry, model status, maturity, artifact links and exact-source verification. | Check changed paths, run Pages tests and matching-scope render; follow normal permanent selection and promotion gates. |

## Out of scope

Relicensing, new model geometry, removal of independent verification, new production releases, and changes to the underlying build or publication policy.

## Rollout

1. Reserve this change and a DEV-based branch.
2. Inspect model metadata and the renderer. Select applicable existing model licenses without assigning rights to third-party material.
3. Replace the panel with a compact label and update model prose.
4. Verify the affected pages with Hugo, then use normal DEV and MAIN integration.

## Risks and rollback

Do not assign a license to third-party geometry simply because a model contains it. The label refers to original catalog-owned design material and links to the existing repository notice. Missing historical model metadata must not acquire a new label automatically. Revert presentation changes through normal source integration.

## Open questions

- Model-specific third-party provenance remains subject to review before production release.
- The current repository distinction between model definitions and Python infrastructure remains unchanged; no legal scope change was requested explicitly.

## Implementation checkpoint

Reviewed all 35 owner metadata files and 11 model background files. Updated 35 metadata files and 10 background files; retained the complete MFT family background because it already gives a physical overview and explicit limits. The primary variant retains shared background; secondary variant pages contain only their own descriptions. Empty construction-stage lists no longer produce an empty heading.

The label is an SPDX identifier in model.yml, with an explicit null available for reference-only models or purchased-part variants. Inherited labels apply only to original catalog-owned design material under the existing repository notice. Do not display a design license on the reference-only guide, panel, tube or simple panel-layout models, nor on the five purchased MFT hardware/stock reference variants. No legal rights, repository notices, release metadata, model source, geometry, verification expectations or toolchain have changed.

The exact Pages candidate must still pass unit tests and full matching-scope site verification. No permanent publication is claimed yet.
