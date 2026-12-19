# Change 0162 — Verify rendered TEST CI links

| Field | Value |
| --- | --- |
| Status | Accepted on DEV and MAIN |

## Objective

Verify actual anchor targets independently of Hugo serialization.

## Previous situation and problem

Real Hugo replay #461 failed the literal quoted href requirement after rendering 77 pages, although minified HTML may omit quotes.

## Implemented changes

Parse anchor attributes rather than requiring exact literal HTML spelling; preserve exact run and attempt target comparison.

## Verification method

Test quoted and unquoted links, missing and incorrect targets; replay actual current, stale and unavailable review states before MAIN activation.

## Verification results

PR #462 passed CI 49014621196 and Pages 49014621200. Replay 49014636409 passed all three states, 53 variants each, 10 retained files byte-identical, DEV unchanged. Permanent DEV 49014781364 and 49014791263 passed. #463 promotion accepted.

## Deviations and limitations

Earlier promotion #458 had action_required checks and retry returned HTTP 403; replaced by #463 through governed checks. No test bypass.

## Conclusion and acceptance

Accepted at d09fd1c5e35ceb41d499b0ddf7d662ff0ddba9de, MAIN e78d0555e880db3c109cdf81124675e2f90d563f.

## Remaining work

Retain semantic render assertions; do not infer publication acceptance from source-only tests.

## Evidence

Historical runs: [49014276646](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49014276646), [49014621196](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49014621196), [49014621200](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49014621200), [49014636409](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49014636409), [49014781364](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49014781364), [49014791263](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49014791263), [49014902382](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49014902382), [49014902403](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49014902403).

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/4ffa640766e1cebccb23855ba9b3d8318563b945/docs/dhf/changes/0162-test-link-render-check.md) preserves the complete initial proposal, later owner decisions, measurements and detailed chronology. Historical PR and CI metadata were checked; no historical tests were rerun.

## Original acceptance contract

The following initial conditions are historical, not new implementation instructions. Later accepted decisions and exceptions are identified above; the immutable record retains every subsequent condition.

Refs #453 / Change 0161. Actual Hugo replay #461, CI 49014276646, failed on the exact CI link check after rendering 77 pages. The verifier currently requires literal quoted HTML attributes, but Hugo minifies output. Parse actual anchor attributes rather than requiring particular serialization. Keep exact URL identity, including run and attempt. Check quoted and unquoted links, wrong target and missing target. Replay all three actual TEST states before MAIN activation. No changes to model data or permanent checks. Rollback: revert this focused fix.
