# Change 0106 — Bounded history retrieval

| Field | Value |
| --- | --- |
| Status | Accepted on DEV |
| Issue | [#348 — Verification reporting](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/348) |

## Objective

Adopt the bounded concurrency measured in Change 0105 without changing the history report's evidence or normal CI.

## Previous situation and problem

The existing on-demand report downloaded separate workflow records sequentially. The controlled diagnostic demonstrated that independent retrieval could be faster with identical ordered results and missing-evidence notes.

## Implemented changes

The accepted branch transfers the two measured retrieval and test source blobs. At most four workflow records are retrieved concurrently, with attempts sequential within each record and private download folders. Results and notes remain in original order. Normal workflow files remain unchanged; the diagnostic job is excluded.

## Verification method

Run the complete CI suite with sequential/concurrent equivalence fixtures, failed and missing archives and exact rerun recovery. Check that normal workflow files are unchanged and that no CAD selection, persistent store or automatic scan is introduced. Verify permanent gates.

## Verification results

Exact candidate [48524604527](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48524604527) passed 139 CI tests with corrected test-only selection. Ordinary DEV, independent qualification and branch cleanup passed. The performance evidence comes from Change 0105's controlled comparison: mean 42.384 to 11.328 s with identical 48 results and 13 notes.

## Deviations and limitations

The accepted delivery does not repeat the successful benchmark merely to correct the diagnostic's unrelated selection error. It establishes no CAD or whole-workflow speedup. The bounded history report remains non-exhaustive.

## Conclusion and acceptance

Accepted via [#371](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/371) at DEV `52c24755d434f4cda344d34ffb70b1d8664f9c66`. The measured retrieval code is integrated without the research workflow.

## Remaining work

Retain the four-worker bound and exact attempt validation. Durable retention and automatic refresh off the normal PR path remain open.

## Evidence

Candidate `92d18fd1a70610f99b50cedf29ef086db8be972e`: [48524604527](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48524604527). Permanent [48524761661](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48524761661), [48524783195](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48524783195), [48524766292](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48524766292). See [Change 0105](0105-history-retrieval-diagnostic.md) for controlled measurements.

[Original record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2aeb608d5e2f4d129ad11cf245ea2f4eb14cf1af/docs/dhf/changes/0106-bounded-history-retrieval.md) preserves the complete historical evidence and original wording. Integration PRs and selected CI metadata were checked; detailed timings and historical test counts are taken from the retained reports and [issue #348](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/348). No historical tests were rerun.

## Original acceptance contract

The original scope and acceptance expectations follow. They are retained as the historical contract, not as open implementation work.

### Acceptance

1. Copy the exact measured retrieval and test sources from diagnostic
   672d6ff3048a3ce15ab1f57ed670b922f9126ce7 into a DEV-based acceptance branch.
2. Run the entire existing CI module test suite, including sequential versus
   concurrent retrieval with missing and failed artifacts and existing rerun
   recovery. No CAD build selected because model geometry and build policy
   are unchanged.
3. Check that the normal workflow files are byte-identical to DEV; no research
   job or script, no persistent history store, no automatic refresh, no
   publication and no change to the PR critical path.
4. Integrate with /merge after exact candidate passes, then check permanent
   CI, qualification and cleanup. Keep the bounded report's history limits
   and all missing-evidence notes. Do not equate retrieval speedup with CAD
   performance.
