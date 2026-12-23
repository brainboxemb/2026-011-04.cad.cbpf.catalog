# Change 0250 — Submit only the main catalog and model pages in the sitemap

| Item | Value |
| --- | --- |
| Status | Approved scope; verification pending |
| Decision | Maintainer, 2026-12-23 |
| Issue | [#663](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/663) |
| Base DEV revision | `5e3059bc699641a724c13af05f30c8e982ec3ad8` |
| Dependency | Existing Hugo 0.169.0 and Pages renderer |

## Summary
The MAIN sitemap should advertise the catalog homepage and model pages only. The current published inventory contains 104 URLs; the requested rule retains 101.

## Problem and behaviour
The current sitemap also lists the architecture, tags and categories pages. The new MAIN sitemap omits those routes. The pages themselves remain accessible. DEV, EXP and TEST retain their existing sitemap behaviour.

## Requirements and verification
| ID | Requirement | Method and expected result |
| --- | --- | --- |
| R1 | MAIN sitemap contains homepage and all model routes only, respecting existing sitemap disable settings. | Render a Hugo fixture; compare exact URL set, including nested model routes. |
| R2 | Non-MAIN sitemap selection remains unchanged. | Render same fixture in DEV, EXP and TEST; all enabled fixture URLs retained. |
| R3 | HTML, canonical links, indexing directives, local search, CAD source and CI architecture remain unchanged. | Review source diff; compare fixture HTML before and after template addition; existing Pages and software checks pass. |

## Rollout
1. Override the existing Hugo sitemap template. Keep its default metadata and filter only MAIN routes.
2. Extend the existing Pages test suite and select only the Pages module in the branch work request.
3. Integrate through the existing DEV merge policy and required gates. MAIN promotion follows established policy.
4. Validate the public MAIN sitemap after publication.

## Out of scope
HTML templates, robots metadata, model source, release policy, other publication lanes and new CI workflows.

## Risks and rollback
A wrong selector can omit useful model URLs. The fixture and exact route comparison detect this; revert the template via the usual PR route. The published count can change as new models are added.

## Open points
Actual CI and live publication results are pending.
