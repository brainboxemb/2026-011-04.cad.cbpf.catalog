# Accepted delivery reviews

One final review per accepted functional step or infrastructure package. Record the result after the required permanent checks have passed. A green build establishes only the checks actually executed.

## Review standard

Every review follows the ten questions in the [final engineering review
standard](../../../../.agents/skills/change-report-authoring/SKILL.md#7-final-engineering-review).
Explain the objective, previous situation, problem, implemented changes,
verification method, measured results, deviations, conclusion and acceptance,
remaining work, and evidence. Related sections may be combined. Keep the
original historical records accessible through immutable Git links. Do not
substitute commit hashes or execution logs for an explanation.

The original records remain available at immutable Git revisions. The retrospective inventory and limitations are recorded in the numbered changes.

## Review index

- [i001 — Catalog stabilization](i001-stabilization.md)
- [i002 — Engineering quality and verification documentation](i002-engineering-quality.md)
- [i003 — Independent verification plan and regression](i003-independent-verification.md)
- [i003 follow-up — Explicit model test selection](i003-explicit-model-tests-follow-up.md)
- [i004 — CI, build and Pages integration](i004-ci-build-pages.md)
- [i005 — Activate automatic one-model TEST publication](i005-test-publication.md)
- [i006 — Exact workflow checkout and independent publication](i006-workflow-architecture.md)
- [step0001 — CBPF S128 dependency update](step0001-s128.md)
- [step0002 — Temporary full S128 catalog test](step0002-s128-catalog.md)
- [step0003 — Bolted Flange verification specification](step0003-bolted-flange-specification.md)
- [step0004 — Wall Hook structure and verification](step0004-wall-hook.md)
- [step0005 — Bracket verification specification and coverage](step0005-bracket.md)
- [step0006 — CSG Cube verification specification](step0006-csg-cube.md)
- [step0007 — Plate verification specification and corner checks](step0007-plate.md)
- [step0008 — Vent Plate verification specification and coverage](step0008-vent-plate.md)
- [step0009 — Sample Plate verification specification and corner checks](step0009-sample-plate.md)
- [step0010 — Plastic Enclosure verification specification and selection](step0010-plastic-enclosure.md)
- [step0011 — Plastic Enclosure Pi verification specification](step0011-plastic-enclosure-pi.md)
- [step0012 — Hinge verification specification](step0012-hinge.md)
- [step0013 — Sheet Metal Bracket verification specification and selection](step0013-sheet-metal-bracket.md)
- [step0014 — Corner Bracket verification specification](step0014-corner-bracket.md)
- [step0015 — Flex Bench Dog verification specification](step0015-flex-bench-dog.md)
- [step0016 — Guide Rail verification specification](step0016-guide-rail.md)
- [step0017 — HUB75 Frame Tube verification specification](step0017-hub75-frame-tube.md)
- [step0018 — HUB75 Panel verification specification](step0018-hub75-panel.md)
- [step0019 — HUB75 Frame Coupler verification specification](step0019-hub75-frame-coupler.md)
- [step0020 — HUB75 Tube Clamp verification specification](step0020-hub75-tube-clamp.md)
- [step0021 — Latch verification specification](step0021-latch.md)
- [step0022 — Latch Hook verification specification](step0022-latch-hook.md)
- [step0023 — Latch model source quality](step0023-latch-source-quality.md)
- [step0024 — MFT corner component quality](step0024-mft-corner-quality.md)
- [step0025 — Mounting Rail M8 source quality](step0025-m8-rail-quality.md)
- [step0026 — Simple MFT worktop source quality](step0026-simple-mft-quality.md)
- [step0027 — Simple MFT assembly source quality](step0027-simple-mft-assembly-quality.md)
- [step0028 — MFT corner subassembly quality](step0028-mft-corner-assembly-quality.md)
- [step0029 — Guide Rail profile quality](step0029-guide-rail-quality.md)
- [step0030 — Retained replay source ownership](step0030-replay-ownership.md)
- [step0031 — Curved slot investigation and clamp lip verification](step0031-curved-clamp-slot.md)
- [step0032 — Frame tube primitive review](step0032-frame-tube-primitive.md)
- [step0033 — Free tube clamp source quality](step0033-clamp-source-quality.md)
- [step0034 — MFT physical model names](step0034-mft-model-names.md)
- [step0035 — M8 automatic suppression](step0035-m8-auto-suppress.md)
- [step0036 — HUB75 coupler source quality](step0036-coupler-source-quality.md)
- [step0037 — Coupler common geometry](step0037-coupler-common-geometry.md)
- [step0038 — Sheet-metal source quality](step0038-sheet-metal-source-quality.md)
- [step0039 — Wood V2 source quality](step0039-wood-v2-source-quality.md)
- [step0040 — Coupler model source](step0040-coupler-model-source.md)
- [step0041 — HUB75 Panel source quality](step0041-hub75-panel-source-quality.md)
- [step0042 — Wall Hook rounded window](step0042-wall-hook-rounded-window.md)
- [step0043 — Hinge axis source](step0043-hinge-axis-source.md)
- [step0044 — Flex Bench Dog rounded cross (Change 0071)](step0044-flex-rounded-cross.md)
- [step0044 — Simple MFT revolved dog-hole lead-in (Change 0135)](step0044-mft-revolve-lead-in.md)
- [step0045 — HUB75 coupler revolved profiles](step0045-coupler-revolved-profiles.md)
- [step0046 — Star Knob Standard and Luxury](step0046-star-knob.md)
- [step0047 — Acrylic Letter Clamp WIP delivery](step0047-acrylic-letter-clamp.md)
- [step0048 — BusPrint mount and drill template](step0048-busprint-mount.md)

## Corrective delivery follow-up

- [Change 0224 — Wooden MFT fence and Guide Rail Square](change0224-mft-fence-and-guide-rail-square.md) — review of the integrated correction and its exact DEV evidence; no new milestone or snapshot assigned retrospectively.
- [Changes 0228–0229 — Documentation consolidation](change0228-0229-documentation-cleanup.md) — accepted documentation ownership and model link checks; no new milestone.
- [Changes 0219, 0223 and 0225 — Individual part releases, CI audit and MFT dimensions](change0219-0223-0225-final-delivery.md) — final MAIN acceptance and measured delivery evidence; no new milestone.
- [Changes 0230–0232 and 0234 — CI selection and publication cleanup](change0230-0232-ci-publication-cleanup.md) — accepted report-only selection, retirement of superseded writers and corrective MAIN publication; no new milestone.
- [Change 0238 — Developer-selected CAD targets](change0238-cad-target-selection.md) — accepted on DEV with the MFT use case; no new milestone.
- [Change 0242 — Report-only CI and website dispatch](change0242-report-only-work.md) — accepted on DEV; no new milestone.
- [Changes 0244–0247 — Construction-plane simplification](change0244-0247-construction-planes.md) — accepted DEV geometry and command evidence; no new milestone.
