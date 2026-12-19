# Change 0157 — Reuse unchanged MAIN model files after promotion

| Field | Value |
| --- | --- |
| Status | Integrated on DEV and MAIN; live saving not established in original delivery |
| Author | ChatGPT, at maintainer request |
| Decision | Avoid the ordinary MAIN CAD build when complete prior output remains valid |
| Issue | #259 — avoid redundant CI |
| Infrastructure | i005 |
| Base revision | `b38c9e27e29c5c5a5dbf2ad1c768e72095c7e3a9` (Changes 0155–0156 candidate) |
| Dependencies | Changes 0152–0156; existing promotion receipt and generated build branch |

## Objective

Avoid repeating the ordinary post-merge MAIN CAD build when the existing complete public output and the accepted independent promotion proof both remain valid.

## Previous situation and problem

The ordinary MAIN job rebuilt all 54 cases even when CAD inputs were unchanged. Earlier changes established restricted source comparison, retained full proof and validation of completed MAIN output. None alone justified skipping the build: the generated Git tree, actual runtime and current source also had to agree.

## Implemented changes

The ordinary MAIN path checks the exact merged promotion receipt and complete independent proof. It reads generated Git metadata before materializing a potentially reusable MAIN scope. It validates committed artifact bytes, the completed plan, the earlier model source and restricted source ancestry. It inspects the actual SolidCraft image without launching CAD and compares its identity with both proofs.

All software tests still run. Only a valid result skips the ordinary MAIN CAD build. The generated MAIN tree and original model source remain unchanged; the new decision and original qualification proof are retained separately in Actions. The workflow checks source and MAIN tree again after tests and before publication. A sibling-only generated update is allowed when MAIN remains identical. Missing evidence falls back to the existing baseline or full path; a known runtime change requires fresh full verification.

## Verification method

Use real Git remotes and artifact blobs with simulated complete CAD proof and mocked external runtime acquisition. Exercise invalid modes, missing files, changed source, image mismatch, failed software tests, concurrent sibling updates and stale MAIN. Check that valid reuse changes no generated refs and that Pages starts only after successful publication checks.

## Verification results

| Candidate | Software test result |
| --- | --- |
| Initial | 322 build tests (8.263 s) and 161 CI tests (2.199 s). |
| Follow-up | 322 build and 161 CI tests passed. |
| Final #449 | 322 build tests (7.297 s) and 162 CI tests (1.755 s); read-only Pages passed. |

No CAD owner was selected in the final candidate. Ordinary and independent permanent DEV workflows passed. MAIN promotion #450 later included the implementation as part of Changes 0150–0158.

## Deviations and limitations

The original delivery did not demonstrate a live eligible ordinary MAIN skip. The first promotion changed shared infrastructure and therefore still required CAD. The old published MAIN output predated the completed-plan file. Historical size observations (approximately 105 MB for MAIN and 323 MB for all generated scopes) and image acquisition time (7.85 s) are not measured reuse savings.

The implementation does not remove the promotion PR baseline. The maintainer subsequently deferred further MAIN optimization in favor of one-model automatic TEST publication. No controlled end-to-end speedup is established by this historical evidence.

## Conclusion and acceptance

Integrated on DEV in #449 and subsequently included in MAIN promotion #450. Local integration tests demonstrated the conditional no-op publication path and its refusal cases. Permanent DEV gates passed. The mechanism's live performance benefit remains separate from implementation acceptance.

## Remaining work

Measure an eligible live MAIN reuse against equivalent baseline work before claiming time savings. Keep further promotion-PR reuse deferred unless authorized. Preserve the actual earlier CAD source and full independent proof.

## Evidence

