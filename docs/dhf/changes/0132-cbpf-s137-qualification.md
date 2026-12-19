# Change 0132 — Qualify CBPF and SolidCraft updates

| Field | Value |
| --- | --- |
| Status | S137 superseded without integration; S138 accepted on DEV and MAIN |

## Objective

Qualify the latest accepted immutable CBPF and SolidCraft revisions against unchanged catalog contracts.

## Previous situation and problem

The catalog used S128 and SolidCraft 0.57.0. The S137 candidate passed, but the maintainer requested the later accepted S138 and SolidCraft 0.61.0 before S137 integration.

## Implemented changes

First update only the CBPF pin to S137. After the superseding decision, use S138 and Docker v0.3.14 / SolidCraft 0.61.0 in the same delivery. Keep all model sources, references, limits, worker counts, scheduling weights and schema unchanged. Verify the actual runtime digest.

## Verification method

Run all five module suites and all 54 full cases at the exact candidate; inspect unchanged geometry, edits, persistence, assembly and drawing checks. Require normal permanent DEV and authorized MAIN gates. Do not isolate engine effects from a simultaneous CBPF change without additional evidence.

## Verification results

| Sample | CAD build and verification | Total build pipeline |
| --- | ---: | ---: |
| S137 full candidate | 572.68 s | 585.12 s |
| S138 full candidate | 390.89 s | 408.17 s |
| S138 permanent DEV baseline | 122.43 s | 134.78 s |
| S138 independent DEV regression | 380.36 s | 391.90 s |

Both full candidates passed all 54 cases and 543 reported module tests. S138 permanent DEV passed 54/54 in both profiles; DEV publication and MAIN promotion passed. Permanent MAIN CI and Pages also succeeded.

## Deviations and limitations

S137 was not integrated. S138 changes CBPF and runtime together; the samples do not isolate a speedup or control runner conditions. The independent DEV run was regression, not full proof; existing promotion full fallback remains required. S137 upstream primary agent publication failed because its source moved; upstream qualification/archive and extended checks passed.

## Conclusion and acceptance

S138 accepted via [#409](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/409) at DEV `6a2fce2ec734004a17aaa72556beea69b4b5009f`, MAIN [#410](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/410) `9a2495516060240e19564870bb3bc119f6d7eefb`. No model feature adoption was part of the update.

## Remaining work

Keep later feature adoption separate and retain exact runtime identity in verification records.

## Evidence

S137 snapshot `a85f37be275d3af4dd7a8292c718a80f94101e04`, candidate [48609224628](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48609224628). S138 `7719327bfd2292f112d3172acc262825d6c08ccf`; runtime `sha256:b2944dbb19f8e9d3348c6b664dcead983648f993e193dcb15472ed51633f8947`; candidate [48784088418](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48784088418), permanent DEV [48785864410](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48785864410) and [48785878310](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48785878310), DEV Pages [48786368075](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48786368075), MAIN [48839878416](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48839878416), Pages [48840303558](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48840303558). Issue #408.

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/cdea29ec70d18299150b60c861fcc1f4834fef63/docs/dhf/changes/0132-cbpf-s137-qualification.md) preserves the complete initial requirements, verification plan, detailed chronology and evidence. Selected integration PRs and workflow metadata were checked; historical detailed results are retained from their reports. No historical tests were rerun.

## Original acceptance contract

The original scope, requirements and verification expectations below are historical acceptance conditions, not current work instructions. Where a successor superseded a condition, the conclusion above identifies that decision.

### Objective and limits

Update the exact immutable CBPF dependency from S128 to S137, the latest archived accepted step on 2026-12-10. S137 resolves to `a85f37be275d3af4dd7a8292c718a80f94101e04` (accepted source `5d128adc37d4d71fe6cbc10d6d922ab1692ec295`). Upstream run 48580297262 passed qualification and archive jobs; its agent publication job failed with `Publication source moved`. Extended run 48581371439 passed. Both pins use SolidCraft 0.57.0 / v0.3.13; package remains cbpf. No CAD authoring, geometry, reference, verification limit, worker count, scheduling weights, infrastructure or publication-policy changes. MAIN remains S128. EXP and TEST retain their existing source and toolchain.

### Checkpoints and acceptance

1. Reserve this record before changing the pin. Verify the archived upstream SHA and accepted source/evidence, package and runtime identity.
2. Change only the two CBPF dependency fields in root ci.yml, select all existing catalog modules and all active models in full mode in the exact work-branch build.yml. No new tests or duplicated model list.
3. Require green module suites and 54/54 full CAD cases (51 public plus three internal), including existing independent reference comparisons, model-specific edits, persistence, assembly and drawing checks at their unchanged limits. Retain exact candidate artifacts and report failures by owner/check. Do not mask failures or lower limits.
4. Review the current DEV base and integrate via /merge only on green exact-head CI. Require the ordinary permanent DEV build and independent qualification under the existing pure-pin policy; record actual scope, results, published DEV manifest and timing. Do not claim speedup from different runners. Follow-up API adoption is separate.

### S138 / SolidCraft 0.61.0 — 2026-12-11

The maintainer requests the latest accepted CBPF and SolidCraft together. Continue the same workstream and PR rather than merge an already superseded S137 pin. Latest immutable snapshot `step0138` resolves to `7719327bfd2292f112d3172acc262825d6c08ccf`, accepted source `ce6a2b6ea9dc87e1b901057a7c6910fc013dd49e`, upstream primary 48778459949 and extended 48779268647 passed. The snapshot pins SolidCraft 0.61.0 / Docker v0.3.14; the Docker release was published 2026-12-11. The upstream runtime digest is `sha256:b2944dbb19f8e9d3348c6b664dcead983648f993e193dcb15472ed51633f8947`. Preserve the existing catalog configuration schema and verify the actual pulled image digest in CI. Update both CBPF fields and both SolidCraft fields. Repeat all five module suites and all 54 full cases; retain all existing checks and limits. Compare results with the green S137 candidate, but do not attribute any failure solely to the engine or CBPF without isolation. MAIN stays S128/0.57.0; EXP and TEST stay unchanged. No new CAD features or infrastructure changes.
