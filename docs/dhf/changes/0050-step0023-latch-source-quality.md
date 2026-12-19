# Change 0050 — Latch model source quality

Step0023, [issue #272](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/272), follow-up to step0021 and related to #133.

| Field | Value |
| --- | --- |
| Status | Accepted on DEV (historical scope) |

## Objective

Make Latch authoring reflect physical ownership and mechanical datums.

## Previous situation and problem

Construction responsibilities were mixed and radial rivet profiles duplicated; developed pin locations were difficult to trace.

## Implemented changes

Assigned foot/spring/rivet to Base, folded handle/hinge pin to Handle and folded bail/pivot rivets to Bail; shared signed radial rivet profile. Derived developed stations from accepted dimensions and bend allowances; retained source-derived 25-degree fold/lobe data. Used public Rectangle2D. No declared consumer found.

## Verification method

Compared unchanged body builders and rivet sections; derived positions agree within 7.105427357601002e-15 mm. Ran independent eight-body STEP, three group checks, four flat developments, nominal reopen and LA-01–LA-05.

## Verification results

Both structural and dimension-driven candidates passed, each 10.06 s CAD; pipeline 22.21 / 20.26 s. Exact final merged tree identical; permanent gates passed with no automatic model selection.

## Deviations and limitations

Runner samples do not demonstrate overall speedup. Locking-spring open-path capability remains upstream #138. Fixed geometry does not establish loaded behavior.

## Conclusion and acceptance

Accepted on DEV at `8705c653fdf986b98a5517333c721608aa4ce502` through [PR #273](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/273). Public Latch, three groups, transforms and geometry retained.

## Remaining work

Keep existing spring construction until capability is demonstrated; later Changes 0075–0077 are distinct.

## Evidence

Historical runs: [48291608887](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48291608887), [48292271476](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48292271476), [48292564297](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48292564297), [48292582954](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48292582954). See the [accepted delivery review](../history/reviews/step0023-latch-source-quality.md) for the detailed gate table.

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/67e34ea8a984a54153b3db7a776258fb3e160a9c/docs/dhf/changes/0050-step0023-latch-source-quality.md) preserves the complete original decisions, requirements and evidence. Results above are drawn from that record and the accepted delivery review. No historical tests were rerun.

## Original acceptance contract

The following historical scope and requirements are retained; they are not new implementation instructions.

### Objective

Make the Latch a readable example of CBPF model authoring. Keep the public assembly and three existing rigid component definitions. Place body construction with its owning component, put build methods first, explain the datums and manufacturing sequence, and remove avoidable duplicate geometry.

### Scope and design impact

Source refactoring only. Preserve the public Latch constructor, group names and transforms, sheet operation order, physical bodies, material choices and fixed geometry. No editable inputs, new component definitions, changed reference files, verification tolerances, upstream pin, process flags, shared CI or publication. Keep the original source-derived coordinates unless equivalent construction is demonstrated.

### Checkpoints

1. Inspect accepted source, exact S128 decorator implementation, ownership and consumer dependencies.
2. Refactor private methods and duplicated rivet profile. Explain developed coordinates and named shared dimensions. Review the diff against the previous authoring operations.
3. Full focused Latch qualification against LA-01–LA-05, including eight independent STEP matches, four flat developments and saved reopen. Qualify affected consumers if identified.
4. Review the source as an engineer unfamiliar with the implementation, then integrate only through the established merge policy and retain exact evidence.

### Acceptance

- Three original group definitions, eight physical bodies, unchanged group frames and materials, four flat developments, zero editable inputs; all existing LA-01–LA-05 limits in the owner verification specification must pass.
- Each physical body constructor belongs to its functional group; high-level methods precede implementation details; one shared rivet profile; no new public helper API.
- Code documents local frames, sheet dimensions, bend sequence and source-derived coordinates. No unverified geometry simplification.
- Independent expected YAML and reference blobs remain byte-identical. Full selected owner qualification and applicable DEV gates succeed at the exact candidate revision.
