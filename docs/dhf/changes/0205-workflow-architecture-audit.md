# Change 0205 — Align workflows with the catalog architecture

| Field | Value |
| --- | --- |
| Status | Accepted on DEV, MAIN and EXP |
| Author | ChatGPT, at maintainer request |
| Decision | Correct checkout overhead, restore thin workflows and current documentation |
| Issue | [#538](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/538) |
| Base revision | `d032c3fac1230e75e4e63586760d1674939348af` |
| Dependencies | Changes 0195–0198 (independent Pages); #479 / Change 0172 (historical exact-history diagnostic) |

## Objective

Reduce unnecessary Git retrieval and separate workflow orchestration from verification and publication policy.

## Previous situation and problem

The TEST renderer fetched all refs despite needing only one exact review revision. The all-refs fetch took 26.85 s. It also downloaded old CAD even if current preview output was available. Some CI and release decisions were implemented in shell scripts.

## Implemented changes

All ten DEV/MAIN workflow files now use explicit shallow, no-tag checkouts. CI and Pages recover only required source ancestry. TEST checks current CAD evidence before retrieving fallback output. Existing Python modules handle release and evidence policy; YAML retains orchestration and permissions. EXP was adapted separately under Change 0206.

## Verification method

Audit workflow checkouts and responsibilities, use real Git fixtures to verify dates, ancestry and missing-history refusal, and test successful and deliberately failed Bolted Flange reviews. Compare published CAD and permanent website trees before and after the failure. Run the required permanent gates.

## Verification results

Successful TEST source fetch plus required ancestry took 1.39 s, compared with 26.85 s previously. Both fallback downloads were skipped. The failed-generation trial retained the preceding CAD preview, marked it stale, identified its original source and left permanent website trees unchanged. DEV, MAIN and EXP gates passed.

## Deviations and limitations

The deliberate failure was removed before integration. Other fallback permutations have software-test coverage rather than separate live trials. Different runners and revisions prevent a controlled whole-workflow speedup claim. The trusted MAIN publication command still took 58.61 s.

## Conclusion and acceptance

Accepted on DEV and MAIN via #539 and #541; EXP separately via #540 and #542. The local retrieval objective was demonstrated, but the overall CI performance goals were not achieved.

## Remaining work

Address the trusted publisher separately in Changes 0207 and 0208. Review broad model impact selection under #10 independently of checkout speed.

## Evidence

Original all-refs run [50003400795](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50003400795); successful TEST [50010601637](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50010601637); failed-generation trial [50113552836](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50113552836); trusted stale-preview publication [50113852189](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50113852189). Unchanged CAD subtree `590da893ff29e19e25e6c24c61c9ef4df189d907`. The [i006 final review](../history/reviews/i006-workflow-architecture.md) records accepted revisions, all permanent run IDs and scope isolation.

[Original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/1c9533dbff5f8bdc0cb7a7a1b399a62d08af173e/docs/dhf/changes/0205-workflow-architecture-audit.md) preserves the complete historical evidence and chronology. No historical tests were rerun.

## Original acceptance contract

### Requirements and verification

| ID | Requirement | Independent check |
| --- | --- | --- |
| R1 | Every Pages producer must start from the exact event SHA, not a moving branch. Its source checkout must use depth 1 and no tags. | Parse workflow YAML in module tests; inspect actual Git fetch commands in a live candidate. |
| R2 | Model last-modified timestamps and required source ancestry must remain identical to full source-history results. | Real Git fixtures with historical source, unrelated branches and a shallow renderer. Compare dates and trees; reject incomplete history; ensure unrelated refs are not fetched. |
| R3 | Current preview generation must not read old CAD output. Failed public generation must retain existing fallback priority and actual provenance. | Test successful generation, verification failure with valid preview, failed generation, internal-only failure and invalid evidence; inspect live successful and failed reviews. |
| R4 | Document each current workflow and job with trigger, inputs, outputs, module ownership, checkout and permissions. | Compare the inventory against actual MAIN, DEV and EXP sources; check architecture and CI manual agree with active routes. |
| R5 | YAML must contain orchestration and module invocations only. Move identity, ancestry, result handling and other executable policy into the appropriate existing modules. | Read changed YAML and run behavior/refusal tests; retain actual security and promotion gates. |
| R6 | Preserve independent renderers, trusted MAIN publication, exact evidence, and separate model verification. | Existing module tests, exact-head candidate, ordinary and independent DEV gates, MAIN promotion and live scope isolation. |


### Out of scope

CAD geometry, toolchain pins, new publication architecture, and bypassing accepted checks. Do not mix this change into MFT review #537. No merge of EXP into DEV.


### Risks and rollback

A shallow checkout alone makes Git path history incomplete. Fail before publishing if the required source ancestry cannot be restored. Keep read-only rendering separate from the trusted writer and retain all source identity checks. Revert via normal merge policy if any output or gate changes. The CI module watches ci.yml with full impact, so permanent verification must still run; the first PR can test just CI and Pages without unrelated CAD models.
