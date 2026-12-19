# Change 0054 — Simple MFT assembly source quality

Step0027, #284.

| Field | Value |
| --- | --- |
| Status | Accepted on DEV (historical scope) |

## Objective

Clarify assembly installation and verify actual installed geometry after each root edit.

## Previous situation and problem

Original specification overstated edited placement and interference coverage; physical groups and datums were difficult to follow.

## Implemented changes

Grouped installation into five methods with named datums, rail-owned dimensions and explicit fixed worktop instance dimensions. Preserved eleven bodies and linked definitions. Added complete edited frame, envelope and interference checks to the original four root edits. Clarified 40/40/21 rail openings and historical 17-opening delta.

## Verification method

Checked independent original profiles, volumes, bores, logo, nominal/reopen and four edited states; retained immutable seven-body STEP. Compared source-only and final candidates.

## Verification results

Source-only passed four edits in 64.17 s CAD / 75.97 s pipeline; final passed expanded coverage in 51.97 / 65.41 s. STEP import 6.86 / 5.23 s; interference calls increased from two to six (1.88 / 4.02 s). Exact final tree merged; permanent gates passed with no automatic CAD owner.

## Deviations and limitations

Coverage gap discovered after first run required second full candidate. Different runners and changed test inventory prevent causal performance comparison. Individual edited states were not reopened. No manufacturing or physical fit proof.

## Conclusion and acceptance

Accepted on DEV at `0dcfa839844ee9fa31f2f3d749f5a65d998f7a1d` through [PR #285](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/285). Source and actual edited coverage improved; no controlled speedup.

## Remaining work

Review repeated fixed-component verification and historical STEP cost against independent requirements. Later geometry/presentation and current performance observations belong to separate reviews.

## Evidence

Historical runs: [48313864462](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48313864462), [48314313135](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48314313135), [48314675656](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48314675656), [48314693016](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48314693016). See the [accepted delivery review](../history/reviews/step0027-simple-mft-assembly-quality.md) for the detailed gate table.

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/b2437a0fca83d9dcddab47ef646480becc3dd70a/docs/dhf/changes/0054-step0027-simple-mft-assembly-quality.md) preserves the complete original decisions, requirements and evidence. Results above are drawn from that record and the accepted delivery review. No historical tests were rerun.

## Original acceptance contract

The following historical scope and requirements are retained; they are not new implementation instructions.

### Objective

Make the assembly read as the installation of a work surface, guide, rails,
corner fittings and bench dog. Name the placement datums, reuse rail-owned
section dimensions and make the worktop layout explicit at its instance.
Correct obsolete length-driven rail documentation and review verification
cost without weakening the physical acceptance.

### Scope and acceptance

- Preserve 11 closed bodies, two root inputs, all occurrence names,
  exact nominal and edited poses, material, linked rail/insert definitions,
  independent geometry and interference limits.
- Full exact owner qualification: guide length 800/820/800 and thickness
  18/20/18; 40/40/21 complete rail openings and both asymmetric corner
  interfaces. Retain the immutable seven-body historical STEP, independent
  profiles, explicit 17-opening historical left-rail delta and installed
  dog logo/volume evidence. No tolerance changes.
- No changes to reusable component geometry, native API, pin, process flags,
  publication, shared verification infrastructure or physical design.
- Review per-operation cost; avoid duplicated verification only when the
  same independent design evidence is preserved.

### Checkpoints

Source and contract review; source/documentation refactor; full qualification;
policy integration, permanent gates and retrospective.
