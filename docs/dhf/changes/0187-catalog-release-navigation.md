# Change 0187 — Show published model versions on catalog pages

| Field | Value |
| --- | --- |
| Status | Accepted on DEV and MAIN; populated release panel tested with fixtures |
| Author | ChatGPT, at maintainer request |
| Decision | Show actual stable releases without republishing their CAD files |
| Issue | [#492 — Model releases](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/492) |
| Base revision | `c2cd601b64c53f5af1fbe2fc2ffef340c60b35f0` |
| Dependencies | Changes 0182–0186; stable package manifest and release branch |

## Objective

Let catalog readers locate immutable released model versions and files separately from moving development downloads.

## Previous situation and problem

Catalog pages linked current build output. There was no stable version navigation, and no production release ref existed.

## Implemented changes

The renderer reads a single exact release snapshot, validates package manifests and file paths, sorts versions numerically, and provides owner and applicable variant links pinned to immutable commits. An absent branch yields an empty index; a read failure or malformed manifest is not treated as an empty catalog. Released CAD files are not copied into Pages.

## Verification method

Use Git fixtures with absent ref, multiple versions, malformed manifests and missing files. Render populated Hugo pages and the actual catalog. Check numerical ordering, variant filtering, immutable links and unchanged existing downloads.

## Verification results

Original CI passed 71 tests with two skips. The actual Hugo run passed four release-specific Git/Hugo checks without skips and rendered the durable scope in 5.10 s. The actual catalog correctly displayed no stable releases. Refreshed #507 module and Pages checks and permanent DEV gates passed.

## Deviations and limitations

The populated panel used fixture packages; no real stable package existed. The measured rendering time is a single sample, not a comparative improvement. Initial PR #506 was superseded after #505 integrated.

## Conclusion and acceptance

Accepted via [#507](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/507) at DEV `b34cbeba15715c1b5bf2da19fd604d1518e04d84`, included in MAIN [#513](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/513). Immutable navigation was demonstrated without live publication.

## Remaining work

Check the links against the first authorized real release. Durable ZIP and automatic refresh are covered by Changes 0188–0190.

## Evidence

Original [#506](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/506) head `1f2cdc63d3aaab85c2d0d7a364f34cd1d624ebdd`: [49630193698](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49630193698), [49630193683](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49630193683). Permanent [49631171147](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49631171147) and [49631206626](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49631206626).

[Issue #492](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/492) records the release work and historical acceptance reports. The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/921e7881c6377beb29d04d199b2a27bcfdbd0de0/docs/dhf/changes/0187-catalog-release-navigation.md) preserves the full chronology, original open questions and detailed evidence. Selected integration PRs and MAIN ancestry were checked during this retrospective; historical test results and timings are taken from the retained reports and issue records. No historical tests were rerun.

## Original acceptance contract

The original requirements, verification methods and delivery controls below are retained as the historical contract, not as a current work log.

### Requirements

| ID | Requirement |
| --- | --- |
| R1 | Pages assembly must read the stable release ref once, fetch its exact commit and use one index for all rendered scopes. Missing release ref is a valid empty index; a read failure is not. |
| R2 | Accept only stable package manifests with matching owner, version, inventory paths and recorded source/build identities. Link only files present in that commit. |
| R3 | Show versions in descending numeric order, scoped to the physical owner. Variant pages must only link their own released files when present; family pages link the whole package. |
| R4 | Links must include the immutable release commit, not the moving release ref. Do not copy released CAD files into Pages. |
| R5 | Leave the release branch, development models, existing build downloads and normal qualification policy unchanged. |

### Out of scope

Durable ZIP asset publication, model-specific license metadata, creating actual releases and automatic Pages refresh immediately after a release. The existing scoped licensing notice remains in the source package when applicable.

### Verification

| Check | Covers | Method | Expected result |
| --- | --- | --- | --- |
| Index | R1, R2 | Real Git fixtures with absent ref, two releases, malformed manifests and missing files | Empty only for missing ref; valid releases ordered; invalid contents refused |
| Rendering | R3, R4 | Hugo preview with an isolated fixture and existing catalog | Owner links and applicable variant links point to exact commits; no CAD files copied |
| Boundaries | R5 | Pages module and existing Pages PR checks | No CAD build or release publication; existing navigation unaffected |

### Rollout

1. Reserve change and select Pages module tests.
2. Add a read-only release index and render a small releases panel.
3. Test absent and populated release indexes without creating a production release.
4. Integrate after preceding release workflow changes and normal Pages checks.

### Risks and rollback

A malformed release index must fail before rendering rather than show false download links. A concurrent new release may appear on the next Pages refresh; links already rendered remain valid. Revert the renderer change through normal source integration.
