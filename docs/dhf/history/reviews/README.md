# Accepted delivery reviews

One final review per accepted functional step or infrastructure package. Record the result after the required permanent checks have passed. A green build establishes only the checks actually executed.

## Review standard

1. **Outcome and judgement:** explain the original problem, what changed, and whether the intended outcome was demonstrated. Separate a technical pass from design approval and performance success.
2. **Evidence:** link the exact revision and CI run. State the actual model inventory and profile. Distinguish an explicit candidate test from a permanent gate that did not select that model.
3. **Performance:** separate CAD build and verification, total build pipeline, CI job, publication and elapsed delivery times. State before/after scope and runner differences. Do not sum overlapping operations or infer active labor from workflow timestamps. Mark missing measurements as unknown.
4. **Problems and corrective action:** identify actual failures, repeated work, avoided work and remaining risks. State a concrete follow-up and its acceptance evidence; do not describe an intention as a completed improvement.
5. **Historical integrity:** preserve original requirements, exact run references, decisions and rejected experiments. Date later assessments explicitly. Do not change the original acceptance boundary or create a new step for a retrospective.

The review correction dated 2026-12-19 reads the existing historical records and distinguishes their findings from later observations. It does not rerun or retrospectively certify all historical CI evidence. The open performance issue is [#10](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/10). The recorded goals in the development plan are below 90 s baseline and 240 s full CAD verification; they are not met by the latest full run. See i006 and step0027 for the current measured regression and MFT diagnosis. Review inventory at the correction base: 50 reports (44 functional, 6 infrastructure including the i003 follow-up). Steps 0045 onward and i005 are not present in this directory at that base; do not infer acceptance or invent missing reports.

## Review index

- [i001 — Catalog stabilization](i001-stabilization.md)
- [i002 — Engineering quality and verification documentation](i002-engineering-quality.md)
- [i003 — Independent verification plan and regression](i003-independent-verification.md)
- [i003 follow-up — Explicit model test selection](i003-explicit-model-tests-follow-up.md)
- [i004 — CI, build and Pages integration](i004-ci-build-pages.md)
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
- [step0044 — Simple MFT revolved dog-hole lead-in](step0044-mft-revolve-lead-in.md)