Initial `0769507022ba6f87fd1bb9cca887cc18bcdd7dad`: [48975890446](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48975890446). Follow-up `e0b97d1f35a88a5a9212a736143423950927ff67`: [48976104455](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48976104455). Final `cb920b1c5b5c89185fe181e7bdd5def4f5d7a833`: [48976281200](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48976281200), Pages [48976281198](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48976281198). [#449](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/449) merged `d023339f5948aa2104aa54a7da1cf0d13b706e0b`; permanent [48976418308](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48976418308) and [48976431922](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48976431922). MAIN inclusion [#450](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/450), merge `59ae63141ead422b84b43157ddbee24fda987111`. [Issue #259](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/259) records the historical decision to defer further optimization.

[Original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/0fa6017ca7b6de51a35ae99646df92735651ae68/docs/dhf/changes/0157-reuse-main-model-files.md) preserves the complete historical evidence, initial open questions and chronology. Selected PR and Actions metadata and issue #259 were checked during this retrospective. Detailed timings are retained from the historical reports; no historical tests were rerun. Later MAIN inclusion was checked through promotion #450 and Git ancestry; this does not establish every live reuse case.

## Original acceptance contract

The original requirements, verification methods, rollout and rollback controls follow. They describe the original contract, not current outstanding work.

### Requirements

| ID | Requirement |
| --- | --- |
| R1 | Consider reuse only in ordinary MAIN CI with a valid exact merged-promotion receipt and complete full proof. |
| R2 | Read the current generated branch revision and its MAIN tree from Git. Read the small metadata first and materialize only a potentially reusable MAIN scope in a temporary detached checkout. Reject nonregular tracked entries and files that differ from their Git blobs. |
| R3 | Validate the old complete MAIN output using Change 0156 and prove that only permitted report or ignored work-request files changed between its source and current MAIN. |
| R4 | Require the actual SolidCraft image identity to match both the completed MAIN build and the full promotion proof. Use the existing image acquisition and inspection function; do not launch the CAD engine for this check. |
| R5 | Run all software tests. Skip only the ordinary CAD build after R1–R4 succeed. Keep the existing baseline or full fallback when evidence is unavailable. If inspection proves that the current image differs from the accepted full proof, run fresh full verification. |
| R6 | After software tests, revalidate the full proof and exact source and generated MAIN tree. Retain the actual earlier model source, generated revision, plan digest and new promotion source separately. |
| R7 | At the publication step, check the exact MAIN source and current MAIN tree again. Refuse a missing or mismatched retained receipt. Do not write the generated branch on this path. Unrelated generated sibling changes may proceed if the MAIN tree is identical. |
| R8 | Keep the promotion PR, DEV, EXP, TEST, full fallback and Pages authorization unchanged. The stable workflow retains the proof alongside its decision artifact. |

### Out of scope

Skipping the DEV-to-MAIN PR baseline, skipping software tests, generalizing the documentation allowlist, changing toolchain pins, adopting another CI framework and activating TEST publication.

### Verification

| Check | Covers | Method | Expected result |
| --- | --- | --- | --- |
| Published Git snapshot | R2, R3 | Use a real local bare remote with generated MAIN and sibling scopes. Inspect the exact committed scope and compare source histories. | Valid matching scope passes. Links, invalid modes, missing files, changed inputs and unknown history refuse reuse. Temporary checkout is removed. |
| Runtime and full proof | R1, R4 | Mock only image retrieval and external GitHub artifact transport. Compare complete recorded image identities and exact promotion receipt. | All three image identities must agree. Changed or missing identity refuses reuse. |
| CI selection | R5, R8 | Exercise the existing CI entrypoint with valid and invalid reuse results and a failed software test. | Only valid MAIN reuse runs tests without CAD. Other paths retain their existing selection, except a proven changed image requires full verification. Failed tests do not complete reuse. |
| No-op publication | R6, R7 | Use the real publisher and local Git remote. Change MAIN source, MAIN output or only a sibling scope between selection and publication. | Valid reuse changes no generated refs; MAIN movement rejects; sibling-only movement is allowed. Missing or altered proof rejects. |
| Workflow evidence | R8 | Inspect the existing workflow in its tests and retain the new decision and proof. | No new job or publication route. Pages starts only after successful publication check. |

### Rollout

1. Reserve this change and keep the existing CI and build test selection.
2. Implement the read-only generated tree check and the MAIN reuse decision.
3. Exercise the current runner and publisher with local Git and simulated CAD evidence.
4. Review the complete candidate with Changes 0155–0156. Integrate DEV through the normal merge policy only after the selected tests and Pages checks pass.
5. The first later authorized MAIN promotion that changes shared code must still build CAD. Test a subsequent report-only promotion before claiming a live time saving.

### Risks and rollback

A mutable image tag, missing archive, changed source or changed MAIN tree prevents reuse. If a race occurs after selection, fail the workflow rather than dispatch Pages with stale evidence. A subsequent run can use the current evidence or the ordinary build. The generated branch is never written by the no-op path. Revert through the normal merge process.
