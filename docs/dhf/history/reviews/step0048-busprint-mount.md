# Step0048 — BusPrint mount and drill template

## Objective

Convert the supplied OpenSCAD mounting design into separate editable CBPF parts, drilling templates and an installed assembly. Preserve the original as independent historical source.

## Previous situation and problem

The original selected outputs using strings and did not provide the saved CAD behavior needed here. The left and right drill-template crops differed, and the original reference included physical intersections and unmatched lettering.

## Implemented changes

Created seven targets across three owners: base, left clamp, right clamp, full drill template, both end templates and installed assembly. Kept reference hardware and wood separate from the printable parts. Added stored Exploded presentation and four symbolic spherical relief cuts. The owner approved symmetric 23 mm end crops; retained the provisional DejaVu Sans Bold lettering and original clamp-seat asymmetry.

The original OpenSCAD file was preserved byte-for-byte. The later repair changed the seven display titles to Bus Print; source names, IDs, physical geometry and existing tests were unchanged.

## Verification method

Used independent geometry calculations, bore and alignment-ray observations, saved PCB-length and lettering edits, edited reopens, installed occurrence poses and checks of the documented source intersections. Original STL volumes were not used as exact B-rep expectations. Checked existing readable-title policy separately from geometry.

## Verification results

| Gate | Result |
| --- | --- |
| Full seven-target candidate [49088786603](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49088786603) | Seven tests, 18 edits and seven edited reopens passed; CAD 23.88 s, pipeline 36.28 s |
| Initial permanent DEV [49093343031](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49093343031) / [49093351924](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49093351924) | Failed existing readable-title tests |
| Title repair [#474](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/474) | Permanent ordinary [49099910114](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49099910114) and independent [49099917818](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49099917818) passed |
| MAIN promotion [#472](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/472) | Candidate [49099950793](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49099950793) and Pages [49099950868](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49099950868) passed; merged |

The original assembly retains 19 bodies and stored Exploded view. The source and verification delivery passed its exact candidate but did not complete permanent acceptance until the subsequent title repair.

## Deviations and limitations

Initial TEST Pages failed because the parameters summary was missing. The first permanent failure concerned existing title validation, not a demonstrated geometry failure. Original source intersections, the 0.1 mm clamp-seat difference, source font matching and actual printed fit remain unresolved. WIP/Low is not production acceptance.

## Conclusion and acceptance

Source integrated via [#470](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/470) at DEV `7abb61ff0304ad73e386a261d4ec8d4a1fb208b4`. Delivery gates recovered through [#474](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/474) at `c50ac0a5088ec9cc8f72dfde8a67e91937abf239`; subsequent MAIN promotion [#472](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/472) accepted at `ee601699ef09980c21716eff4f5677af70684441`. Live HTML inspection was not repeated for this retrospective. The later product-parameter simplification is a separate Change 0217.

## Remaining work

Retain the supplied independent source and owner-approved symmetric crop. Resolve actual font matching (runtime #54), physical fit and the original reference interference under [#467](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/467). Keep upstream CBPF #475 separate.

## Evidence

[Change 0166](../../changes/0166-busprint-mount.md), [Change 0169](../../changes/0169-restore-catalog-publication.md), [Change 0217](../../changes/0217-busprint-product-inputs.md). Exact original candidate `5a1bc0227b84d679bb63a121f6bc3b497c5b292a`, source and title repair revisions above. The original delivery PR records the seven targets, assembly body count and independent test inventory.

This review was reconstructed on 2026-12-19 from the accepted Change records and original PRs. Selected run metadata was checked against GitHub; detailed historical measurements are from the retained evidence. Historical tests were not rerun. [Source record snapshot](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/tree/d466185417c1631e5f96ccdd83e5633f067c93d7/docs/dhf/changes).
