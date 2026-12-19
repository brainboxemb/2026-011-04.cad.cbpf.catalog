# Change 0096 — Direct RPC reporting scope

| Field | Value |
| --- | --- |
| Status | Accepted on DEV; report interpretation corrected |
| Issue | [#348 — Verification reporting](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/348) |

## Objective

State accurately which SolidCraft operation timings the existing report measures.

## Previous situation and problem

The patterned receiver took 38.81 s in model generation. The report labeled its direct RPC table as the most expensive SolidCraft operations, although the collector covered only RPCs issued directly by catalog code. Individual commands inside engine.execute had no timings at the pinned CBPF revision.

## Implemented changes

Both report renderers now label direct RPC timings explicitly and explain that generation is measured only as the aggregate execute_model phase. All recorded timing rows and existing collectors remain unchanged.

## Verification method

Review the actual collector and call boundaries. Extend existing report fixtures to assert the explanatory wording and unchanged numeric rows; run build tests and one full Bolted Flange and inspect the report.

## Verification results

296 build tests and full Bolted Flange passed. Candidate CAD build and verification took 6.50 s; pipeline 17.00 s. Permanent independent Bolted Flange took 6.26 s CAD. Ordinary DEV, independent qualification and cleanup passed.

## Deviations and limitations

The correction adds no instrumentation. These timings do not establish a speedup or identify individual generation-command costs.

## Conclusion and acceptance

Accepted via [#361](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/361) at DEV `ff1278d70b4a169d5d624ff0a964bf5c4681bec9`. The report no longer misrepresents the measured scope.

## Remaining work

Generation-command attribution remains an upstream capability request (#818). Keep direct RPC and aggregate generation timings separate.

## Evidence

Patterned receiver [48509613977](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48509613977), candidate [48511584633](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48511584633), permanent [48511779119](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48511779119), [48511798380](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48511798380), [48511782968](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48511782968).

[Original record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2aeb608d5e2f4d129ad11cf245ea2f4eb14cf1af/docs/dhf/changes/0096-direct-rpc-report-scope.md) preserves the complete historical evidence and original wording. Integration PRs and selected CI metadata were checked; detailed timings and historical test counts are taken from the retained reports and [issue #348](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/348). No historical tests were rerun.

## Original acceptance contract

The original scope and acceptance expectations follow. They are retained as the historical contract, not as open implementation work.

### Scope

Correct both report renderers to label direct RPC measurements accurately and state that model generation is measured only as the aggregate execute_model phase, not in the direct RPC table. Extend existing unit fixtures. No new instrumentation, metrics schema, CAD command, test selection policy, geometry, tolerance or publication change. Actual generation attribution and speedups remain open.

### Acceptance and checkpoints

1. Confirm actual collector and call boundaries in performance.py, snapshot_batch.py and snapshot.py at the accepted revision; retain all numeric evidence.
2. Update the two existing renderers and existing fixtures. Assert explicit exclusion of individual model-generation commands and unchanged timing rows. Test failure and partial report behavior through existing suite.
3. Full build module tests and full Bolted Flange run; inspect actual summary and per-variant report for corrected scope and preserved numbers. Review exact head CI; integrate via /merge; verify permanent CI, qualification and cleanup.
4. No claim of performance improvement from a label correction.
