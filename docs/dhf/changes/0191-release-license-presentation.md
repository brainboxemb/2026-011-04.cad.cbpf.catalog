# Change 0191 — Show the applicable design policy on model pages and release packages

| Field | Value |
| --- | --- |
| Status | Accepted on MAIN; website presentation superseded by Change 0199 |
| Author | ChatGPT, at maintainer request |
| Decision | Expose the approved dual license without claiming rights over third-party designs |
| Issue | [#492](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/492) |
| Base revision | `4fa8af3ccb93c8865d6fa3a8653ed77af1650351` |
| Dependencies | Changes 0185, 0187, 0190 |

## Summary

Model pages will show the catalog's design license and attribution guidance. New release packages will record the same scoped policy from their own source revision. Historical sources without machine-readable policy will not inherit today's license metadata.

## Problem

The root license notice is available in Git but is not visible beside the model downloads. A released assembly may also contain third-party files. A blanket license label would misrepresent their rights.

## Behaviour

| Current | Intended |
| --- | --- |
| Root license notice only | Model page links to the notice, official terms and original source |
| Release includes license file when present | Manifest also records the design and infrastructure scopes |
| Historical releases unchanged | Missing policy stays unrecorded; no retroactive assignment |

## Requirements

| ID | Requirement |
| --- | --- |
| R1 | Record the approved CC BY-NC-SA 4.0 policy for owned designs and MIT for owned Python infrastructure, with official links and a third-party exception. |
| R2 | Read policy from the exact selected source revision, not the current renderer or publisher checkout. |
| R3 | Add the policy to new packages only when the source provides it and the referenced notice is included. Retain the source policy file in the package. |
| R4 | Show scope, official license link, attribution identity and original source link on family and variant pages. |
| R5 | Do not treat imported files, vendor designs, references or model-specific notices as automatically licensed. Preserve previous releases and existing CAD output. |

## Out of scope

Assigning individual third-party rights, relicensing previous releases, production publication and model geometry changes.

## Verification

| Check | Covers | Method | Expected result |
| --- | --- | --- | --- |
| Package | R1–R3, R5 | Existing real Git source and release fixtures | Exact policy bytes included; metadata matches source; historical source without policy remains unchanged |
| Source identity | R2, R4 | Historical and current Git commits and dirty checkout | Page uses only policy tracked in the selected commit |
| Rendering | R4, R5 | Hugo fixture and actual catalog Pages check | Scope, attribution, official reference and exact source link; no blanket grant |
| Integration | R5 | Build, CI and Pages module tests, permanent DEV gates | No model edits or production ref writes |

## Rollout

1. Add the source policy record and reference it from the existing notice.
2. Expose that record in package metadata and Pages data.
3. Test old and new sources, missing notice and rendered links.
4. Integrate after preceding permanent DEV checks.

## Risks and rollback

The structured policy is a summary, not a substitute for the license text. A future model-specific override must preserve the applicable rights. Revert the presentation and package changes through normal source integration; never rewrite an existing release.

## Open questions

- [ ] Audit third-party provenance for each selected production model.
- [ ] Confirm the first actual model and version with the maintainer.

## Refresh after independent Pages cutover — 2026-12-16

The first candidate #512 passed exact module CI 49640544342 and Hugo CI 49640543749, but predates independent Pages. Automatic release delivery is now accepted on MAIN via #513. The refresh starts from DEV `5073dc4544010162ae9efb6e6819f67acde0abf7`. Transfer the exact original license, release code, tests and partial. Apply only the original policy-data mount, template calls and Hugo test step to the current renderer. Preserve self-contained TEST downloads, read-only rendering and the trusted MAIN publisher. Run the existing Build, CI and Pages tests, actual Hugo license checks and the current matching-scope site verification. Permanent impact selection remains unchanged, including any CAD checks required by the release/build module changes. No real release, model source changes or new license terms. Exact refreshed verification remains pending.

## Accepted delivery

PR #527 integrated the policy on DEV. Ordinary DEV CI 49767802094,
independent verification 49767818686 and Pages deployment 49769001473
passed. MAIN promotion #528 passed all 79 catalog cases and merged as
dcb45dfad94c3088d15b089be88ee956d01ea494. Permanent MAIN CI 49774787173
and Pages deployment 49775793531 passed. Change 0199 subsequently replaces
the long website panel with model-local compact labels; release policy and
repository licensing remain unchanged. No production model release was made.
