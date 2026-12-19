# Change 0100 — Authenticated history CLI diagnostic

| Field | Value |
| --- | --- |
| Status | Research completed; diagnostic PR closed without integration |
| Issue | [#348 — Verification reporting](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/348) |

## Objective

Demonstrate authenticated end-to-end use of the existing read-only history command against an exact accepted DEV revision.

## Previous situation and problem

The history collector and exact-attempt archive naming had been tested, but the live authenticated retrieval path had not been demonstrated.

## Implemented changes

A temporary research job used a clean full checkout of the exact accepted DEV revision and GitHub read permissions. The existing report command scanned 30 completed workflow records and retained its output. The normal PR verification job was left unchanged in the corrected candidate.

## Verification method

Run the authenticated CLI, inspect report coverage, verify exact independent evidence for a known variant and retain the output and digest. Record elapsed command-to-inspection time, missing artifacts and unresolved plans. Do not select CAD or publish.

## Verification results

The corrected diagnostic recovered 58 variant results and displayed 52 variants. Twenty-nine had full evidence and 23 had none identifiable in the bounded window. The scan took approximately 39.5 s (09:35:15.856 to 09:35:55.311 UTC). Bolted Flange independent proof was identified at run 48515263218 attempt 1, exact DEV, 6.10 s CAD. Thirteen missing-artifact or unresolved-plan notes remained visible.

## Deviations and limitations

Initial diagnostic CI failed workflow-boundary checks because the normal PR job was given full checkout and additional permissions. Isolation into the research job fixed this. The report does not display all retrieved attempts, so it cannot prove individual recovery of both rerun attempts. The bounded scan is not an exhaustive history.

## Conclusion and acceptance

Research succeeded and [#365](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/365) was closed without merging its temporary workflow. Authenticated on-demand retrieval is demonstrated. No production code, CAD, promotion or publication change was integrated.

## Remaining work

Keep the history scan off the normal PR path. Change 0105 investigates retrieval latency; durable storage and automatic refresh remain open.

## Evidence

Accepted DEV `9aa995ae97f5f7e4a5004f8ec970227bf21e57d7`. Initial [48515496844](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48515496844), corrected `4d0033ccba97b72b818284e6e85c66cc0bad61f0`: [48516013115](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48516013115). Artifact 16390585169; digest sha256:4937250a27aa63dbd6513af9c04ad0fcd9e0fd64dd4533533a1f674139a6d6ed.

[Original record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2aeb608d5e2f4d129ad11cf245ea2f4eb14cf1af/docs/dhf/changes/0100-history-cli-diagnostic.md) preserves the complete historical evidence and original wording. Integration PRs and selected CI metadata were checked; detailed timings and historical test counts are taken from the retained reports and [issue #348](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/348). No historical tests were rerun.

## Original acceptance contract

The original scope and acceptance expectations follow. They are retained as the historical contract, not as open implementation work.

### Objective and boundary

Exercise the existing accepted history CLI on a full checkout of exact DEV revision 9aa995ae97f5f7e4a5004f8ec970227bf21e57d7, using GitHub Actions read permissions only. No CAD builds, model activation, permanent CI changes or publication.
