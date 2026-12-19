# Change 0226 — Retire inactive branches without losing work

| Field | Value |
| --- | --- |
| Status | Proposed implementation |
| Decision | Maintainer requests an effective cleanup, 19 December 2026 |
| Issue | #517 |
| Base | `8ee1befd9f25e6cb9e0493a8d713a6e17c7ccecd` |
| Dependency | Existing branch-cleanup module and Change 0196 |

## Objective

Keep only permanent branches and active development branches in the working inventory. Preserve the exact source of abandoned experiments without leaving them as working branches.

## Previous situation and problem

The existing sweep removes only exact merged heads. The latest audit (run 50507298408) found 63 closed-unmerged temporary branches, four active PR branches and six branches without a PR. It removed nothing. Closing a rejected experiment therefore does not remove its working branch.

## Intended behaviour

| Branch state | Action |
| --- | --- |
| Exact integrated head | Existing lease-protected deletion |
| Exact head of a closed, unmerged same-repository PR | Archive exact commit and delete the branch atomically during sweep |
| Advanced/reused or without a PR | Retain unless maintainer explicitly selects its exact branch and SHA for retirement |
| Open PR head or base, permanent, generated or unknown prefix | Retain; never retire |

Archive tags use `archive/branches/<branch>/<full SHA>`. The original commit remains reachable, without a new working branch or a product release. An existing tag must never be overwritten. Use a single atomic Git push for tag creation and lease-protected deletion. An explicit retirement request contains one or more exact branch/SHA pairs, not a wildcard. A moved head, newly open PR or failed archive must prevent removal. An absent branch is reported as already absent, not deleted.

## Requirements and verification

| ID | Independent test / expected result |
| --- | --- |
| R1 | Sweep fixture: integrated heads deleted; exact closed unmerged heads archived; active, advanced, no-PR and protected refs retained. |
| R2 | Local bare Git remote: archived tag resolves to original commit and original history; successful branch removal; branch advance or conflicting archive tag leaves branch intact. |
| R3 | Explicit retirement: exact no-PR and advanced head accepted, stale SHA and open PR rejected; protected/unknown prefix refused; malformed requests fail before writes. |
| R4 | Trusted default-branch workflow accepts owner-authorized command; no write on audit or untrusted source; no new CAD or release workflow. |
| R5 | Live cleanup: record counts, exact archive refs, remaining active/protected branches and failures. Re-run is safe. |

## Rollout

1. Implement in the existing module, update operational documentation and run module tests.
2. Integrate through the existing merge policy and activate on MAIN after the required gates.
3. Sweep closed PR heads; explicitly retire reviewed historical no-PR heads only after rechecking exact identity.
4. Verify remote tag and branch inventory; record recovery instructions and remaining work.

## Limits

Do not merge rejected work or modify CAD models, Pages, release versions, permanent branches or open PRs. Unknown branches such as release-exp are not covered. The archival namespace is for retired work only; it is not a product-release or milestone scheme. GitHub does not provide a transaction spanning PR metadata and Git refs; recheck PRs immediately before the atomic push and reject changed source refs with the Git lease.
