# Change 0185 — License catalog designs separately from repository software

| Field | Value |
| --- | --- |
| Status | Policy candidate; integration pending |
| Author | ChatGPT, at maintainer request |
| Decision | Maintainer approved CC BY-NC-SA 4.0 for owned designs and MIT for repository Python infrastructure on 2026-12-15 |
| Issue | [#492 — Model releases](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/492) |
| Base revision | `3e43c0573e2b9be88b9b6fe4e191aa1f2244d0ca` |
| Dependencies | Changes 0182–0184 for release packaging |

## Summary

Apply separate licenses to the catalog's own designs and Python infrastructure. Use the official license references and make the scope explicit. Do not assign new rights to third-party material.

## Problem

The catalog contains design sources written in Python alongside the Python build tools. A repository-wide MIT notice would obscure the intended license of the designs.

## Behaviour

| Current | Intended |
| --- | --- |
| No root license notice | Root notice explains the two licenses |
| No explicit distinction | Owned design sources and their CAD exports use CC BY-NC-SA 4.0; owned Python infrastructure uses MIT |
| Third-party rights unspecified | Existing notices and rights remain in force |

## Requirements

| ID | Requirement |
| --- | --- |
| R1 | Link to the official Creative Commons deed and legal code and the official MIT reference. |
| R2 | Include the full MIT license notice and restrict its scope to repository-owned Python infrastructure under modules/. |
| R3 | Apply the model policy to owned designs, including their Python model definitions and generated CAD files. Do not relicense third-party material. |
| R4 | Explain attribution, noncommercial use and share-alike requirements in the README. |
| R5 | Preserve existing model geometry, verification, dependency pins and release branches. |

## Out of scope

Auditing third-party rights for each model, changing past release packages, model-specific overrides in the website or manifest, and activating production publication. These remain separate release work.

## Verification

| Check | Covers | Method | Expected result |
| --- | --- | --- | --- |
| Notice review | R1–R4 | Inspect root notice and README against official license terms | Both scopes clear; official references present; no third-party relicensing |
| Package compatibility | R2, R3 | Inspect existing release source inventory | Root LICENSE.md is already selected for new packages built from the licensed source |
| Change scope | R5 | Review PR file list and ordinary CI | Documentation only, apart from branch-local work selection; no model or generated ref changes |

## Rollout

1. Add the scoped root notice and README link on a DEV-based branch.
2. Run the existing PR checks without requesting a CAD rebuild.
3. Integrate using the normal merge policy. Carry the license notice into future releases and add model-level attribution/overrides separately.

## Risks and rollback

Copyright notices and third-party rights must remain intact. Creative Commons does not grant patent or trademark rights. A later license change does not revoke permissions already granted under the terms. Revert erroneous documentation through normal review; consult the rights holder if a grant was incorrect.

## Open questions

- [ ] Review third-party reference provenance and model-specific exceptions before distributing affected models.
- [ ] Add license display and per-owner attribution to the catalog and release manifest.
