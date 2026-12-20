# Change 0233 — Dispatch Pages directly from the accepted source branch

| Field | Value |
| --- | --- |
| Status | Implemented on candidate branch; exact candidate acceptance pending |
| Date | 2026-12-20 |
| Author | ChatGPT, at maintainer request |
| Decision | Continue the approved CI simplification; retire the completed migration fallback |
| Issue | [#10](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/10), Change 0223 finding A5 |
| DEV base | `67ea0c8c2ae9a0e4fed29f551dde8ffebd48a143` |
| Dependencies | MAIN promotion #629 and corrective publication #632; branch-local Pages and trusted MAIN publisher |

## Summary

DEV currently fetches MAIN after a successful CAD build to decide where to start Pages. This was needed before the independent MAIN publisher was installed. MAIN, DEV and EXP now have branch-local render workflows, and MAIN has the trusted publisher. Remove the obsolete destination fallback; keep the existing refresh of all renderers when the MAIN publisher workflow changes.

## Problem and behaviour

| Current | Intended |
| --- | --- |
| DEV and EXP dispatch can fetch the MAIN branch and select the earlier centralized MAIN renderer when the publisher marker is missing. | The current DEV and MAIN code dispatches the renderer for the successful source branch. No extra MAIN fetch for DEV. |
| MAIN dispatches all three renderers when its publisher workflow changes. | Retain that behaviour, including the comparison to its first parent. |
| The earlier source revisions contain their own pre-cutover dispatch logic. | Historical checkouts retain their source and recovery behaviour. The isolated EXP implementation remains unchanged. |

Live inventory at the start of this change: MAIN `e01994c5`, DEV `67ea0c8c`, EXP `60e61fac`. MAIN and DEV have byte-identical Pages and trusted publisher workflow files. EXP has its own read-only permanent renderer and notifies the trusted MAIN writer. No current source lane requires centralized MAIN rendering for DEV.

## Requirements

| ID | Requirement |
| --- | --- |
| R1 | DEV dispatch must select DEV without reading or fetching MAIN. |
| R2 | MAIN must select MAIN alone when the publisher workflow is unchanged, and MAIN, DEV and EXP when it changes. |
| R3 | Temporary branches must not dispatch a permanent Pages renderer. |
| R4 | An invalid current MAIN checkout without the trusted publisher must fail rather than restore the obsolete central route. |
| R5 | No change to the trusted publisher, workflow names, artifact authorization, model sources or verification scope. |

## Verification

| Check | Covers | Method and expected result |
| --- | --- | --- |
| DEV and EXP branch-local route | R1, R3 | Call the dispatch helper with both permanent branch names; no Git call occurs. Temporary names are refused. EXP source itself is not edited. |
| MAIN publisher change | R2, R4 | Use the existing Git tree comparison tests for unchanged and changed publisher markers; missing current marker fails. |
| Candidate and permanent integration | R5 | Run CI module tests on the candidate. Keep ordinary and independent DEV gates and Pages publication. Confirm the live DEV renderer is dispatched without an extra MAIN fetch. |
| Promotion | R5 | Preserve the complete promotion and permanent MAIN checks. Confirm MAIN dispatches only its own renderer when its workflow is unchanged. |

The change modifies the CI module, so its existing full-impact policy will still select the active catalog in permanent DEV. The candidate itself requires CI tests only. Do not reduce the permanent checks as part of this cleanup.

## Out of scope

No modification to EXP, publisher permissions, all-lane bootstrap, duplicate PR render workflows (A3), impact selection (A4), CAD, runtime pins or NRK. No removal of historical Git revisions.

## Rollout

1. Reserve this change and verify current permanent workflow inventory.
2. Remove the fallback and update the dispatch tests and current CI guidance.
3. Run the exact candidate. Keep it separate until correction 0234 is verified by an actual MAIN publication.
4. Integrate with the repository merge policy; verify DEV and later MAIN.

## Risks and rollback

A rollback to a pre-cutover source must use that source's own workflows. Current DEV now assumes the accepted MAIN publisher exists, as does the permanent Pages notification. If the MAIN publisher is missing, restore the accepted workflow rather than send DEV output to MAIN. Revert this change through the normal merge process if branch-local dispatch fails.

## Open questions

- [ ] Exact candidate and permanent acceptance.
- [ ] Later MAIN promotion and live dispatch evidence.
- [ ] Independent PR rendering consolidation remains A3; no workflow removed here.

## Integration checkpoint

Candidate `c08cbac5` passed CI 50600556426. The branch is reconciled with DEV `5c1b4f54` so that Change 0234 and its documentation remain intact. Exact candidate re-verification is required. Do not merge until corrective MAIN publication succeeds.

## Implementation checkpoint

The single dispatch helper now validates the branch and returns DEV or EXP without a Git command. MAIN compares the current publisher workflow blob with its first parent's blob, as before. A missing current publisher raises an error. The unit tests assert both the selected references and the absence of unnecessary subprocess calls. No workflow file changes.
