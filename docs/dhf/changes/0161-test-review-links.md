# Change 0161 — Link TEST reviews to their CI attempt

| Field | Value |
| --- | --- |
| Status | Accepted on DEV; MAIN rollout via 0162 and #463 |

## Objective

Link TEST variant status to the exact trusted CI run and attempt.

## Previous situation and problem

Review status could identify a failed or stale preview but lacked a direct link to its producing attempt.

## Implemented changes

Expose the trusted review_run link on current, stale and unavailable variant pages; retain compatibility with older metadata and unchanged DEV/MAIN presentation.

## Verification method

Check exact run/attempt URLs in rendered review states; retain legacy and permanent page checks.

## Verification results

PR #460 candidate CI 49013673690 and Pages 49013673943 passed; permanent DEV ordinary and independent passed. Subsequent real Hugo replay exposed a serialization-sensitive verifier (0162). MAIN promotion #463 included the correction.

## Deviations and limitations

Candidate tests did not catch actual minified unquoted attributes; later verification was required. No model or publication authorization change.

## Conclusion and acceptance

Accepted source at c9e277ce52f9917c44e3b5bba6a7da4e36d18fea; end-to-end rendering correction accepted separately.

## Remaining work

Retain exact trusted URL identity and semantic HTML checks.

## Evidence

Historical runs: [49013673690](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49013673690), [49013673943](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49013673943), [49014038471](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49014038471), [49014047200](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49014047200), [49014276646](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49014276646).

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/4ffa640766e1cebccb23855ba9b3d8318563b945/docs/dhf/changes/0161-test-review-links.md) preserves the complete initial proposal, later owner decisions, measurements and detailed chronology. Historical PR and CI metadata were checked; no historical tests were rerun.

## Original acceptance contract

The following initial conditions are historical, not new implementation instructions. Later accepted decisions and exceptions are identified above; the immutable record retains every subsequent condition.

Refs #453 / Change 0160. The model detail page reports build and verification separately but does not link to the run that produced the result. Use the existing trusted `review_run` identity from the published build plan to expose the exact GitHub Actions run and attempt on reviewed variants, including failed builds. Old TEST pages without run metadata remain valid. DEV and MAIN presentation is unchanged. No change to publication authorization, model geometry, verification or merge requirements.

### Verification

Check current, stale and unavailable preview pages with an exact attempt link; reject a missing or incorrect link when the published plan records a review run. Retain the existing legacy and permanent page checks. Update the CI manual to distinguish the CAD build, verification and review publication outcomes. Rollback: revert this presentation-only change.
