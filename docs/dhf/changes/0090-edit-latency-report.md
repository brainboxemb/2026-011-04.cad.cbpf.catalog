# Change 0090 — Individual parameter-change latency

| Field | Value |
| --- | --- |
| Status | Accepted on DEV; diagnostic timing added |
| Issue | [#348 — Verification reporting](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/348) |

## Objective

Expose elapsed time for each existing parameter-change command so the engineer can identify expensive edits.

## Previous situation and problem

A Simple MFT full run spent 32.04 s across four parameter changes. The aggregate did not identify which edit was expensive. Guide-length changes reported 95 recomputed features; thickness changes reported zero despite verified geometry changes.

## Implemented changes

Both declared and model-specific edit paths record one elapsed value for each returned command. The report identifies the requested values and engine-reported counts without adding another RPC, edit, save or reopen. It excludes configuration transitions and duplicate shared records, preserves aggregate timing and distinguishes zero calls from unknown historical duration.

## Verification method

Extend report and edit fixtures for multi-parameter requests, shared evidence, zero and unknown values, transitions and original failures. Run the same full Simple MFT case with four edits, six interference observations and unchanged reference requirements.

## Verification results

| Parameter request | Measured latency | Reported recomputed features |
| --- | ---: | ---: |
| Guide length 820 mm | 5.70 s | 95 |
| Guide length 800 mm | 5.18 s | 95 |
| Worktop thickness 20 mm | 6.69 s | 0 |
| Worktop thickness 18 mm | 6.20 s | 0 |
| Total | 23.77 s | — |

The four durations match the aggregate. Geometry checks confirmed the worktop changes. Candidate full Simple MFT and 296 build tests passed; recorded model CAD time was 66.38 s and pipeline 78.41 s. Permanent DEV gates passed.

## Deviations and limitations

Engine feature counters are not proof of actual recomputation. The earlier 32.04 s and later 23.77 s samples used different runner/selection conditions. No controlled speedup follows. Reporting itself does not optimize the edits.

## Conclusion and acceptance

Accepted via [#355](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/355) at DEV `ed60b062b0fb7203f054b9a33637103a78a02291`. Individual edit latency is now visible without changing the verification contract.

## Remaining work

Use the individual durations to investigate actual bottlenecks. Upstream CBPF #494 tracks the zero-counter behavior.

## Evidence

Earlier [48503277951](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48503277951), final [48504518023](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48504518023); permanent [48505068888](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48505068888), [48505084761](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48505084761), [48505073463](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48505073463).

[Original record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2aeb608d5e2f4d129ad11cf245ea2f4eb14cf1af/docs/dhf/changes/0090-edit-latency-report.md) preserves the complete historical evidence and original wording. Integration PRs and selected CI metadata were checked; detailed timings and historical test counts are taken from the retained reports and [issue #348](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/348). No historical tests were rerun.

## Original acceptance contract

The original scope and acceptance expectations follow. They are retained as the historical contract, not as open implementation work.

### Problem and objective

Full Simple MFT assembly run 48503277951 spent 32.04 s in four
parameter-change calls, but the aggregate does not identify which edit
is expensive. Its guide-length edits report 95 recomputed features
each, while thickness edits report zero despite changed geometry.
Expose actual individual command latency and reported counters, without
interpreting the counters as proof of physical recomputation.

### Design

Add one measured elapsed value to each returned parameter-change
transaction in the existing declared sequence and model-specific
probe evidence. Use the same command call, no extra query, edit, save,
reopen or timing gate. Render the values in the existing per-build
Markdown report; identify the test/sequence and actual requested values,
avoid double-counting shared edit records, and show unavailable historical
timing as unknown. Report zero recorded parameter-change calls as zero
when the timing profile exists, not as missing. Configuration transitions
are not parameter-change calls. Do not infer failed or unexecuted checks
from the absence of a duration. Keep the existing aggregate timing.

### Acceptance

- Tests cover declared and model-specific edits, multi-parameter requests,
  shared evidence, configuration transitions, zero counts, and old
  evidence without individual timing. Preserve original failures.
- Existing build tests and one actual full Simple MFT assembly case.
  Inspect individual durations and reported counters against aggregate
  timing; same four edits, six interference observations, original
  profile/reference evidence and acceptance criteria.
- Report actual costs, not a performance improvement unless supported by
  a controlled measurement. No publication or promotion change.
