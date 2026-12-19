# Change 0199 — Show concise model information and a compact design license

| Field | Value |
| --- | --- |
| Status | Accepted and published on DEV and MAIN |
| Author | ChatGPT, at maintainer request, 2026-12-16 |
| Decision | Keep the website focused on the physical model; keep software licensing in the repository |
| Issue | #492 (license presentation); maintainer feedback on MFT and Mounting Rail M8 |
| Base revision | bb6571651fb7cc9cbbe794d127caa7491194d828 |
| Dependencies | Changes 0185, 0191; current independent Pages renderer |

## Objective

Give engineers concise physical model descriptions and one applicable design-license label beside file links.

## Previous situation and problem

The earlier global license panel repeated software license terms on model pages. Descriptions often repeated construction and verification history instead of explaining the physical model and practical limits.

## Implemented changes

Model metadata now owns an optional license identifier. Variants inherit it unless explicitly overridden; null suppresses the label for reference-only or purchased parts. Pages shows a compact linked label instead of the full software-license panel. The prose was reviewed across all 35 owner metadata files and 11 background files; 35 metadata files and 10 background files changed. The useful MFT family background was retained. Secondary variants show their own text and empty construction headings are omitted.

## Verification method

Review text against existing dimensions and limitations. Exercise declared, absent and inherited license metadata in Hugo. Inspect actual published pages and confirm no change to license notices, release logic, CAD source or verification requirements. Run normal permanent gates.

## Verification results

The candidate passed 127 Pages tests. Ordinary and independent DEV passed 79 cases; full CAD build and verification took 389.08 s and total build pipeline 404.24 s. Published DEV pages showed concise descriptions and one applicable label, with no software paragraph or label on purchased reference hardware. Promotion #532 reused complete full DEV proof and passed 79 baseline cases (122.27 s CAD, 135.16 s pipeline). Permanent MAIN and its publication succeeded.

## Deviations and limitations

The full and baseline measurements cover different profiles and are not an equivalent before/after comparison. The label does not grant rights to third-party geometry. No geometry, verification expectations, toolchain or repository license scope changed.

## Conclusion and acceptance

Accepted via [#529](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/529) at DEV `a74f4ea52245e09e739daa6dbf0bb572ec314a72` and MAIN [#532](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/532) at `b2efe3ecfbdc70eb1af316d9755af13ce4f862e8`. The current concise presentation was observed on DEV and publication on MAIN was confirmed.

## Remaining work

Preserve per-model provenance and exceptions before production release. Keep engineering verification history outside short model descriptions.

## Evidence

DEV [49779143894](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49779143894), [49779164920](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49779164920), Pages [49779909362](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49779909362), publisher [49780097687](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49780097687), deployment [49780245734](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49780245734). MAIN [49781654885](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49781654885), Pages [49782525584](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49782525584).

[Issue #492](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/492) records the release work and historical acceptance reports. The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/921e7881c6377beb29d04d199b2a27bcfdbd0de0/docs/dhf/changes/0199-compact-model-license.md) preserves the full chronology, original open questions and detailed evidence. Selected integration PRs and MAIN ancestry were checked during this retrospective; historical test results and timings are taken from the retained reports and issue records. No historical tests were rerun.

## Original acceptance contract

The original requirements, verification methods and delivery controls below are retained as the historical contract, not as a current work log.

### Requirements and verification

| ID | Requirement | Method and expected result |
| --- | --- | --- |
| R1 | Model.yml owns the optional design license identifier. | Model metadata and Hugo fixture: declared license renders; absent license renders nothing; variants inherit the owner value. |
| R2 | Show one linked license label near model files, not a full panel or MIT text. | Rendered page inspection: one CC BY-NC-SA 4.0 label; no software license paragraph. |
| R3 | Keep repository license scope, third-party notices and release metadata unchanged. | Exact source diff; no changes to LICENSE.md, LICENSE.policy.json or release logic; retained license tests pass. |
| R4 | Review the catalog's public descriptions, prioritizing Mounting Rail M8 and MFT. | Compare edited text with existing dimensions, intended use and limitations; retain references and independent specifications. |
| R5 | Preserve CAD geometry, model status, maturity, artifact links and exact-source verification. | Check changed paths, run Pages tests and matching-scope render; follow normal permanent selection and promotion gates. |

### Out of scope

Relicensing, new model geometry, removal of independent verification, new production releases, and changes to the underlying build or publication policy.

### Rollout

1. Reserve this change and a DEV-based branch.
2. Inspect model metadata and the renderer. Select applicable existing model licenses without assigning rights to third-party material.
3. Replace the panel with a compact label and update model prose.
4. Verify the affected pages with Hugo, then use normal DEV and MAIN integration.

### Risks and rollback

Do not assign a license to third-party geometry simply because a model contains it. The label refers to original catalog-owned design material and links to the existing repository notice. Missing historical model metadata must not acquire a new label automatically. Revert presentation changes through normal source integration.
