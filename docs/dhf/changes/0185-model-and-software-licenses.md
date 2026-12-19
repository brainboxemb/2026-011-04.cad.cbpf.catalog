# Change 0185 — License catalog designs separately from repository software

| Field | Value |
| --- | --- |
| Status | Accepted on DEV and MAIN; third-party provenance remains separate |
| Author | ChatGPT, at maintainer request |
| Decision | Maintainer approved CC BY-NC-SA 4.0 for owned designs and MIT for repository Python infrastructure on 2026-12-15 |
| Issue | [#492 — Model releases](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/492) |
| Base revision | `3e43c0573e2b9be88b9b6fe4e191aa1f2244d0ca` |
| Dependencies | Changes 0182–0184 for release packaging |

## Objective

Apply the maintainer-approved licenses to the catalog's own designs and repository-owned infrastructure without assigning rights to third-party material.

## Previous situation and problem

The catalog contains Python model definitions as well as Python build tools. A single repository-wide MIT license would misrepresent the intended design license.

## Implemented changes

The root notice and README distinguish CC BY-NC-SA 4.0 for original owned model definitions and CAD exports from MIT for owned Python infrastructure under modules/. They include official references and MIT license text. Existing third-party notices and rights remain applicable.

## Verification method

Review the scoped notice and README against the specified terms, inspect the package source inventory for inclusion of the notice, and check the change scope against unchanged geometry, pins and release branches.

## Verification results

The owner decision was recorded on 15 December 2026. PR #503 integrated the scoped notice; ordinary DEV and independent verification both passed. The original record does not provide a separate license-review test count. No production release was created.

## Deviations and limitations

The policy is not a model-by-model rights audit. It does not establish redistribution permission for imported references or vendor geometry and does not change rights already granted.

## Conclusion and acceptance

Accepted via [#503](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/503) at DEV `d4369c723d7df7ede0beef248a27bf36e5fc34a5`, included in MAIN [#513](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/513). The dual license decision is implemented; Changes 0191 and 0199 address visibility.

## Remaining work

Review provenance and applicable notices for each selected release. Preserve immutable historical packages.

## Evidence

Permanent [49627844771](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49627844771) and [49627865693](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49627865693). Maintainer decision and delivery recorded in issue #492.

[Issue #492](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/492) records the release work and historical acceptance reports. The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/921e7881c6377beb29d04d199b2a27bcfdbd0de0/docs/dhf/changes/0185-model-and-software-licenses.md) preserves the full chronology, original open questions and detailed evidence. Selected integration PRs and MAIN ancestry were checked during this retrospective; historical test results and timings are taken from the retained reports and issue records. No historical tests were rerun.

## Original acceptance contract

The original requirements, verification methods and delivery controls below are retained as the historical contract, not as a current work log.

### Requirements

| ID | Requirement |
| --- | --- |
| R1 | Link to the official Creative Commons deed and legal code and the official MIT reference. |
| R2 | Include the full MIT license notice and restrict its scope to repository-owned Python infrastructure under modules/. |
| R3 | Apply the model policy to owned designs, including their Python model definitions and generated CAD files. Do not relicense third-party material. |
| R4 | Explain attribution, noncommercial use and share-alike requirements in the README. |
| R5 | Preserve existing model geometry, verification, dependency pins and release branches. |

### Out of scope

Auditing third-party rights for each model, changing past release packages, model-specific overrides in the website or manifest, and activating production publication. These remain separate release work.

### Verification

| Check | Covers | Method | Expected result |
| --- | --- | --- | --- |
| Notice review | R1–R4 | Inspect root notice and README against official license terms | Both scopes clear; official references present; no third-party relicensing |
| Package compatibility | R2, R3 | Inspect existing release source inventory | Root LICENSE.md is already selected for new packages built from the licensed source |
| Change scope | R5 | Review PR file list and ordinary CI | Documentation only, apart from branch-local work selection; no model or generated ref changes |

### Rollout

1. Add the scoped root notice and README link on a DEV-based branch.
2. Run the existing PR checks without requesting a CAD rebuild.
3. Integrate using the normal merge policy. Carry the license notice into future releases and add model-level attribution/overrides separately.

### Risks and rollback

Copyright notices and third-party rights must remain intact. Creative Commons does not grant patent or trademark rights. A later license change does not revoke permissions already granted under the terms. Revert erroneous documentation through normal review; consult the rights holder if a grant was incorrect.
