# Change 0099 — Exact workflow attempt evidence

| Field | Value |
| --- | --- |
| Status | Accepted on DEV; actual rerun artifact coexistence demonstrated |
| Issue | [#348 — Verification reporting](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/348) |

## Objective

Retain and retrieve exact workflow-attempt evidence so a later rerun cannot hide an earlier successful full result.

## Previous situation and problem

Existing artifact names used only the run ID, and the reader scanned only the latest attempt. A failed rerun could hide an earlier successful full attempt, or an ambiguous archive could be assigned to the wrong attempt.

## Implemented changes

Four existing upload names now include run_attempt. The on-demand reader obtains earlier completed-attempt metadata and selects exact archives. Legacy unsuffixed names are accepted only for a never-rerun workflow; ambiguous earlier archives remain unknown. Promotion receipt naming, contents, retention and gates are unchanged.

## Verification method

Test earlier-success/later-failure recovery, mismatched metadata, ambiguous legacy names and exact upload declarations. Run a real full Bolted Flange twice within the same workflow run and inspect both sets of archives.

## Verification results

Run 48514803680 attempts 1 and 2 each passed 138 CI tests and full Bolted Flange. Both exact-attempt archive sets coexist: attempt 1 performance/verification 16388385552/16389100187; attempt 2 16388242044/16387264397. Permanent DEV and independent qualification passed; independent artifact 16388401078 carries the new suffix.

## Deviations and limitations

Initial CI failed one workflow test before CAD because a lookup indexed name on an unnamed step. The test was corrected to use get; no producer or CAD behavior changed. The actual rerun exercised success/success. Success/failure recovery was tested only with fixtures.

## Conclusion and acceptance

Accepted via [#364](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/364) at DEV `9aa995ae97f5f7e4a5004f8ec970227bf21e57d7`. Exact archive coexistence was demonstrated; do not infer a live failed-rerun recovery.

## Remaining work

Preserve exact attempt identity in future history work. Durable retention and automatic refresh remain separate.

## Evidence

Initial [48514453426](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48514453426), exact head `dd42adc100aa6462987bb23e27c16fbe5393b8cc` [48514803680](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48514803680). Permanent [48515244786](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48515244786), [48515263218](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48515263218), [48515250595](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48515250595).

[Original record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2aeb608d5e2f4d129ad11cf245ea2f4eb14cf1af/docs/dhf/changes/0099-exact-attempt-evidence.md) preserves the complete historical evidence and original wording. Integration PRs and selected CI metadata were checked; detailed timings and historical test counts are taken from the retained reports and [issue #348](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/348). No historical tests were rerun.

## Original acceptance contract

The original scope and acceptance expectations follow. They are retained as the historical contract, not as open implementation work.

### Scope

Suffix the existing performance, PR verification and independent qualification artifact names with github.run_attempt. Preserve artifact contents, retention policy, all publication/promotion receipts and workflow gates. Extend the existing on-demand history reader to retrieve metadata for earlier completed attempts, require exact run/attempt identity and collect their exact archives. Legacy unsuffixed names are allowed only for a run that has never been rerun; an ambiguous prior legacy artifact remains unknown. No workflow job, scheduling change, storage service, CAD check or verification selection change.

### Checkpoints and acceptance

1. Review the existing CI workflow producers, history reader and existing workflow tests; verify promotion receipts use their separate exact-attempt names and remain unchanged.
2. Update the four existing artifact upload declarations (two performance, one PR verification, one independent qualification) and existing tests. No other orchestration changes.
3. Recover earlier completed attempts via their own metadata and exact artifact names. Test same-run failed attempt 2 with successful full attempt 1; retain both in latest-attempt and successful-full results. Reject mismatching prior attempt metadata and ambiguous legacy artifacts. Keep missing evidence visible and do not infer success.
4. Qualify CI module tests and full Bolted Flange; inspect actual candidate artifact names and permanent independent artifact names. No claim of live rerun recovery unless an actual rerun is exercised. Merge via /merge; verify permanent gates and cleanup.
5. Update existing manual and CI overview. Authenticated on-demand retrieval, automatic refresh and durable long-term history remain separate.
