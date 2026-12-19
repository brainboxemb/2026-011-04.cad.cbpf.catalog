# Change 0111 — Restore qualified DEV catalog

| Field | Value |
| --- | --- |
| Status | Accepted on DEV; website activation completed separately |

## Objective

Restore the complete qualified DEV catalog and ordinary generated-model publication after the temporary reduced-scope freeze.

## Previous situation and problem

Only one owner remained active during infrastructure stabilization. The full accepted inventory needed restoration without modifying geometry or verification. The old MAIN Pages workflow was incompatible with the new assembler.

## Implemented changes

Restore 32 parked owner flags, select all 33 owners and five modules for full qualification, and enable only ordinary DEV build publication with exact-source and completed-plan checks. Keep MAIN promotion, automatic Pages dispatch and rolling TEST frozen until the stable renderer is ready.

## Verification method

Run exact full candidate checks, ordinary DEV and independent qualification at the actual merge SHA. Inspect generated public inventory and private-case exclusion; compare sibling scopes.

## Verification results

Candidate [48536676605](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48536676605) passed 523 software tests and 52/52 full cases (CAD build and verification 321.00 s; total build pipeline 336.66 s). Ordinary DEV passed 52 cases (114.69 s CAD, 129.27 s pipeline). Independent qualification [48537826475](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48537826475) subsequently passed. Generated DEV contains 49 public variants, excluding three internal cases.

## Deviations and limitations

The candidate full and ordinary baseline timings are not comparable performance measurements. The original delivery did not activate the website. Exact dispatcher repair and stable publication were separate.

## Conclusion and acceptance

Accepted via [#379](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/379) at DEV `f3ae18552119214230020b62634cf06d05142995`. The catalog inventory and generated DEV scope were restored.

## Remaining work

See Changes 0112 and 0115 for stable publication and automatic dispatch.

## Evidence

Prior full candidate #377 [48532442568](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48532442568); candidate `fd3a35ca66c317782956f78ac25671eb6e134c6c` [48536676605](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48536676605). Permanent [48537809442](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48537809442) and [48537826475](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48537826475); build `650fd99af24b4fbc5e6987469848100590823d5d`. Issues #178 and #378.

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/cdea29ec70d18299150b60c861fcc1f4834fef63/docs/dhf/changes/0111-restore-qualified-catalog.md) preserves the complete initial requirements, verification plan, detailed chronology and evidence. Selected integration PRs and workflow metadata were checked; historical detailed results are retained from their reports. No historical tests were rerun.

## Original acceptance contract

The original scope, requirements and verification expectations below are historical acceptance conditions, not current work instructions. Where a successor superseded a condition, the conclusion above identifies that decision.

### Checkpoints

1. Restore all 32 parked owners. Select every owner and every existing software module for exact full candidate checks. Preserve reference bytes and verification-only exclusions.
2. Enable only DEV permanent publication after successful build, retaining exact freshness and completed-plan checks. Test the changed workflow boundary. Keep PR/qualification read-only; no automatic TEST publication or Pages dispatch.
3. Governed merge after successful exact candidate. Inspect permanent actual source SHA, independent qualification, generated DEV inventory and plan provenance; verify MAIN and sibling scopes unchanged. Record the still-required stable Pages activation separately, not as a successful website publication.
