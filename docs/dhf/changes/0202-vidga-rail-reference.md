# Change 0202 — Model the VIDGA single-track rail

| Field | Value |
| --- | --- |
| Status | Provisional model published to TEST; physical dimensions to confirm |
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
| R1 | Model the observed two opposed channels and central web as one continuous solid. | Inspect the section and independently calculate its provisional material area. One closed body; 15 x 22 mm envelope; 84.54 mm² material area for the assumed section. Compare all end-section edges and longitudinal faces to the independent outline after each length edit. |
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
- [Community measurement](https://www.reddit.com/r/IKEA/comments/v12spt/): reported as approximately 15 mm wide and 22 mm high in an earlier search; the full comment could not be retrieved on recheck. Treat both values as provisional, not verified dimensions.
- Assumed square-corner section: 1.2 mm side walls and lips, 1.5 mm web, 11 mm upper cavity depth, 7.1 mm lower cavity depth, 8 mm and 6.5 mm mouths. These are engineering placeholders, not manufacturer data.
- API reviewed at the accepted S159 pin: model-authoring guide, component decorator, Plane.XZ, Direction, Sketch, extrusion and Path2D connected profile contracts.


## First TEST delivery

Exact candidate `dfa3efb754e55529b15017507c5de2110c52ba3c` passed full CAD run 49793220931.
The single model case and both length edits (1000 mm, then 1400 mm) passed.
CAD build and verification took 0.85 s; the total build pipeline took
14.77 s. The command record contains one editable length, one XZ sketch
and one extrusion. Publisher 49793492907 and deployment 49793611784
passed. The TEST page links to the SC and STEP files and shows the warning.

Further source review confirmed IKEA specifies 1400 mm length and
powder-coated aluminium. Its 50 x 30 mm dimensions refer to packaging,
not the extrusion. Its 0.41 kg packaged mass includes accessories and
cannot establish the cross-section. The assumed section predicts 0.320 kg
for the bare 1400 mm rail; this is only an arithmetic plausibility check.
The author's thread explicitly describes two opposed channels with the
smaller mounting channel engaging a wooden tongue. No measured internal
dimensions were recovered. IKEA's assembly instructions AA-2502259-1
also contain no stated section dimensions in the accessible text.

Strengthen the provisional design check using the existing complete
profile-boundary oracle; a matching envelope and volume alone do not
establish the positions of both channel lips and web. Keep the existing
CAD limits. This confirms the assumed geometry, not IKEA manufacturing
dimensions. No fence or mating geometry has been added.

## Owner direction — 16 December 2026

The owner rejected the wooden fence and requested the aluminium rail as the
workpiece reference directly. Change 0203 explores provisional bottom-mounted
brackets; physical fit and straightness remain unverified. No permanent integration.
