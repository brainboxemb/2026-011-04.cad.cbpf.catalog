# S121 scheduling hint refresh

| Field | Value |
| --- | --- |
| Status | Accepted on DEV and included in MAIN S121 promotion |

## Objective

Refresh scheduling estimates using the latest complete exact-source paired S121 evidence.

## Previous situation and problem

S115 weights covered only 59 cases and predated independent profile changes; partial newer measurements were not an equivalent complete pair.

## Implemented changes

Updated hints from exact DEV c6a52e6f paired full/baseline runs covering all 64 cases. Seven subsequently changed MFT cases retained conservative measured hints until complete new pair.

## Verification method

Baseline work-branch and permanent full 64-case qualification; compare actual workers without equating a theoretical schedule with measured elapsed time.

## Verification results

Input full 472.61 s native / baseline 149.44 s. Exact #123 CI 47893668160 passed. Permanent full 64/64 309.81 s native/331.75 s host, workers 282.28/309.60/294.83; baseline 64/64 164.04/181.69, workers 161.65/161.77/163.60. MAIN #125 accepted exact complete DEV receipt.

## Deviations and limitations

Different workers and changed verification costs mean observed wall-time changes are not controlled schedule speedup. Scheduling hints do not authorize any reuse or skipped checks.

## Conclusion and acceptance

Accepted #123 at b5f7458fbdf00c10ba8d78b62e755420e6c492cb and promoted through #125.

## Remaining work

Refresh weights only from complete comparable paired measurements; retain independent qualification policy.

## Evidence

Historical runs: [47889348500](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/47889348500), [47889329856](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/47889329856), [47893668160](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/47893668160), [47894318207](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/47894318207), [47894340275](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/47894340275), [47895627498](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/47895627498).

The [original byte-identical inventory record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/c3e95a6ad453bf5a9f3161b463570ffb0b4f93b3/docs/dhf/changes/0009-s121-native-weights.md) is preserved in the immutable Git tree. Its historical scope, exact numbers, acceptance conditions and chronology remain available without modification. The current canonical file is a retrospective engineering review. Integration and historical CI metadata were checked; no historical tests were rerun.

## Original acceptance contract

The following historical conditions are not new implementation instructions. See the immutable original for its complete wording and recorded results.

The previously published weights were from S115, covered 59 cases, and predated the Wood LED and MFT independent verification changes. Replace them using the latest **complete exact-source paired** S121 profiles: DEV c6a52e6f, full run 47889348500 (472.61 s native), baseline run 47889329856 (149.44 s native), same pin/configuration and all 64 case IDs. This is the latest complete pair, **not** a fresh complete measurement of the post-#121/#122 tree. The seven subsequently changed MFT cases retain measured conservative hints until the next complete pair is available; partial-run values are not silently mixed in. Scheduling hints do not authorize any qualification reuse or skip.

Validate all 64 cases with the new weights in baseline work-branch CI and exact permanent full qualification after integration. Compare actual worker times and report runner variation. Do not claim a new wall-time result from a theoretical schedule. No qualification checks or model geometry change.
