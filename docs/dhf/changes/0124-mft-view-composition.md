# Change 0124 — MFT assembly view composition

| Field | Value |
| --- | --- |
| Status | Accepted on DEV (historical scope) |

## Objective

Improve visibility of both MFT corner sets and guide/dog in the existing exploded view.

## Previous situation and problem

First image hid far corner hardware and projected guide/dog over the top.

## Implemented changes

Spread rails and hardware laterally, moved guide right above extension and dog forward, lowered camera elevation; retained eleven targets and ordinary cameras.

## Verification method

Full MA-01–06, four edits, exact updated displacements and displayed/restored geometry, unchanged physical transforms/BOM and interference; inspected durable PNG and ordinary artifacts.

## Verification results

Candidate 44.59 s CAD / 60.27 s pipeline; permanent full 53.37 / 68.63 s. Actual PNG `7d80523b123db3ada8f69d826cdfb50aee678340` in build `c53389723d8d82169da1e88cfe877ed34118d48b`; four ordinary PNG and STEP identities unchanged.

## Deviations and limitations

Visual goal only partly met: far corner occluded and dog projects over top. No final visual approval or controlled speed gain.

## Conclusion and acceptance

Technically accepted via [#395](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/395) at `911c4311d2ecc9827bad7b8ea129cd51af598c7b`; visual correction remains.

## Remaining work

Target remaining projection issues in 0125, without renderer or geometry changes.

## Evidence

Historical runs: [48581037223](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48581037223), [48581468677](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48581468677), [48581491049](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48581491049), [48581473860](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48581473860).

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/9b6d3c98bb052432e6e514c005df94b200d8642d/docs/dhf/changes/0124-mft-view-composition.md) preserves the complete original decisions, requirements, measurements and evidence. Results above are drawn from that record. No historical tests were rerun.

## Original acceptance contract

The following original scope and requirements are retained as historical conditions, not new implementation instructions.

Follow-up to #45 and Change 0119/0120, in the same presentation workstream as #40. DEV base `32811c118a575a00fd900fdaeb5229db68178425`. Exact CBPF S128 `18dfc7c33ce0191dc572619cb4c41fbc374efb17`, SolidCraft 0.57.0. The pinned model-authoring guide, components.with-exploded-view, executable exploded_views example and backend presentation specification establish fixed world offsets on the final assembly.

### Objective and limits

The actual first MFT exploded PNG shows the worktop and extension separation but hides the far corner set and overlaps the guide/dog with the top. Improve visibility by spreading the rails and corner hardware laterally, placing the guide to the right above the extension and the dog forward, and using a lower camera elevation. Keep the existing eleven exact occurrence targets and one named presentation. Physical geometry, parameters, references, materials, BOM, ordinary cameras and renderer remain unchanged.

### Acceptance

- Full MFT MA-01–MA-06, all four existing edits, independent profiles and original references. Check the exact eleven updated displacements and every displayed/restored body envelope, physical transforms, BOM and complete interference. No new parameter transaction.
- Existing four ordinary PNG and physical STEP blob identities remain unchanged if deterministic. Actual exploded image must improve visibility of both corner sets and guide/dog; inspect generated durable output and gallery provenance before claiming visual acceptance.
- Exact candidate green, predecessor 0123 permanent gates pass before governed integration. No PR publication, new API or infrastructure.
