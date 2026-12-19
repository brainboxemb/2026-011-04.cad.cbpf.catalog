# Change 0112 — Exact merge dispatch and stable Pages restoration

| Field | Value |
| --- | --- |
| Status | Accepted on DEV and MAIN; subsequent active dispatcher verified in 0115 |

## Objective

Bind post-merge CI to the actual merged source revision and restore trusted stable publication without weakening qualification.

## Previous situation and problem

A ref-only dispatch after #376 could select stale source. The active MAIN renderer still used the earlier incompatible architecture. DEV publication was restored, but the normal stable promotion and website route were frozen.

## Implemented changes

The merge policy passes the actual merge-result SHA after bounded ref propagation. Ordinary permanent CI rejects requested, event, checkout and advertised-source mismatches; independent qualification uses the same exact source. The stable assembler and normal MAIN build publication were re-enabled through the existing promotion gate. DEV automatic Pages and rolling TEST stayed frozen until separate activation.

## Verification method

Test propagation, missing or stale input refusal, source checkout and qualification scheduling. Run all five modules and 52 full catalog cases, plus read-only Pages against immutable generated input. Verify the actual permanent source, promotion and stable publication.

## Verification results

Initial CI passed CI and merge-policy suites (141 and 21 tests) but stopped at an obsolete Pages freeze assertion. The read-only Pages run succeeded. After correcting that assertion, final candidate [48538804288](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48538804288) passed 52 full cases (338.96 s pipeline). Permanent DEV checks passed. MAIN ordinary CI and stable Pages passed after #385.

## Deviations and limitations

The failure was a stale test expectation, not a CAD failure. The first promotion installed the corrected default-branch dispatcher; its actual next-merge behavior was demonstrated in 0115. No controlled performance improvement was measured.

## Conclusion and acceptance

Accepted via [#380](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/380) at DEV `6187830da642ed6c44842d65dfe490dba298cf17` and MAIN [#385](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/385) at `7f2d8b38974e02d6f182c2e23d7dfa99ac52d80f`. Exact dispatch and trusted stable publication are implemented.

## Remaining work

See 0115 for live automatic dispatch; rolling TEST authorization remained separate.

## Evidence

Initial [48538566573](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48538566573), Pages [48538566908](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48538566908). Final head `2d54308291b47347bdab3e624665412dc95c51fd`, [48538804288](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48538804288). MAIN [48550740400](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48550740400), Pages [48551318826](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48551318826), generated website `ffa10e8c8e8f3db909ba612d7dbcfc0303e1038c`. Issues #378 and #178.

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/cdea29ec70d18299150b60c861fcc1f4834fef63/docs/dhf/changes/0112-exact-dispatch-stable-pages.md) preserves the complete initial requirements, verification plan, detailed chronology and evidence. Selected integration PRs and workflow metadata were checked; historical detailed results are retained from their reports. No historical tests were rerun.

## Original acceptance contract

The original scope, requirements and verification expectations below are historical acceptance conditions, not current work instructions. Where a successor superseded a condition, the conclusion above identifies that decision.

### Objective and scope

Eliminate the stale ordinary CI dispatch seen after #376. Bind the successful merge API result SHA to the ordinary CI workflow input and wait for the base ref to advertise that revision before dispatch. Ordinary permanent build must reject a requested/event/checked-out/current remote SHA mismatch before selection or publication. Schedule independent qualification from the same requested SHA, not a stale event SHA. Keep the existing immutable qualification and publication checks. Do not repair by modifying history metadata or bypassing the merge policy.

Enable the already-reviewed i004 stable Pages assembler on MAIN and normal stable build publication only after the qualified inventory is restored. Remove only the temporary stable-promotion refusal; retain exact full proof or the existing exact independent receipt reuse and normal full fallback. The first promotion uses the existing MAIN dispatcher, so the new permanent-source guard is required. Enable the read-only Pages PR check against exact durable source plans. Keep DEV automatic Pages dispatch frozen until MAIN actually has the new assembler; restore it in a subsequent bounded change. Keep rolling TEST authorization frozen, no direct MAIN writes or changes to CAD source, verification limits, pins, scope exclusions, or historical generated outputs.

### Checkpoints

1. Use existing module tests to cover merge-ref propagation, explicit source input, missing/stale ref rejection, exact ordinary source check and qualification routing. Verify normal push/manual dispatch remains supported and rejected dispatch does not write.
2. Select all five modules and full catalog on candidate branch (33 owners, 52 cases); verify exact candidate and read-only Pages check. Inspect Change 0111 permanent build and independent qualification at its actual SHA.
3. Governed DEV merge after candidate passes; exact permanent full/impacted qualification and complete generated DEV plan, excluding three private cases. No automatic legacy Pages dispatch.
4. Only after valid DEV gates, use normal DEV-to-MAIN promotion PR with complete exact qualification and ordinary build checks. Check promotion and new MAIN publication/Pages actual sources, generated 49 public variants per lane and site provenance. Verify the active default-branch merge dispatcher before closing #378.
5. Restore DEV automatic Pages dispatch after MAIN is ready; document results and close #178 only after verified website publication. Do not claim completion based on green run metadata alone.
