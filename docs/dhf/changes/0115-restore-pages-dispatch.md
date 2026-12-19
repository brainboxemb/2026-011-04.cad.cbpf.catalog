# Change 0115 — Restore permanent Pages dispatch

| Field | Value |
| --- | --- |
| Status | Accepted on DEV; actual automatic stable publication demonstrated |

## Objective

Restore automatic Pages dispatch after successful ordinary permanent builds and prove the corrected active merge dispatcher uses the exact merged SHA.

## Previous situation and problem

MAIN had the accepted stable renderer after #385, but automatic DEV/EXP dispatch remained disabled to avoid the obsolete writer. The next merge needed to prove exact source propagation in the default-branch workflow.

## Implemented changes

Restore the existing success-only dispatch step for ordinary MAIN, DEV and EXP builds; PRs, failed builds and independent qualification remain nonpublishing. At this historical stage the trusted stable renderer assembled all scopes. Update the existing workflow boundary tests and architecture documentation.

## Verification method

Run CI/Pages candidate tests without CAD. After governed merge, inspect requested and actual source SHA, ordinary and independent DEV results, 49 public rows and automatic Pages provenance for all three existing scopes. Verify unrelated generated scopes unchanged.

## Verification results

Candidate passed 201 tests with one existing skip and read-only Pages. Permanent DEV ordinary and independent runs checked out the exact merged SHA. Ordinary 52 baseline cases took 81.80 s CAD / 96.73 s pipeline; independent 52 full cases took 396.29 s CAD / 412.09 s pipeline. Automatic Pages published the generated site, with MAIN/DEV/TEST manifests matching exact source, build and renderer. MAIN and TEST build trees were unchanged.

## Deviations and limitations

Cleanup dispatch returned HTTP 500 after the successful merge and CI dispatch; the existing sweep succeeded. No merge retry was needed. Public HTTP was unavailable; generated HTML and deployment evidence were checked. Different verification profiles are not comparable performance samples.

## Conclusion and acceptance

Accepted via [#386](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/386) at DEV `018bb0f7224597e29bf2b345eb3cc852f2531575`. Automatic stable Pages and exact active dispatcher were demonstrated. Issues #178, #378 and #381 closed.

## Remaining work

EXP activation was separate (0117). Later independent-renderer architecture supersedes this historical shared renderer route.

## Evidence

Candidate `01d3937a069b0e47bc95a10980dd1fdeca808fa9`: [48552142145](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48552142145), Pages [48552141933](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48552141933). Permanent [48552370777](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48552370777), [48552398368](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48552398368), cleanup [48552528517](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48552528517), auto Pages [48552788158](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48552788158). Build `6b15b7f83c16c5bbc2d463a9a9cd98b6e061687e`, site `a9889f9caef02248a01eb0e66210d84f011c8775`.

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/cdea29ec70d18299150b60c861fcc1f4834fef63/docs/dhf/changes/0115-restore-pages-dispatch.md) preserves the complete initial requirements, verification plan, detailed chronology and evidence. Selected integration PRs and workflow metadata were checked; historical detailed results are retained from their reports. No historical tests were rerun.

## Original acceptance contract

The original scope, requirements and verification expectations below are historical acceptance conditions, not current work instructions. Where a successor superseded a condition, the conclusion above identifies that decision.

### Objective and acceptance

Restore the original automatic Pages dispatch on successful ordinary permanent builds (MAIN, DEV, EXP) using the existing stable renderer only. No PR, failed build or independent qualification publication; no rolling TEST activation. No new job or script, no model, pin, verification or selection-policy change. EXP source remains historical and untouched until #383's separate controlled reconciliation.

1. Update the existing workflow condition and its existing boundary test; keep the exact-source guard, successful publisher and stable-only Pages permissions. PR explicitly selects CI/Pages tests, no CAD; permanent full impact remains unchanged.
2. Update the single architecture page, AGENTS, CI manual and live plan to reflect actual accepted stable publication and the candidate dispatch change. Record prior accepted evidence and actual remaining tasks.
3. Governed DEV merge after green candidate CI and read-only Pages. Verify active MAIN merge dispatcher actually passes the new merge SHA as workflow input, exact permanent checkout and independent result, generated 49 public variants, and successful automatic Pages assembly of MAIN/DEV/TEST with unchanged sibling scopes. Compare published manifest identities with exact source/build/renderer.
4. Keep #178 open until actual automatic dispatch works. Close #378 only with actual active default-branch dispatch evidence. No automatic EXP activation; #383 remains separate.
