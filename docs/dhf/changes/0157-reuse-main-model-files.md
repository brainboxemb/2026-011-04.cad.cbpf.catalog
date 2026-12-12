# Change 0157 — Reuse unchanged MAIN model files after promotion

| Field | Value |
| --- | --- |
| Status | Draft |
| Author | ChatGPT, at maintainer request |
| Decision | Avoid the ordinary MAIN CAD build when complete prior output remains valid |
| Issue | #259 — avoid redundant CI |
| Infrastructure | i005 |
| Base revision | `b38c9e27e29c5c5a5dbf2ad1c768e72095c7e3a9` (Changes 0155–0156 candidate) |
| Dependencies | Changes 0152–0156; existing promotion receipt and generated build branch |

## Summary

A documentation-only promotion can leave every CAD input unchanged. The MAIN workflow can keep its existing model files if the full promotion evidence and the earlier completed MAIN build are both valid. It still runs all software tests and checks the actual SolidCraft image. Pages uses the new renderer and the original model source.

## Problem

The ordinary MAIN job rebuilds all 54 cases even when the previous MAIN output is complete and no CAD input changed. Change 0156 can check the previous plans and files. Before using that result, CI must bind it to the generated Git tree, retain the new promotion evidence and check that neither source nor output moved.

## Behaviour

| Current | Intended |
| --- | --- |
| A valid promotion receipt selects the ordinary baseline CAD build. | Keep that baseline unless every existing-output check also passes. |
| MAIN replaces its complete generated scope. | When reusing existing output, leave the entire scope unchanged. |
| The new MAIN source is recorded in a freshly built public plan. | Keep the actual earlier model source and record the new source in the CI decision. |
| The full proof accompanies a new baseline build. | With no new build, retain the full proof with the new CI decision as an Actions artifact. |
| Pages follows successful ordinary CI. | Unchanged; Pages accepts the verified ancestral model source. |

## Requirements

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

## Out of scope

Skipping the DEV-to-MAIN PR baseline, skipping software tests, generalizing the documentation allowlist, changing toolchain pins, adopting another CI framework and activating TEST publication.

## Verification

| Check | Covers | Method | Expected result |
| --- | --- | --- | --- |
| Published Git snapshot | R2, R3 | Use a real local bare remote with generated MAIN and sibling scopes. Inspect the exact committed scope and compare source histories. | Valid matching scope passes. Links, invalid modes, missing files, changed inputs and unknown history refuse reuse. Temporary checkout is removed. |
| Runtime and full proof | R1, R4 | Mock only image retrieval and external GitHub artifact transport. Compare complete recorded image identities and exact promotion receipt. | All three image identities must agree. Changed or missing identity refuses reuse. |
| CI selection | R5, R8 | Exercise the existing CI entrypoint with valid and invalid reuse results and a failed software test. | Only valid MAIN reuse runs tests without CAD. Other paths retain their existing selection, except a proven changed image requires full verification. Failed tests do not complete reuse. |
| No-op publication | R6, R7 | Use the real publisher and local Git remote. Change MAIN source, MAIN output or only a sibling scope between selection and publication. | Valid reuse changes no generated refs; MAIN movement rejects; sibling-only movement is allowed. Missing or altered proof rejects. |
| Workflow evidence | R8 | Inspect the existing workflow in its tests and retain the new decision and proof. | No new job or publication route. Pages starts only after successful publication check. |

## Rollout

1. Reserve this change and keep the existing CI and build test selection.
2. Implement the read-only generated tree check and the MAIN reuse decision.
3. Exercise the current runner and publisher with local Git and simulated CAD evidence.
4. Review the complete candidate with Changes 0155–0156. Integrate DEV through the normal merge policy only after the selected tests and Pages checks pass.
5. The first later authorized MAIN promotion that changes shared code must still build CAD. Test a subsequent report-only promotion before claiming a live time saving.

## Risks and rollback

A mutable image tag, missing archive, changed source or changed MAIN tree prevents reuse. If a race occurs after selection, fail the workflow rather than dispatch Pages with stale evidence. A subsequent run can use the current evidence or the ordinary build. The generated branch is never written by the no-op path. Revert through the normal merge process.

## Open questions

- [ ] Measure the real MAIN workflow time with valid reuse after the required first full publication.
- [ ] Decide separately how to reuse the ordinary promotion PR build.
- [ ] Review immutable image pinning as a separate toolchain policy; the reuse check compares the actual pulled image without changing the configured pin.

## Evidence

Initial candidate `0769507022ba6f87fd1bb9cca887cc18bcdd7dad`: [CI 48975890446](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48975890446), 322 build tests (8.263 s) and 161 CI tests (2.199 s) passed, zero CAD selected. The local Git test checks actual committed artifact bytes and concurrent sibling changes; the CI test checks actual source history and full proof with simulated image acquisition. Follow-up `e0b97d1f35a88a5a9212a736143423950927ff67`: [CI 48976104455](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48976104455) passed 322 build and 161 CI tests. Ineligible source or absent legacy metadata now rejects before reading model files. A proven runtime change requires fresh full verification in the final candidate. No live MAIN skip has been performed. The current published MAIN scope has 51 public variants and 54 executed cases; it predates the completed-plan file. The generated tree contains approximately 105 MB in MAIN and 323 MB across all scopes. Existing MAIN image acquisition took 7.85 s in its recorded host report. These are historical observations, not a measured reuse saving.
