# Change 0105 — Bounded history retrieval diagnostic

| Field | Value |
| --- | --- |
| Status | Research completed; diagnostic PR closed without integration |
| Issue | [#348 — Verification reporting](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/348) |

## Objective

Determine whether bounded concurrent retrieval improves the on-demand history scan without changing its evidence.

## Previous situation and problem

Change 0100's authenticated scan of 30 records took approximately 39.5 s. Distinct workflow records can be downloaded independently, but attempts within a run must retain their exact order and identity.

## Implemented changes

The research extracts the existing per-run retrieval and compares one worker with at most four workers. Attempts within each run stay sequential and downloads use private temporary directories. Ordered results and notes are retained. The diagnostic adds no cache or persistent history.

## Verification method

Freeze one list of 30 completed workflows. On the same runner, measure sequential, concurrent, concurrent, sequential scans without changing artifacts or checks. Require identical ordered records and notes for all four scans. Test missing and failed download fixtures.

## Verification results

| Workers | Retrieval time (s) | Results | Notes |
| ---: | ---: | ---: | ---: |
| 1 | 42.619 | 48 | 13 |
| 4 | 11.450 | 48 | 13 |
| 4 | 11.206 | 48 | 13 |
| 1 | 42.148 | 48 | 13 |

All four ordered record and note collections were identical. Mean retrieval time fell from 42.384 to 11.328 s (73.3% lower). The same runner, fixed records and ABBA order make this a meaningful comparison of the measured retrieval operation.

## Deviations and limitations

The 13 unavailable-evidence notes remain; the optimization does not make missing results pass. The ordinary diagnostic CI failed before unit tests because verification: full was present in a test-only request. The independent research job passed. The measurement is not a CAD or whole-CI performance result.

## Conclusion and acceptance

Research [#370](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/370) completed and closed without merge. The measured implementation was subsequently accepted through Change 0106 after correcting the selection error.

## Remaining work

Adopt only the exact measured retrieval and test sources, not the research workflow. Keep automatic refresh and retention separate.

## Evidence

Head `672d6ff3048a3ce15ab1f57ed670b922f9126ce7`, [48523896573](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48523896573), research job 149073465470; ordinary job 149073465684. [Artifact 16391758705](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48523896573/artifacts/16391758705). Result digest `1e993293241f77db7d57047476cd03b349f33242e40413b40b1fd9aac3f91923`.

[Original record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2aeb608d5e2f4d129ad11cf245ea2f4eb14cf1af/docs/dhf/changes/0105-history-retrieval-diagnostic.md) preserves the complete historical evidence and original wording. Integration PRs and selected CI metadata were checked; detailed timings and historical test counts are taken from the retained reports and [issue #348](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/348). No historical tests were rerun.

## Original acceptance contract

The original scope and acceptance expectations follow. They are retained as the historical contract, not as open implementation work.

### Objective and boundary

Change 0100 measured a 39.5-second authenticated scan of 30 workflow records.
Investigate whether independent workflow records can be retrieved concurrently
without changing which artifacts, attempts, or evidence checks are used.
Keep each run's attempts sequential and its downloads in private temporary
directories. Use at most four workers and return results in original input
order. No CAD builds, permanent CI, publication or durable-history design changes.

### Checkpoints and acceptance

1. Extract the existing per-run retrieval without changing identity checks,
   artifact selection, validation or unavailable-evidence notes.
2. Test sequential and four-worker retrieval on the same fixtures, including
   missing and failed downloads. Require identical ordered records and notes.
3. On a read-only research job, freeze one list of 30 completed workflow
   records; measure sequential / parallel / parallel / sequential retrieval
   on that same runner, using the same evidence and no added cache. Require
   identical records and notes for all four scans. Record run IDs, attempt
   numbers, timings and result digest, including failures.
4. Close the diagnostic without merging. Consider a separate acceptance
   change only if measured improvement and equivalent evidence are demonstrated.
