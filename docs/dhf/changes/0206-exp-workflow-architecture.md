# Change 0206 — Align the independent EXP workflows with accepted checkout policy

| Field | Value |
| --- | --- |
| Status | Accepted on EXP; documentation closure |
| Author | ChatGPT, at maintainer request |
| Decision | Transfer compatible infrastructure from Change 0205 without merging DEV |
| Issue | [#538](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/538) |
| Base revision | `dc9c21a91863bb3752b3060b9729449b4935406d` |
| Reference | DEV `720cfb21e1bf3effc59ff15be7f8a40e3dc1ecac`, PR #539 |
| Dependencies | EXP CBPF S121 and SolidCraft 0.57.0; Changes 0181, 0194, 0198 |

## Summary

EXP still fetches unrelated Git history and repeats artifact path definitions in its workflows. Use the accepted exact-history and evidence adapters while retaining the historical CAD engine and the single active model. Keep the independent EXP renderer, explicit experimental release gate, and branch isolation.

## Problem and behaviour

| Current | Intended |
| --- | --- |
| Full history fetched in permanent CI, qualification, release and Pages producers | Initial depth 1, no tags; recover only the exact required source ancestry |
| Repeated archive paths in CI | Reuse the accepted evidence module and preserve the original artifact layout |
| EXP Pages pilot and permanent renderer restore no explicit ancestry | Restore renderer ancestry before dates and source proof |
| Older branch cleanup and implicit checkouts | Use accepted lease-protected cleanup and explicit source checkouts |
| Architecture still describes centralized or rolling TEST publication | Describe the independent EXP producer and trusted MAIN writer |

## Requirements and verification

| ID | Requirement | Independent check |
| --- | --- | --- |
| R1 | Every EXP checkout must declare ref, depth 1, no tags and credential policy. | Parse all workflow YAML; exact Git fixtures must exclude unrelated refs. |
| R2 | Required ancestry and model modification dates must remain valid. | Transfer existing Git fixture tests; run the independent EXP Pages candidate against the actual durable scope. |
| R3 | Preserve all original artifact paths, exact run identities and experimental release authorization. | Compare archived path inventories; run existing release request, publish, and CI tests. No release request added. |
| R4 | Retain one active Bolted Flange owner, S121 and 0.57.0. | Compare model and root toolchain file hashes; full one-owner CAD candidate. |
| R5 | EXP updates only its generated scope and never writes Pages directly. | Read-only candidate renderer; after authorized merge verify permanent build and trusted publisher receipts plus sibling tree isolation. |
| R6 | Document actual workflow responsibilities and safety gates. | Review EXP CI manual, architecture and workflow contracts. |

## Out of scope

No model or dependency pin changes, production release, new active owner, or merge of permanent source lanes. Do not execute an experimental release merely to test infrastructure. Retain the disabled historical TEST writer as historical code unless its removal can be isolated and tested.

## Rollout

1. Transfer the exact-history and evidence helpers with their focused tests.
2. Adapt only the EXP workflow and release-request boundaries that need them.
3. Synchronize documentation and verify all selected EXP modules plus the unchanged Bolted Flange.
4. Verify the independent renderer and normal EXP merge gate. Confirm permanent EXP publication separately.

## Risks and rollback

A shallow source can hide ancestors needed by publication or release checks.
Restore exact history before these operations and fail on incomplete history.
Keep EXP release dispatch explicit and inactive for normal CI. Revert through
the ordinary EXP merge path if an existing contract fails.

## Open checks

- [x] Exact candidate and all existing selected EXP tests.
- [x] Live EXP render and isolated permanent publication.
- [x] No changes to the historical pins, models, or release requests.

## Implementation checkpoint

Transferred the exact-history and evidence adapters and their Git fixtures. The EXP CI, renderer and pilot declare shallow no-tag checkouts. Release request publication restores exact accepted source history and retains its explicit request gate. The accepted lease-protected cleanup module replaces the older EXP copy. The frozen rolling TEST writer remains disabled. No model, root pin, work request or release request changed. The actual candidate and permanent acceptance remain open.

## Permanent acceptance

PR #540 was integrated by the owner-authorized merge policy at
`317418c37f1ae95ce6b925518d602c1773128435`. The comparison with the EXP
base contains no model, root pin, work request or release request change.
All 16 workflow checkouts declare depth 1, no tags and explicit credential
policy. The original software suites and full one-owner CAD run passed.

| Evidence | Observed result |
| --- | --- |
| Candidate CI 50116468753 | 588 software tests, 1 full CAD variant; CAD 4.94 s, pipeline 22.92 s |
| Candidate Pages pilot 50116468815 | 26 scope tests; exact ancestry 0.61 s; 38 static files |
| Permanent EXP CI 50116828828 | 588 software tests, 1 full CAD variant; CAD 5.64 s, pipeline 21.35 s |
| Permanent EXP Pages 50117102862 | Exact renderer ancestry 0.64 s, successful static package and MAIN publication |
| Durable build commit | `e571ff4a31bab50ea7924fb6a8f43388e877b09b`: only exp changed |
| Static publication commit | `e52b0254992ce540d36e4b8b4cb4e19613ba43ad`: only exp changed, all sibling root entries byte-identical |

The published receipt identifies the exact EXP source and renderer
`317418c37f1ae95ce6b925518d602c1773128435`, generated commit
`e571ff4a31bab50ea7924fb6a8f43388e877b09b`, and producer run 50117102862.
The ordinary build correctly skipped the release job; no release was requested.
The release request path has unit coverage, not a new live release in this change.

The closing documentation review found residual centralized-assembly and
rolling TEST descriptions in the older EXP manual, architecture and agent
instructions despite the first implementation checkpoint. Correct those passages
in this Markdown-only follow-up; retain historical details at their immutable
revision. No additional code or toolchain change is required for this correction.
