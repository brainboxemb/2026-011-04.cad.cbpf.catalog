# Change 0127 — V1 detailed panel integration

| Field | Value |
| --- | --- |
| Status | Accepted on DEV (historical scope) |

## Objective

Offer the real purchased-panel Detailed representation alongside existing V1 Basic.

## Previous situation and problem

Basic envelope conceals connectors and rear details and uses fictitious envelope material; a real variant needs independent assembly evidence.

## Implemented changes

Shared V1 cabinet declaration between real Basic/Detailed entrypoints. Reused Detailed panel component unchanged, keeping five linked placements, cabinet geometry, front datum, root dimensions and stored review view. Added explicit independent multi-body states.

## Verification method

Verified Basic and Detailed with 24 edits each and five selected reopens per variant. Detailed 23 placements/58 bodies derived from independent panel body values, not candidate observations; checked nominal rear gaps and complete interference.

## Verification results

Candidate 48 edits passed in 72.73 s CAD / 88.07 s pipeline; permanent full 117.25 / 129.02 s. Nominal rear gaps data/power/housing-pins 61.73/65/57.5 mm. Inspected Detailed PNG `abc4354475f5bbf02e76a4c9a64e1c4971836f4c` in build `b0103e1833f574e97583c48055df8491a8604425`.

## Deviations and limitations

No Detailed production STEP or mating-hardware fit evidence. Assembled images identical because glazing conceals panels. Initial variant gallery/alias omitted and fixed later. Explicit YAML 3697 lines, simplified in 0128. Different runner observations are not controlled comparison.

## Conclusion and acceptance

Accepted via [#399](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/399) at `8719ec4b8087403c61d6ff29e0395a74308493c1`. Basic ID and original reference retained.

## Remaining work

Compact equivalent verification in 0128; repair variant metadata and add V2 in 0129. Electrical/fastening design remains open.

## Evidence

Historical runs: [48589610446](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48589610446), [48590325791](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48590325791), [48590350447](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48590350447), [48590331204](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48590331204).

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/9b6d3c98bb052432e6e514c005df94b200d8642d/docs/dhf/changes/0127-v1-detailed-panel-integration.md) preserves the complete original decisions, requirements, measurements and evidence. Results above are drawn from that record. No historical tests were rerun.

## Original acceptance contract

The following original scope and requirements are retained as historical conditions, not new implementation instructions.

Issue #39, follow-up to 0126 / #398. Exact DEV `aba7cfb203a07ae044baf0312593e725e1d3f80f`, CBPF S128 `18dfc7c33ce0191dc572619cb4c41fbc374efb17`, SolidCraft 0.57.0. Predecessor ordinary and independent permanent gates passed.

### Objective and limits

Add a real Detailed representation of the existing V1 cabinet alongside the original Basic variant. Both use the same cabinet class, group placement, root dimensions and stored review view. Reuse the purchased Hub75Panel Detailed component as-is; do not assign the fictitious Basic envelope material to detailed bodies. Keep the 160 mm grid, alternating orientation, front datum, all wood/retainer/bracket geometry and original Basic STEP reference. No new owner, CAD API, CI mechanism, panel geometry, wiring or fastening design. Move the reusable final assembly declaration out of the selected entrypoint so both real variant entrypoints can select it via ordinary imports. Use the existing enum selection, component placement and named view API (pinned model-authoring guide, components.at-occurrence, occurrence_placement, with-exploded-view and existing hub75-panel/screen consumers).

### Acceptance

1. Existing Basic full verification including 24 edits, 12 named checks, physical STEP and presentation checks remains intact. Detailed variant independently checks 58 bodies across 23 physical placements: 18 existing cabinet bodies and 40 detailed panel bodies, five occurrences sharing one definition; exact signed frames, closure, color where previously specified, volumes, bounds and complete interference. Panel values derive from the independently retained panel expected geometry, not current observed candidate output. No new production STEP claimed for Detailed.
2. All 12 cabinet inputs retain the same 24 individual edit/restore transactions and original five selected reopens. Use the supported explicit multi-body assembly expectation format; derive changed cabinet rows from the existing independent Basic design expectations, and translate all eight independent panel body envelopes with the already specified occurrence origins. Reuse repeated complete rows with YAML anchors rather than duplicate identical rows. No new verification framework or reduced Basic checks. Record duplication as a limitation; do not silently change generic compact-edit behavior.
3. Nominal data connector rear Y=38.27, power connector rear Y=35, housing/pins rear Y=42.5. Rear board begins Y=100; independent gaps 61.73, 65 and 57.5 mm. Check native geometry and all-body interference, not a cable or insertion-path simulation. Panel-local bores and socket geometry retain existing component qualification; cabinet mounting, mating connector sizes, bends and electrical chain assignment remain open.
4. Review exact candidate and full both-variant gate before governed integration; permanent full gate and actual generated views after integration. V2 follows only after V1 evidence. Preserve existing public Basic ID and original immutable references; Detailed is a separate real representation, not a diagnostic root. Initial nominal geometry checks are not proof of assembly access or manufactured fit.
