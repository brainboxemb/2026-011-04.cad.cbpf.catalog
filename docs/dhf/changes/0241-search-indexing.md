# Change 0241 — Keep non-production catalog pages out of Google Search

| Item | Value |
| --- | --- |
| Status | Approved scope; implementation and verification pending |
| Decision | Maintainer request, 2026-12-20 |
| Issue | [#643](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/643) |
| Base DEV revision | `cc7d00d74a2b58feb781fc3bc69ca6fb76a66743` |
| Dependency | Existing Hugo 0.169.0 and Hextra 0.13.0; central sitemap PR brainboxemb/brainboxemb.github.io#12 |

## Summary

The catalog must publish its stable pages for Google Search. Development and review pages must remain accessible without appearing in Google results. This change uses the existing Pages renderer and does not change model geometry, evidence or publication authorization.

## Problem and behaviour

| Scope | Existing behaviour (published HTML) | Required behaviour |
| --- | --- | --- |
| MAIN | Robots index, follow | Unchanged; canonical URLs and MAIN sitemap retained |
| DEV and EXP | Robots index, follow | Googlebot noindex, follow |
| TEST | Landing page has no robots instruction; Hugo previews use the theme defaults | Googlebot noindex, follow for the landing and preview pages |

The central sitemap contains only MAIN routes. Removing nonproduction URLs from that index alone does not prevent Google from discovering them through links.

## Requirements and verification

| ID | Requirement | Independent check and expected result |
| --- | --- | --- |
| R1 | MAIN pages remain indexable. | Render the custom Hextra head partial with build scope main: no Googlebot noindex tag. Verify the existing MAIN sitemap is unaffected. |
| R2 | DEV, EXP and TEST Hugo pages must instruct Google not to index them. | Render the same partial with each scope in the existing Hugo test environment: one Googlebot noindex, follow tag. Inspect actual rendered public HTML before closing the issue. |
| R3 | The trusted TEST index must also contain the directive. | Run the existing TEST index test and assert the emitted meta element. |
| R4 | No CAD inputs, geometry, release policy or authorization change. | Review the PR diff and run the existing required software and Pages checks. |

## Design and rollout

1. Reuse Hextra's existing head-end hook and the build scope already passed by the renderer. The specific Googlebot directive restricts Google while the theme continues to manage generic robots and canonical metadata.
2. Add the same Googlebot directive to the separately generated TEST index.
3. Add a focused Hugo test to the existing Pages test job and extend the TEST index test.
4. Use the existing Pages and software checks. Select only the Pages module in the branch work request; preserve the normal permanent and promotion gates.
5. Integrate DEV through the owner merge policy. Verify public DEV and TEST output; promote the trusted TEST index generator through MAIN. Transfer the bounded layout change to isolated EXP separately, without merging DEV into EXP.

## Out of scope

Other websites, changes to CAD models or dependencies, new CI jobs, manual edits to gh-pages, Google Search Console submission, and any guarantee that Google indexes or removes a page.

## Risks and rollback

The theme's generic robots metadata remains unchanged; Google-specific noindex takes precedence for Google. If a render or navigation check fails, reject the candidate. Revert through the normal source merge process if required. EXP uses a separate renderer; verify compatibility and exact publication before marking EXP complete.

## Open points

- Actual public HTTP fetch is not available from the current web tool; generated HTML and deployment evidence will be checked first.
- Exact permanent test selection and all run results must be recorded before acceptance.
