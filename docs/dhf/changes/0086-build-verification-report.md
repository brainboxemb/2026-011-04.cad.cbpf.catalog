# Change 0086 — Build verification report

| Field | Value |
| --- | --- |
| Status | Accepted on DEV |
| Issue | [#348 — Verification reporting](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/348) |

## Objective

Produce a readable verification report for each resolved CAD build, including failed and interrupted builds.

## Previous situation and problem

Existing files held independent expectations, geometry observations, parameter checks and timings separately. A green build or an aggregate time did not tell an engineer which checks ran or which results were missing.

## Implemented changes

The existing host pipeline renders a current-attempt Markdown report at its completion boundary. It combines the resolved plan, expected and observed geometry, verification results, edits and reopens, individual phase and direct RPC timings. CI exposes it with the original evidence. Missing, unselected, unstarted and failed results are distinguished. The report does not change model checks or selection.

## Verification method

Exercise full, failed, partial, focused and no-contract fixtures. Check exact source and runtime identity, expectations and limits, individual results and inclusive timings. Run the existing build suite and one selected full Bolted Flange.

## Verification results

Seven focused report fixtures were added. Exact PR CI [48494150716](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48494150716) passed, and ordinary DEV, independent qualification and cleanup succeeded. The original record does not provide final software-test counts or model timings.

## Deviations and limitations

The per-build report covers one attempt only. It cannot establish the latest accepted full result across runs. No new CAD calls were required by reporting, but no controlled runtime improvement was measured.

## Conclusion and acceptance

Accepted via [#350](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/350) at DEV `bddb8eded5124690d947747c718ccddda1de5556`. The current-attempt report is implemented; cross-run evidence remains separate.

## Remaining work

See Change 0087 for on-demand history. Retain the distinction between absent evidence and a passed check.

## Evidence

Final candidate `1f387ee5ec1ca5d0eaf397f7c49d4951c8b7f5f9`: [48494150716](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48494150716). Permanent [48494319087](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48494319087), [48494340371](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48494340371) and [48494322448](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48494322448) (also recorded in Change 0087).

[Original record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2aeb608d5e2f4d129ad11cf245ea2f4eb14cf1af/docs/dhf/changes/0086-build-verification-report.md) preserves the complete historical evidence and original wording. Integration PRs and selected CI metadata were checked; detailed timings and historical test counts are taken from the retained reports and [issue #348](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/348). No historical tests were rerun.

## Original acceptance contract

The original scope and acceptance expectations follow. They are retained as the historical contract, not as open implementation work.

### Objective

Every resolved CAD build writes a readable report with selected model
variants, independent expectations, observed results, verification coverage,
and individual timing evidence. Include failed and interrupted builds.

### Implementation scope

Render existing build-plan, verification-scope, measured geometry,
parameter, model-check, STEP, joint, assembly and performance evidence.
Use the existing host pipeline completion boundary and CI summary/artifacts.
The report must not change any CAD call, selection, independent criterion,
or qualification decision. A missing result is not a pass. Report an
unselected or unstarted case accurately, and never describe a focused
or baseline run as full qualification. Preserve current publication freeze.

The durable latest-attempt/latest-accepted-full index across runs is the
next separate slice of #348; this change does not invent a persistent
source branch or claim historical evidence is current. Existing evidence
retention and promotion receipts remain authoritative.

### Acceptance

- Unit fixtures for successful full, failed/partial, focused and no-contract
  builds; distinguish absent evidence from a check that was not requested.
- Report source/CBPF/SolidCraft identity and exact run/attempt if available;
  show nominal expected/observed aggregate values and limits, individual
  evidence results and per-model inclusive phase/RPC costs.
- Write report locally after resolved build completion or failure, expose
  the same report in CI and retain it with evidence, without adding CAD calls.
- Exercise existing build tests and one actual selected full CAD model.
  Preserve all reference and acceptance criteria. Governed integration only.
