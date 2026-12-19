# Change 0229 — Remove obsolete model documentation pointers

| Field | Value |
| --- | --- |
| Status | Accepted on MAIN, 19 December 2026 |
| Decision | Continue the maintainer's documentation cleanup |
| Base | `cb81c1e8c97f588560c657d264c3910e989c7af5` |
| Dependency | Change 0228 |

## Objective and problem

Keep the current model requirements beside the model and historical verification in DHF. Nineteen model-local Markdown files contain only pointers to relocated records. The MFT corner pointer has two broken links; its current subassembly contract also has an incorrect relative path. The historical S58 process-reuse study is still in the active build module.

## Requirements

| ID | Before | Required result |
| --- | --- | --- |
| R1 | Model-local historical pointer files | Remove the nineteen pointers; link the actual historical records from the current requirements. |
| R2 | Wrong MFT corner link depth | Resolve the existing subassembly contract and retained original report. |
| R3 | Historical process study in modules/build | Move the original study to DHF history without changing its bytes. |
| R4 | Retired paths may still appear in maintained links | Check tracked Markdown for links to removed paths and check current model-document links. |
| R5 | Some source and verification instructions risk being lost during consolidation | Keep applicable explicit engineering rules in their controlling guide or skill. |

## Verification and rollout

Compare every removed pointer with the retained original and the current contract. Verify link targets and preserve independent requirements, reference bytes and expected results. Run the existing focused CI tests with no model build, then apply the normal permanent gates. Do not change CAD, release semantics, verification criteria or workflow selection policy. A historical Git URL may still refer to the old path at its exact revision. Record legacy unresolved links separately from current instructions.

Rollback: restore the previous files and references through the normal PR integration policy. No history is deleted.

## Implementation record

Removed all nineteen verified pointer files, retained their canonical historical records, and linked the original cabinet requirements and Wall Hook history directly. Corrected the MFT subassembly and insert references after their relocation, and replaced the outdated installed asymmetric bracket description with the current standard stations already required in MA-04. The former S58/S59 study is moved by identical Git blob. The existing documentation tests now also check all current model Markdown links and reject the three obsolete redirect headings. No independent expected values, geometry, runtime or selection policy changed.

The first complete current-model link test (run 50515035766) detected five invalid links: four to the retired pointers and one to the renamed HUB75 tube component. The Sheet Metal Bracket REFERENCE.md was itself an S107 migration work log with obsolete activation instructions. Move that log to the model's DHF history, link it from the real reference inventory, link the current coupler contract, and correct the tube filename. No historical reference bytes changed.

## Acceptance

The final candidate passed 237 tests; all 96 current model Markdown files passed local link checks. Ordinary and independent full DEV passed 84/84 CAD cases each, with unchanged non-Markdown model blobs. The DEV renderer and exact publication passed. See the [combined engineering review](../history/reviews/change0228-0229-documentation-cleanup.md). MAIN promotion #620 merged. Permanent MAIN passed all 791 reported software tests and all 84 CAD cases in run 50517147228. The MAIN renderer (50517697235) and trusted publisher (50517779943) passed; the publication receipt identifies the exact accepted source. All five requirements are met.
