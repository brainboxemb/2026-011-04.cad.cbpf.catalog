# Change 0251 — Restore the Star Knob tutorial thumbnail

| Field | Value |
| --- | --- |
| Status | Implementation planned |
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
