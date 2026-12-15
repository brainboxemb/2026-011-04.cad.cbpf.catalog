# Change 0187 — Show published model versions on catalog pages

| Field | Value |
| --- | --- |
| Status | Pages candidate verified; refreshed integration pending |
| Author | ChatGPT, at maintainer request |
| Decision | Show actual stable releases without republishing their CAD files |
| Issue | [#492 — Model releases](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/492) |
| Base revision | `c2cd601b64c53f5af1fbe2fc2ffef340c60b35f0` |
| Dependencies | Changes 0182–0186; stable package manifest and release branch |

## Summary

Show published model versions on the catalog website. Link each version to its exact release commit, source package and available CAD files. Keep the existing development downloads separate.

## Problem

The catalog currently shows moving development and build outputs. A reader cannot find an immutable model version from its catalog page.

## Behaviour

| Current | Intended |
| --- | --- |
| No release section | Show actual stable releases for the model owner |
| Links to accepted build scope | Additional immutable links to released files |
| No production branch yet | No release is listed until a real release exists |

## Requirements

| ID | Requirement |
| --- | --- |
| R1 | Pages assembly must read the stable release ref once, fetch its exact commit and use one index for all rendered scopes. Missing release ref is a valid empty index; a read failure is not. |
| R2 | Accept only stable package manifests with matching owner, version, inventory paths and recorded source/build identities. Link only files present in that commit. |
| R3 | Show versions in descending numeric order, scoped to the physical owner. Variant pages must only link their own released files when present; family pages link the whole package. |
| R4 | Links must include the immutable release commit, not the moving release ref. Do not copy released CAD files into Pages. |
| R5 | Leave the release branch, development models, existing build downloads and normal qualification policy unchanged. |

## Out of scope

Durable ZIP asset publication, model-specific license metadata, creating actual releases and automatic Pages refresh immediately after a release. The existing scoped licensing notice remains in the source package when applicable.

## Verification

| Check | Covers | Method | Expected result |
| --- | --- | --- | --- |
| Index | R1, R2 | Real Git fixtures with absent ref, two releases, malformed manifests and missing files | Empty only for missing ref; valid releases ordered; invalid contents refused |
| Rendering | R3, R4 | Hugo preview with an isolated fixture and existing catalog | Owner links and applicable variant links point to exact commits; no CAD files copied |
| Boundaries | R5 | Pages module and existing Pages PR checks | No CAD build or release publication; existing navigation unaffected |

## Rollout

1. Reserve change and select Pages module tests.
2. Add a read-only release index and render a small releases panel.
3. Test absent and populated release indexes without creating a production release.
4. Integrate after preceding release workflow changes and normal Pages checks.

## Risks and rollback

A malformed release index must fail before rendering rather than show false download links. A concurrent new release may appear on the next Pages refresh; links already rendered remain valid. Revert the renderer change through normal source integration.

## Open questions

- [ ] Select durable per-version ZIP distribution.
- [ ] Add release-triggered Pages refresh after publication.
- [ ] Add explicit per-owner license and third-party attribution display.

## Evidence

PR #506 exact head 1f2cdc63d3aaab85c2d0d7a364f34cd1d624ebdd passed module CI 49630193698 (71 tests, two skipped) and actual Pages run 49630193683 (four release-specific Git/Hugo tests passed without skips; actual durable scope rendered in 5.10 s). The populated Hugo witness proves numeric ordering, variant filtering and immutable package/file links; the actual catalog has no stable release ref, so no fictitious release is shown. #505 merged during verification; the refreshed branch preserves the identical tested code and both change records. The new exact head requires qualification. No production ref writes or durable ZIP distribution are implied.
