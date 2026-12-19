# Controlled changes

Read the mandatory [change-report authoring skill](../../../.agents/skills/change-report-authoring/SKILL.md) before writing or reviewing a change record.

Every substantive change starts with a uniquely numbered NNNN-topic.md record: objective, scope and non-scope, requirements/design impact, dependencies, ordered implementation and verification checkpoints, SMART acceptance criteria, status and actual evidence. Link PRs and issues. Never reuse numbers. New records are prospective; 0001–0013 are retrospective inventory IDs, assigned alphabetically, not historical sequence. The initial inventory preserved the original records byte-identically. The current canonical records are retrospective engineering reviews; the [immutable original inventory](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/tree/c3e95a6ad453bf5a9f3161b463570ffb0b4f93b3/docs/dhf/changes) retains the original 0001–0013 files byte-for-byte, and each review links its original blob. Legacy paths have been retired; the canonical records and immutable original inventory retain the history.


## Retrospective inventory check — 19 December 2026

The DEV snapshot at `cd0f04c96a33e927369214d13a12b5cd29143f0e` contains 206 numbered Change files. Comparing the complete file inventory with the merged documentation PR file lists (#585 and #588–#605) gives 206 unique corrected files, zero missing and zero extra entries. Every numbered DEV file has one local link in this index; all 206 links resolve to files in the DEV tree. The separate immutable EXP record 0116 is not counted as a DEV file. Reserved numbers and branch-only proposals are not treated as missing DEV documents.

The [delivery review index](../history/reviews/README.md) contains 56 reviewed or reconstructed records after #606. The historical identifier Step0044 occurs twice; both records remain distinct through their original Change numbers. This check establishes documentation inventory coverage, not an independent rerun or audit of every historic CAD result. Original requirements and detailed evidence remain accessible through the immutable links in the reviews; where an appendix is not repeated, the original record remains authoritative.

The live [repository plan](../../notes/plan.md) tracks remaining work. Closed implementation tasks must not be presented as pending solely because the original proposal is retained.

| Original record | Canonical record |
| --- | --- |
| issue-10-independent-profile-verification.md | [0001-independent-profile-verification.md](0001-independent-profile-verification.md) |
| issue-10-mft-folded-rail-profiles.md | [0002-mft-folded-rail-profiles.md](0002-mft-folded-rail-profiles.md) |
| issue-10-mft-profile-verification.md | [0003-mft-profile-verification.md](0003-mft-profile-verification.md) |
| issue-10-mft-worktop-profile.md | [0004-mft-worktop-profile.md](0004-mft-worktop-profile.md) |
| issue-10-rear-board-profiles.md | [0005-rear-board-profiles.md](0005-rear-board-profiles.md) |
| issue-10-rectangular-profile-verification.md | [0006-rectangular-profile-verification.md](0006-rectangular-profile-verification.md) |
| issue-10-reuse-folded-rail-drawing.md | [0007-reuse-folded-rail-drawing.md](0007-reuse-folded-rail-drawing.md) |
| issue-10-rounded-and-slotted-profiles.md | [0008-rounded-and-slotted-profiles.md](0008-rounded-and-slotted-profiles.md) |
| issue-10-s121-native-weights.md | [0009-s121-native-weights.md](0009-s121-native-weights.md) |
| issue-117-latch-direct-verification.md | [0010-latch-direct-verification.md](0010-latch-direct-verification.md) |
| s121-catalog-mft.md | [0011-s121-catalog-mft.md](0011-s121-catalog-mft.md) |
| s121-native-hinge-consumer.md | [0012-s121-native-hinge-consumer.md](0012-s121-native-hinge-consumer.md) |
| verification-source-cleanup.md | [0013-verification-source-cleanup.md](0013-verification-source-cleanup.md) |
| New governance | [0014-i001-development-governance.md](0014-i001-development-governance.md) |

| Engineering quality pilot | [0015-i002-engineering-quality.md](0015-i002-engineering-quality.md) |
| Basic verification | [0016-i002-basic-verification.md](0016-i002-basic-verification.md) |
| Component verification | [0017-i002-component-verification.md](0017-i002-component-verification.md) |
| Assembly verification | [0018-i002-assembly-verification.md](0018-i002-assembly-verification.md) |
| Independent verification pilot correction | [0019-i003-independent-verification-pilot.md](0019-i003-independent-verification-pilot.md) |
| DEV temporary scope and publication freeze | [0021-dev-publication-freeze.md](0021-dev-publication-freeze.md) |
| Explicit model test selection | [0022-explicit-model-test-selection.md](0022-explicit-model-test-selection.md) |
| DEV CBPF S128 dependency update | [0023-step0001-s128.md](0023-step0001-s128.md) |
| S128 full catalog requalification | [0024-step0002-s128-catalog.md](0024-step0002-s128-catalog.md) |
| Bolted Flange verification specification | [0025-step0003-bolted-flange-specification.md](0025-step0003-bolted-flange-specification.md) |
| Wall Hook structure and verification | [0026-step0004-wall-hook.md](0026-step0004-wall-hook.md) |
| Bracket verification specification and coverage | [0027-step0005-bracket.md](0027-step0005-bracket.md) |
| CSG Cube verification specification | [0028-step0006-csg-cube.md](0028-step0006-csg-cube.md) |
| Plate verification specification and corner checks | [0029-step0007-plate.md](0029-step0007-plate.md) |
| Vent Plate verification specification and coverage | [0030-step0008-vent-plate.md](0030-step0008-vent-plate.md) |
| Sample Plate verification specification and corner checks | [0031-step0009-sample-plate.md](0031-step0009-sample-plate.md) |
| Plastic Enclosure verification specification and selection | [0032-step0010-plastic-enclosure.md](0032-step0010-plastic-enclosure.md) |
| Plastic Enclosure Pi verification specification | [0033-step0011-plastic-enclosure-pi.md](0033-step0011-plastic-enclosure-pi.md) |
| Hinge verification specification | [0034-step0012-hinge.md](0034-step0012-hinge.md) |
| Sheet Metal Bracket verification specification and selection | [0035-step0013-sheet-metal-bracket.md](0035-step0013-sheet-metal-bracket.md) |
| Basic reference documentation | [0036-basic-reference-readmes.md](0036-basic-reference-readmes.md) |
| Corner Bracket verification specification | [0037-step0014-corner-bracket.md](0037-step0014-corner-bracket.md) |
| Basic model YAML expectation reuse | [0038-basic-expected-reuse.md](0038-basic-expected-reuse.md) |
| i004 DEV acceptance | [0039-i004-dev-acceptance.md](0039-i004-dev-acceptance.md) |
| Corner Bracket performance investigation | [0040-corner-bracket-performance.md](0040-corner-bracket-performance.md) |
| Flex Bench Dog verification specification | [0041-step0015-flex-bench-dog.md](0041-step0015-flex-bench-dog.md) |
| Guide Rail verification specification | [0042-step0016-guide-rail.md](0042-step0016-guide-rail.md) |
| HUB75 Frame Tube verification specification | [0043-step0017-hub75-frame-tube.md](0043-step0017-hub75-frame-tube.md) |
| HUB75 Panel verification specification | [0044-step0018-hub75-panel.md](0044-step0018-hub75-panel.md) |
| HUB75 Panel mounting-bore investigation | [0045-hub75-panel-bore-study.md](0045-hub75-panel-bore-study.md) |
| HUB75 Frame Coupler verification specification | [0046-step0019-hub75-frame-coupler.md](0046-step0019-hub75-frame-coupler.md) |
| HUB75 Tube Clamp verification specification | [0047-step0020-hub75-tube-clamp.md](0047-step0020-hub75-tube-clamp.md) |
| Latch verification specification | [0048-step0021-latch.md](0048-step0021-latch.md) |
| Latch Hook verification specification | [0049-step0022-latch-hook.md](0049-step0022-latch-hook.md) |
| Latch model source quality | [0050-step0023-latch-source-quality.md](0050-step0023-latch-source-quality.md) |
| MFT corner component quality | [0051-step0024-mft-corner-quality.md](0051-step0024-mft-corner-quality.md) |
| Mounting Rail M8 source quality | [0052-step0025-m8-rail-quality.md](0052-step0025-m8-rail-quality.md) |
| Simple MFT worktop source quality | [0053-step0026-simple-mft-quality.md](0053-step0026-simple-mft-quality.md) |
| Simple MFT assembly source quality | [0054-step0027-simple-mft-assembly-quality.md](0054-step0027-simple-mft-assembly-quality.md) |
| MFT corner subassembly quality | [0055-step0028-mft-corner-assembly-quality.md](0055-step0028-mft-corner-assembly-quality.md) |
| Guide Rail profile quality | [0056-step0029-guide-rail-quality.md](0056-step0029-guide-rail-quality.md) |
| Retained replay source ownership | [0057-step0030-replay-ownership.md](0057-step0030-replay-ownership.md) |
| Curved clamp slot qualification | [0058-step0031-curved-clamp-slot.md](0058-step0031-curved-clamp-slot.md) |
| Frame tube public primitive review | [0059-step0032-frame-tube-primitive.md](0059-step0032-frame-tube-primitive.md) |
| Free clamp source quality | [0060-step0033-clamp-source-quality.md](0060-step0033-clamp-source-quality.md) |
| MFT physical model names | [0061-step0034-mft-model-names.md](0061-step0034-mft-model-names.md) |
| M8 automatic pattern suppression | [0062-m8-auto-suppress.md](0062-m8-auto-suppress.md) |
| HUB75 coupler source quality | [0063-step0036-coupler-source-quality.md](0063-step0036-coupler-source-quality.md) |
| Common HUB75 coupler source ownership | [0064-step0037-coupler-common-geometry.md](0064-step0037-coupler-common-geometry.md) |
| Sheet-metal source quality | [0065-step0038-sheet-metal-source-quality.md](0065-step0038-sheet-metal-source-quality.md) |
| Wood LED Display V2 source quality | [0066-step0039-wood-v2-source-quality.md](0066-step0039-wood-v2-source-quality.md) |
| Coupler model imports and Corner contour | [0067-step0040-coupler-model-source.md](0067-step0040-coupler-model-source.md) |
| HUB75 Panel source quality | [0068-step0041-hub75-panel-source-quality.md](0068-step0041-hub75-panel-source-quality.md) |
| Wall Hook rounded window | [0069-step0042-wall-hook-rounded-window.md](0069-step0042-wall-hook-rounded-window.md) |
| Hinge axis source | [0070-step0043-hinge-axis-source.md](0070-step0043-hinge-axis-source.md) |
| Flex Bench Dog rounded cross | [0071-step0044-flex-rounded-cross.md](0071-step0044-flex-rounded-cross.md) |
| Mandatory Forge model-authoring skill | [0073-forge-model-authoring-skill.md](0073-forge-model-authoring-skill.md) |
| HUB75 clamp physical names | [0074-clamp-physical-names.md](0074-clamp-physical-names.md) |
| Latch rivet construction | [0075-latch-rivet-construction.md](0075-latch-rivet-construction.md) |
| Latch bail forming | [0076-latch-bail-forming.md](0076-latch-bail-forming.md) |
| Latch mounting foot and handle | [0077-latch-foot-handle.md](0077-latch-foot-handle.md) |
| Female clamp local receiving-slot profile | [0078-female-clamp-slot-path.md](0078-female-clamp-slot-path.md) |
| Male clamp local dovetail profile | [0079-male-clamp-dovetail-path.md](0079-male-clamp-dovetail-path.md) |
| Latch Hook physical blank and bend dimensions | [0080-latch-hook-physical-blank.md](0080-latch-hook-physical-blank.md) |
| Benchdog Clamp mechanical datums | [0081-benchdog-clamp-datums.md](0081-benchdog-clamp-datums.md) |
| Basic plate source review | [0082-basic-plate-authoring.md](0082-basic-plate-authoring.md) |
| Pi enclosure construction and material | [0083-pi-enclosure-construction.md](0083-pi-enclosure-construction.md) |
| Wood LED Display V1 glazing and datums | [0084-wood-v1-glazing-datums.md](0084-wood-v1-glazing-datums.md) |
| Coupler profile ownership | [0085-coupler-profile-ownership.md](0085-coupler-profile-ownership.md) |
| Build verification report | [0086-build-verification-report.md](0086-build-verification-report.md) |
| Catalog verification history | [0087-catalog-verification-history.md](0087-catalog-verification-history.md) |
| Latch family module naming | [0088-source-naming-latch.md](0088-source-naming-latch.md) |
| MFT module naming | [0089-source-naming-mft.md](0089-source-naming-mft.md) |
| Individual parameter-change latency | [0090-edit-latency-report.md](0090-edit-latency-report.md) |
| Wood display and Corner Bracket module naming | [0091-source-naming-wood-bracket.md](0091-source-naming-wood-bracket.md) |
| HUB75 frame tube module naming | [0092-source-naming-hub75-tube.md](0092-source-naming-hub75-tube.md) |
| HUB75 clamp and display frame module naming | [0093-source-naming-hub75-clamp-frame.md](0093-source-naming-hub75-clamp-frame.md) |
| HUB75 coupler module naming | [0094-source-naming-hub75-coupler.md](0094-source-naming-hub75-coupler.md) |
| HUB75 panel module naming | [0095-source-naming-hub75-panel.md](0095-source-naming-hub75-panel.md) |
| Direct RPC reporting scope | [0096-direct-rpc-report-scope.md](0096-direct-rpc-report-scope.md) |
| Model owner directory naming | [0097-owner-directory-naming.md](0097-owner-directory-naming.md) |
| Verification history profiles and provenance | [0098-history-profiles-and-provenance.md](0098-history-profiles-and-provenance.md) |
| Exact workflow attempt evidence | [0099-exact-attempt-evidence.md](0099-exact-attempt-evidence.md) |
| Authenticated history CLI research | [0100-history-cli-diagnostic.md](0100-history-cli-diagnostic.md) |
| Verification report planned and recorded checks | [0101-report-check-coverage.md](0101-report-check-coverage.md) |
| Human-readable catalog titles | [0102-catalog-display-titles.md](0102-catalog-display-titles.md) |
| Coupler guide profile ownership | [0103-coupler-guide-profile-ownership.md](0103-coupler-guide-profile-ownership.md) |
| Tube interface profile ownership | [0104-coupler-tube-profile-ownership.md](0104-coupler-tube-profile-ownership.md) |
| Bounded history retrieval diagnostic | [0105-history-retrieval-diagnostic.md](0105-history-retrieval-diagnostic.md) |
| Bounded history retrieval | [0106-bounded-history-retrieval.md](0106-bounded-history-retrieval.md) |
| Flex Bench Dog construction | [0107-flex-bench-dog-construction.md](0107-flex-bench-dog-construction.md) |
| Flex Bench Dog independent heights | [0108-flex-bench-dog-heights.md](0108-flex-bench-dog-heights.md) |
| Direct dimensioned profiles | [0109-direct-dimensioned-profiles.md](0109-direct-dimensioned-profiles.md) |
| Symmetric profiles and full catalog qualification | [0110-symmetric-profiles-full-qualification.md](0110-symmetric-profiles-full-qualification.md) |
| Restore qualified DEV catalog | [0111-restore-qualified-catalog.md](0111-restore-qualified-catalog.md) |
| Exact merge dispatch and stable Pages restoration | [0112-exact-dispatch-stable-pages.md](0112-exact-dispatch-stable-pages.md) |
| Repository and CI architecture | [0113-ci-architecture.md](0113-ci-architecture.md) |
| Restore isolated EXP architecture | [0114-restore-exp-lane.md](0114-restore-exp-lane.md) |
| Restore permanent Pages dispatch | [0115-restore-pages-dispatch.md](0115-restore-pages-dispatch.md) |
| EXP reconciliation (EXP branch record) | [0116-exp-reconcile.md](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/6cf99228adae1311e871c209b8901f0963211efc/docs/dhf/changes/0116-exp-reconcile.md) |
| Exact EXP candidate plan routing | [0117-exp-candidate-plan.md](0117-exp-candidate-plan.md) |
| Corner Bracket principal seat axis | [0118-corner-bracket-principal-axis.md](0118-corner-bracket-principal-axis.md) |
| Simple MFT native assembly review view | [0119-mft-exploded-view.md](0119-mft-exploded-view.md) |
| Live exploded snapshot selection | [0120-live-exploded-snapshot.md](0120-live-exploded-snapshot.md) |
| Wood LED Display V1 assembly review | [0121-wood-v1-exploded-view.md](0121-wood-v1-exploded-view.md) |
| Wood LED Display V2 assembly review | [0122-wood-v2-exploded-view.md](0122-wood-v2-exploded-view.md) |
| Display assembly view composition | [0123-display-view-composition.md](0123-display-view-composition.md) |
| MFT assembly view composition | [0124-mft-view-composition.md](0124-mft-view-composition.md) |
| Separate occluded MFT review members | [0125-mft-review-projection.md](0125-mft-review-projection.md) |
| Orient HUB75 panel fronts towards glazing | [0126-panel-front-orientation.md](0126-panel-front-orientation.md) |
| V1 detailed panel integration | [0127-v1-detailed-panel-integration.md](0127-v1-detailed-panel-integration.md) |
| Compact multi-body placement edits | [0128-compact-multi-body-edits.md](0128-compact-multi-body-edits.md) |
| V2 detailed panel integration and rear review | [0129-v2-detailed-panel-integration.md](0129-v2-detailed-panel-integration.md) |
| Detailed assembly review verification | [0130-detailed-assembly-review.md](0130-detailed-assembly-review.md) |
| Refresh S128 scheduling weights | [0131-refresh-s128-scheduling-weights.md](0131-refresh-s128-scheduling-weights.md) |
| Qualify CBPF and SolidCraft updates | [0132-cbpf-s137-qualification.md](0132-cbpf-s137-qualification.md) |
| Qualify CBPF S139 | [0133-cbpf-s139-qualification.md](0133-cbpf-s139-qualification.md) |
| Simple MFT feature-pattern diagnostic | [0134-mft-feature-pattern-diagnostic.md](0134-mft-feature-pattern-diagnostic.md) |
| Simple MFT revolved dog-hole lead-in | [0135-mft-revolved-dog-holes.md](0135-mft-revolved-dog-holes.md) |
| Coupler revolved-profile comparison (diagnostic) | [0136-coupler-revolve-comparison.md](0136-coupler-revolve-comparison.md) |
| Revolved HUB75 coupler reference holes | [0137-coupler-revolved-reference-holes.md](0137-coupler-revolved-reference-holes.md) |
| MFT corner chamfer before cuts | [0138-mft-corner-chamfer-first.md](0138-mft-corner-chamfer-first.md) |
| Revolved coupler mounting seats (diagnostic) | [0139-coupler-revolved-mounting-seats-diagnostic.md](0139-coupler-revolved-mounting-seats-diagnostic.md) |
| Revolved HUB75 mounting screw seats | [0140-coupler-revolved-mounting-seats.md](0140-coupler-revolved-mounting-seats.md) |
| Revolved stepped locators (diagnostic) | [0141-coupler-revolved-locators-diagnostic.md](0141-coupler-revolved-locators-diagnostic.md) |
| Correct Simple MFT presentation | [0142-mft-presentation-correction.md](0142-mft-presentation-correction.md) |
| Paired coupler locator timing (diagnostic) | [0143-coupler-locator-paired-diagnostic.md](0143-coupler-locator-paired-diagnostic.md) |
| Revolved HUB75 stepped locators | [0144-coupler-revolved-locators.md](0144-coupler-revolved-locators.md) |
| Show shared HUB75 coupler sources | [0145-coupler-presentation-sources.md](0145-coupler-presentation-sources.md) |
| Remove five central MFT dog holes | [0146-mft-central-cross.md](0146-mft-central-cross.md) |
| Consistent 1 mm upper opening chamfers | [0147-mft-opening-chamfers.md](0147-mft-opening-chamfers.md) |
| Star Knob Standard and Luxury | [0148-star-knob-revolved-blank.md](0148-star-knob-revolved-blank.md) |
| Owner-authorized rolling TEST publication | [0149-activate-test-publication.md](0149-activate-test-publication.md) |
| Readable change-report authoring skill | [0150-change-report-authoring.md](0150-change-report-authoring.md) |
| Separate TEST publication from CAD builds | [0151-separate-test-publication.md](0151-separate-test-publication.md) |
| Check unchanged CAD inputs after report edits | [0152-promotion-input-proof.md](0152-promotion-input-proof.md) |
| Reuse full CAD results after report edits | [0153-reuse-report-only-evidence.md](0153-reuse-report-only-evidence.md) |
| Keep full promotion evidence through MAIN build | [0154-retain-promotion-proof.md](0154-retain-promotion-proof.md) |
| Retain completed CAD build plan | [0155-retain-completed-plan.md](0155-retain-completed-plan.md) |
| Check published MAIN CAD output for reuse | [0156-check-published-main-output.md](0156-check-published-main-output.md) |
| Reuse unchanged MAIN model files after promotion | [0157-reuse-main-model-files.md](0157-reuse-main-model-files.md) |
| Publish successful model builds to TEST automatically | [0158-automatic-test-publication.md](0158-automatic-test-publication.md) |

| Open catalog models as Remote projects | [0159-remote-project-descriptors.md](0159-remote-project-descriptors.md) |

| Publish TEST previews independently of verification | [0160-test-preview-results.md](0160-test-preview-results.md) |

| Link TEST status to exact CI attempt | [0161-test-review-links.md](0161-test-review-links.md) |

| Verify rendered TEST CI links | [0162-test-link-render-check.md](0162-test-link-render-check.md) |

| Make complex class builds read as construction steps | [0163-class-build-stepdown.md](0163-class-build-stepdown.md) |

| Show model status and design maturity | [0164-model-status-maturity.md](0164-model-status-maturity.md) |

| Convert the BusPrint mount and drill template | [0166-busprint-mount.md](0166-busprint-mount.md) |

| Show CAD generation dots on model cards | [0167-model-generation-dots.md](0167-model-generation-dots.md) |

| Flat acrylic letter clamp (WIP) | [0168-acrylic-letter-clamp.md](0168-acrylic-letter-clamp.md) |

| Restore catalog publication after Bus Print title failures | [0169-restore-catalog-publication.md](0169-restore-catalog-publication.md) |

| Compare side-mounted dovetail guides | [0170-acrylic-side-dovetail.md](0170-acrylic-side-dovetail.md) |

| Insert the acrylic clamp bridge vertically | [0174-acrylic-vertical-bridge.md](0174-acrylic-vertical-bridge.md) |

| Print the MFT corner bracket flat without supports | [0175-mft-support-free-corner.md](0175-mft-support-free-corner.md) |

| Add a straight MFT right support | [0176-mft-right-support.md](0176-mft-right-support.md) |

| Retain inward-inserted acrylic jaws | [0177-acrylic-inward-jaw-stop.md](0177-acrylic-inward-jaw-stop.md) |

| Park the acrylic letter clamp owner | [0179-park-acrylic-letter-clamp.md](0179-park-acrylic-letter-clamp.md) |

| Add a removable MFT rail fence | [0178-mft-rail-fence.md](0178-mft-rail-fence.md) |
| Refresh DEV inventory when parking a model | [0180-parked-model-publication.md](0180-parked-model-publication.md) |

| Prepare complete assembly release packages from MAIN | [0182-release-assemblies.md](0182-release-assemblies.md) |

| Prepare a model release from an explicit owner request | [0183-manual-release-preview.md](0183-manual-release-preview.md) |

| License catalog designs separately from repository software | [0185-model-and-software-licenses.md](0185-model-and-software-licenses.md) |

| Append explicitly selected model versions to the release branch | [0184-production-release-publisher.md](0184-production-release-publisher.md) |

| Let the owner publish an individual CAD model version | [0186-manual-model-publication.md](0186-manual-model-publication.md) |

| Show published model versions on catalog pages | [0187-catalog-release-navigation.md](0187-catalog-release-navigation.md) |

| Configure exports and views for individual family targets | [0189-variant-exports.md](0189-variant-exports.md) |

| Distribute a published model version as a permanent ZIP | [0188-release-zip-distribution.md](0188-release-zip-distribution.md) |

| Deliver the ZIP and refresh Pages after a confirmed model release | [0190-automatic-release-delivery.md](0190-automatic-release-delivery.md) |

| Show the applicable design policy on model pages and release packages | [0191-release-license-presentation.md](0191-release-license-presentation.md) |

| Support the lowered MFT fence from the outside | [0192-mft-cut-line-support.md](0192-mft-cut-line-support.md) |

| Own and export individual MFT family parts | [0193-mft-family-parts.md](0193-mft-family-parts.md) |

| Integrate independent Pages renderers and static publication | [0195-independent-pages-integration.md](0195-independent-pages-integration.md) |

| Reconcile temporary branches safely | [0196-branch-cleanup-reconciliation.md](0196-branch-cleanup-reconciliation.md) |

| Restore independent Pages delivery and review retirement | [0197-pages-delivery-repair.md](0197-pages-delivery-repair.md) |

| Concise model descriptions and license labels | [0199-compact-model-license.md](0199-compact-model-license.md) |

| Organize the MFT into physical subassemblies | [0200-mft-assembly-hierarchy.md](0200-mft-assembly-hierarchy.md) |

| Remove obsolete MFT owner directories | [0201-retire-mft-owner-stubs.md](0201-retire-mft-owner-stubs.md) |

| Fit wooden fences to the MFT edges | [0204-mft-wood-fence.md](0204-mft-wood-fence.md) |
| Align workflow ownership, checkout and documentation | [0205-workflow-architecture-audit.md](0205-workflow-architecture-audit.md) |

| Fetch only the current Pages tree for trusted writes | [0207-pages-writer-tip-checkout.md](0207-pages-writer-tip-checkout.md) |

| Retrieve build ancestry without unrelated CAD blobs | [0208-pages-build-proof-filter.md](0208-pages-build-proof-filter.md) |

| Retrieve the current generated tree for ordinary CAD publication | [0209-build-writer-tip-checkout.md](0209-build-writer-tip-checkout.md) |

| Fetch only the scopes required by ordinary CAD publication | [0210-build-writer-scope-checkout.md](0210-build-writer-scope-checkout.md) |

| Refresh CAD scheduling hints for all 82 S159 cases | [0211-refresh-s159-scheduling-weights.md](0211-refresh-s159-scheduling-weights.md) |

| Verify fixed products without artificial parameter edits | [0212-fixed-product-verification.md](0212-fixed-product-verification.md) |

| Publish the TEST preview and index together | [0213-atomic-test-publication.md](0213-atomic-test-publication.md) |

| Keep purchased HUB75 panel dimensions fixed | [0214-fixed-hub75-panel.md](0214-fixed-hub75-panel.md) |

| Reuse complete CAD evidence for isolated Pages edits | [0215-pages-only-proof-reuse.md](0215-pages-only-proof-reuse.md) |

| Keep the installed MFT worktop thickness fixed | [0216-fixed-mft-assembly-stock.md](0216-fixed-mft-assembly-stock.md) |

| Expose only useful BusPrint document inputs | [0217-busprint-product-inputs.md](0217-busprint-product-inputs.md) |
| Reuse linked STEP comparisons after independent profile checks | [0218-profile-aware-reference-reuse.md](0218-profile-aware-reference-reuse.md) |

| Self-clamping guide rail square | [0220-guide-rail-square.md](0220-guide-rail-square.md) |

| Render model descriptions without repeating CAD work | [0221-presentation-only-review.md](0221-presentation-only-review.md) |

| Show named configurations in model images | [0222-configuration-snapshots.md](0222-configuration-snapshots.md) |


| Integrate the wooden MFT fence and activate Guide Rail Square | [0224-integrate-mft-fence-and-activate-square.md](0224-integrate-mft-fence-and-activate-square.md) |

| Retire inactive working branches without losing commits | [0226-retire-inactive-branches.md](0226-retire-inactive-branches.md) |

| Serialize branch cleanup writers | [0227-serialize-branch-cleanup.md](0227-serialize-branch-cleanup.md) |

| Consolidate documentation ownership | [0228-documentation-ownership.md](0228-documentation-ownership.md) |
