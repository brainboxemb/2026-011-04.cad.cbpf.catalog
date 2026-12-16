# Change 0202 — Model the VIDGA single-track rail

| Field | Value |
| --- | --- |
| Status | Draft experiment; dimensions to confirm |
| Author | ChatGPT, at maintainer request, 2026-12-16 |
| Decision | Model the rail before changing the MFT fence |
| Issue | [#535](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/535) |
| Base | `d032c3fac1230e75e4e63586760d1674939348af` |
| Dependencies | CBPF S159, SolidCraft 0.61.0 |

## Summary

The existing M8 fence may not be sufficiently straight for woodworking.
Explore a wooden reference fence with an aluminium IKEA VIDGA track for
a future flip stop. First create a separate, length-driven rail model.
The initial cross-section is provisional until a real sample is measured.

## Problem and behaviour

| Current | Intended |
| --- | --- |
| Steel mounting rail provides both the stop track and the workpiece reference. | Explore a separate straight reference fence and a sliding-stop track. |
| No VIDGA rail model. | One reusable aluminium rail component with opposed channels. |

## Requirements and verification

| ID | Requirement | Method and expected result |
| --- | --- | --- |
| R1 | Model the observed two opposed channels and central web as one continuous solid. | Inspect the section and independently calculate its provisional material area. One closed body; 15 x 22 mm envelope; 84.54 mm² material area for the assumed section. |
| R2 | Expose only the stock length as an editable parameter. | Initial 1400 mm stock; edit to 1000 mm and restore. Bounds and volume follow length; cross-section remains fixed. |
| R3 | Make the standalone rail available for review without changing the existing MFT. | Focused draft TEST build only; no permanent activation. Existing MFT tree unchanged. |
| R4 | Distinguish an approximate CAD model from physical fit evidence. | Record provenance and clearly label the unmeasured section. Do not design mating parts from these provisional dimensions. |

## Out of scope

Flip stop, wooden fence, brackets, saw-guide clearance, physical accuracy
or loading qualification, existing MFT changes and production release.

## Rollout

1. Identify the rail from the original author and IKEA product.
2. Reserve the change and build the provisional cross-section with one extrusion.
3. Check bounds, volume and editable length on the draft branch.
4. Measure the physical profile before designing interfaces or merging.

## Risks and rollback

IKEA has not provided a dimensioned extrusion drawing in the material
reviewed. The rail's internal dimensions and physical straightness are
unknown. Keep the existing MFT untouched and the candidate parked outside
permanent delivery. Discard or revise the candidate if measurement disagrees.

## Open questions

- [ ] Measure width, height, both slot mouths, internal depths, wall and web thickness, and radii on the actual purchased rail.
- [ ] Confirm product revision and straightness of the assembled fence.

## Reference provenance

- [Original flip stop](https://www.instructables.com/Flip-Stop-for-a-Miter-Saw/); page body unavailable during review.
- [Author's build thread](https://www.thewoodhaven2.co.uk/threads/super-duper-scms-fence.7298/): identifies VIDGA and two channels separated by a web, with a wooden fence.
- [IKEA VIDGA 204.929.16](https://www.ikea.com/nl/nl/p/vidga-gordijnrail-1-spoor-plafondbevestigingen-inbegrepen-wit-20492916/): 1400 mm stock.
- [Community measurement](https://www.reddit.com/r/IKEA/comments/v12spt/): approximately 15 mm wide and 22 mm high, not independently verified.
- Assumed square-corner section: 1.2 mm side walls and lips, 1.5 mm web, 11 mm upper cavity depth, 7.1 mm lower cavity depth, 8 mm and 6.5 mm mouths. These are engineering placeholders, not manufacturer data.
- API reviewed at the accepted S159 pin: model-authoring guide, component decorator, Plane.XZ, Direction, Sketch, extrusion and Path2D connected profile contracts.

