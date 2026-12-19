# Change 0189 — Configure exports and views for individual family targets

| Field | Value |
| --- | --- |
| Status | Accepted on DEV and MAIN; variant-level artifact configuration integrated |
| Author | ChatGPT |
| Decision | MFT restructuring requested 2026-12-15 |
| Issue | #501 |
| Base | DEV b34cbeba |
| Dependencies | Existing model variant and trusted TEST plan contracts |

## Objective

Allow individual family targets to request their own exports and review views while preserving inherited defaults.

## Previous situation and problem

All variants shared owner-level artifact and snapshot settings. Printable parts and complete assemblies therefore could not request different STL output or assembly views cleanly.

## Implemented changes

The existing plan resolver accepts optional per-variant artifacts and snapshots. An omitted setting inherits the owner value; an explicit empty list clears it. Existing validation and exact plan identity checks remain. Trusted MAIN code must understand the fields before a candidate uses them in TEST.

## Verification method

Exercise old configurations, inheritance, empty overrides, STL quality and chord settings, invalid input and trusted plan reconstruction. Review documentation and run normal DEV/MAIN integration checks.

## Verification results

Family candidate module tests passed. Isolated candidate CI [49631702122](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49631702122) passed after correcting the work request. #508 merged to DEV and MAIN promotion #513 included the extension before the MFT TEST review. No model geometry was changed by the infrastructure PR.

## Deviations and limitations

The first isolated attempt failed because verification: full was specified without a build task. This was a work-selection configuration error, not a geometry or schema implementation failure. This change does not establish a performance improvement.

## Conclusion and acceptance

Accepted via [#508](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/508) at DEV `b83b0de4136474cf7d9097b13d4b1c7dc74bb6b3`, included in MAIN [#513](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/513). The accepted configuration supports mixed assembly and printable-part targets.

## Remaining work

Keep default inheritance and trusted parser compatibility in regression tests. Model-specific export use is separate from this infrastructure delivery.

## Evidence

Family [49630094073](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49630094073), corrected candidate `8651c96b`: [49631702122](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49631702122). See #501 and #502 for MFT application.

[Issue #492](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/492) records the release work and historical acceptance reports. The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/921e7881c6377beb29d04d199b2a27bcfdbd0de0/docs/dhf/changes/0189-variant-exports.md) preserves the full chronology, original open questions and detailed evidence. Selected integration PRs and MAIN ancestry were checked during this retrospective; historical test results and timings are taken from the retained reports and issue records. No historical tests were rerun.

## Original acceptance contract

The original requirements, verification methods and delivery controls below are retained as the historical contract, not as a current work log.

### Requirements and verification

| ID | Requirement | Test |
| --- | --- | --- |
| R1 | Old owners and variant plans remain unchanged. | Existing config and plan tests pass; missing overrides inherit exact owner defaults. |
| R2 | Validate explicit artifacts and snapshots with the existing schema rules. | New tests exercise STL quality/chord, empty override, inheritance and rejected invalid entries. |
| R3 | Keep trusted publication and plan identity checks unchanged. | Existing CI, build, Pages and TEST publication tests; plan output retains exact file paths and digest. |
| R4 | Document inheritance and examples. | Review docs/ci.md against implementation. |

### Rollout and risks

The trusted MAIN TEST publisher reconstructs the candidate plan itself. It must
understand the extension before the MFT model declares the new fields. Integrate
this isolated infrastructure change through normal DEV and MAIN gates; do not
execute candidate parser code in the trusted publisher or weaken plan validation.
No model declarations, CAD geometry, release workflow or output identity change
in this PR. Existing permanent promotion rules determine regression coverage.
Rollback is an ordinary reviewed revert before use of the new fields.
