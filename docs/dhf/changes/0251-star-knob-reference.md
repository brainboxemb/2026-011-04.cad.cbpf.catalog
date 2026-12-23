# Change 0251 — Restore the Star Knob tutorial thumbnail

| Field | Value |
| --- | --- |
| Status | Source merged on DEV and MAIN; publication recovery required |
| Author | ChatGPT, at maintainer request, 2026-12-23 |
| Decision | Restore the Wall Hook style reference |
| Issue | [#665](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/665) |
| Base DEV revision | `5e3059bc699641a724c13af05f30c8e982ec3ad8` |
| Dependencies | Existing variant presentation adapter and local thumbnail |

## Summary and problem

The published Standard page has a text link only; Luxury has no tutorial reference. The adapter does not inherit owner-level resource metadata into variants. Restore the clickable original tutorial thumbnail using the existing Wall Hook presentation pattern.

## Behaviour and requirements

| ID | Current | Required | Verification |
| --- | --- | --- | --- |
| R1 | Neither variant displays the reference panel | Both variant pages display the original tutorial thumbnail linked to `https://www.youtube.com/watch?v=4-Mcu9bwIks` | Render Pages; inspect both HTML files and their thumbnail resources |
| R2 | Owner-level functional views are omitted | Both variants display the existing side, top and underside views | Inspect generated HTML for the three view entries |
| R3 | Existing geometry and shared layout | Unchanged | Review diff; run existing Pages tests |

## Out of scope

CAD geometry, shared renderer changes, other models, new assets and CI policy.

## Rollout

1. Reserve this change and set the branch work request to Pages tests only.
2. Assign the existing views to both variants using a local YAML anchor.
3. Run Pages checks, inspect rendered HTML, integrate through the normal merge policy and verify MAIN publication.

## Risks and rollback

The existing renderer must resolve both variant resources. Reject a candidate with a missing thumbnail or invalid link. Revert the presentation change through normal source integration if needed.

## Open questions

- [ ] Candidate render and live MAIN publication evidence pending.

## Publication recovery (2026-12-23)

PR [#666](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/666) and promotion [#667](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/667) integrated the metadata. Candidate CI passed 144 Pages tests; five were skipped. Permanent DEV and independent qualification passed. Promotion [51345766335](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/51345766335) passed all 86 variants (318.75 s CAD, 335.01 s pipeline).

Actual MAIN and DEV HTML still omit the tutorial thumbnail. DEV [51345669339](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/51345669339) and MAIN [51350998279](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/51350998279) left their durable build plans unchanged. The renderer uses model metadata from the plan's earlier source (DEV `5e3059bc`, MAIN `704809d5`) rather than the accepted source. A green Pages deployment therefore did not establish R1 or R2.

For this delivery, explicitly request both Star Knob variants through the ordinary build path. Clarify the existing snapshot configuration comment so automatic permanent selection refreshes this owner. This is a one-off recovery, not a change to CAD geometry, snapshot settings, or CI policy. Verify the TEST preview, then the permanent HTML and thumbnail files before closing the issue. The generic presentation-only publication defect remains separate; do not claim it is fixed by this refresh.
