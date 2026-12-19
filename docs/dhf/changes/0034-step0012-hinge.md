# Change 0034 — Hinge verification specification

Catalog step0012, issue #217. Authorized 2026-12-09.

| Field | Value |
| --- | --- |
| Status | Accepted on DEV (historical scope) |

## Objective

Verify the fixed hinge's supported joint motion without artificial dimensions.

## Previous situation and problem

The hinge has no user dimensions; generic parameter edits would not represent its actual design behavior.

## Implemented changes

Documented independent leaf geometry, joint frames, angle states, clamped requests, edited reopen and restoration. Preserved original source and YAML expectations.

## Verification method

Integrated plate/cylinder overlap and transformed corners independently; checked six drives, two clamped requests, 90-degree reopen and 60-degree restoration.

## Verification results

Independent volume 5576.406766230662 mm³ per leaf; regression 1.04 s CAD / 19.63 s pipeline, full 1.28 / 21.03 s, both passed six drives and reopen. Joint phase 0.19 / 0.22 s. Permanent checks did not rebuild owner.

## Deviations and limitations

Focused mode requires Python parameter tests and was not used. Discrete states do not prove continuous collision-free travel, physical fit or strength. Only the 90-degree edit was reopened.

## Conclusion and acceptance

Accepted through [PR #218](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/218) at `10e2fea427f4202e8864ecf86ecaf87277778b2e` for the stated motion contract.

## Remaining work

Retain fixed-product method; investigate orchestration only if measured cost warrants it.

## Evidence

Historical runs: [48250530355](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48250530355), [48250677511](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48250677511), [48250823217](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48250823217), [48250834861](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48250834861). See the [accepted delivery review](../history/reviews/step0012-hinge.md) for the detailed gate table.

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/481dfbc31997c1478d32812071e75e9004e3bf42/docs/dhf/changes/0034-step0012-hinge.md) preserves the complete original decisions, requirements and evidence. Results above are drawn from that record and the accepted delivery review. No historical tests were rerun.

## Original acceptance contract

The following historical scope and requirements are retained; they are not new implementation instructions.

### Objective

Review Hinge using the accepted verification specification convention.
Preserve the complete joint-motion test, including persistence and limits.

### Acceptance

- Preserve CAD source, supplied JSON/SC, all YAML expectations and limits.
- Independently derive leaf union volume and transforms at 0, 60, 90
  and 180 degrees; match all existing expected bounds.
- Document nominal pose, actual joint checks, all six drive requests,
  save/reopen, restore, test functions and mode behavior.
- Do not invent parameter tests. Full and regression use the same
  model-owned joint_motion sequence; no generic runner changes.
- Select only hinge on the work branch; retain process:false on DEV.
- Regression and full pass on S128 before governed merge; check
  permanent DEV gates and record the retrospective.
- No publication, MAIN, EXP or shared infrastructure changes.
