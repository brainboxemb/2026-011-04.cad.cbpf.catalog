# Change 0189 — Configure exports and views for individual family targets

| Field | Value |
| --- | --- |
| Status | Prerequisite review candidate |
| Author | ChatGPT |
| Decision | MFT restructuring requested 2026-12-15 |
| Issue | #501 |
| Base | DEV b34cbeba |
| Dependencies | Existing model variant and trusted TEST plan contracts |

## Summary

Allow an assembly family to request STL and extra views for individual variants.
A complete assembly can keep its own exploded views, while single-part targets
request STL without inheriting inappropriate assembly views.

## Problem and behaviour

| Current | Proposed |
| --- | --- |
| Artifacts and additional snapshots are shared by all variants. | Optional variant overrides replace owner settings; omission inherits. |
| A family cannot cleanly mix assemblies and printable parts. | The plan resolves each variant using its own selected artifacts and views. |

## Requirements and verification

| ID | Requirement | Test |
| --- | --- | --- |
| R1 | Old owners and variant plans remain unchanged. | Existing config and plan tests pass; missing overrides inherit exact owner defaults. |
| R2 | Validate explicit artifacts and snapshots with the existing schema rules. | New tests exercise STL quality/chord, empty override, inheritance and rejected invalid entries. |
| R3 | Keep trusted publication and plan identity checks unchanged. | Existing CI, build, Pages and TEST publication tests; plan output retains exact file paths and digest. |
| R4 | Document inheritance and examples. | Review docs/ci.md against implementation. |

## Rollout and risks

The trusted MAIN TEST publisher reconstructs the candidate plan itself. It must
understand the extension before the MFT model declares the new fields. Integrate
this isolated infrastructure change through normal DEV and MAIN gates; do not
execute candidate parser code in the trusted publisher or weaken plan validation.
No model declarations, CAD geometry, release workflow or output identity change
in this PR. Existing permanent promotion rules determine regression coverage.
Rollback is an ordinary reviewed revert before use of the new fields.

## Evidence and open checks

The same code passed the module tests in family CI 49630094073. Its separate
exact-source CI and later permanent promotion are required before MFT TEST.
