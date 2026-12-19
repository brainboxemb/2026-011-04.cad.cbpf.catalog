# Step0047 — Acrylic Letter Clamp WIP delivery

## Objective

Publish the verified top-guide clamp concept with an open centre for the acrylic letter and separate jaws, while retaining unfinished fit and rounding work as explicit limitations.

## Previous situation and problem

Early lower shelves obstructed the opening. Successive taper, guide and edge-rounding trials did not all produce the intended geometry. The design required review before physical production.

## Implemented changes

Developed the open frame and opposing jaws with a separate wooden reference. Replaced the provisional all-face taper with selected-face Draft and used applied patterns and reflection for the guides. The maintainer later requested the accepted CBPF S159 dependency; the delivery changed the pin without altering the accepted model geometry or limits. Side-guide prototypes were excluded.

## Verification method

Used the independent CadQuery reference, solid and intersection checks, sampled insertion positions and actual SolidCraft count, ratio and land changes with saved reopens. Repeated the full catalog check for dependency changes; verified the actual TEST delivery and the normal DEV and MAIN gates.

## Verification results

| Check | Result |
| --- | --- |
| S157 count/edit and reopen [49093594686](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49093594686) | Passed, 16.71 s CAD / 31.09 s pipeline |
| Six edits and reopens [49093968474](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49093968474) | Passed, 30.74 s CAD / 46.27 s pipeline |
| S157 full catalog [49137456428](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49137456428) | 64 cases passed, 443.49 s CAD / 461.26 s pipeline |
| S159 full candidate [49138723676](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49138723676) | 64 cases passed; TEST published and deployed |
| S159 permanent DEV | Ordinary and independent passed |
| MAIN promotion [#475](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/475) | Accepted |

The independent reference checked five valid solids, ten zero pairwise intersections and eight sampled insertion positions for the tested design states.

## Deviations and limitations

Early all-edge rounding failed. Sampled insertion does not establish a continuous collision-free sweep, physical printed fit, final retention or arbitrary parameter combinations. Initial TEST inventory failure after BusPrint addition required complete selection. Different dependency and runner samples do not establish a speedup.

## Conclusion and acceptance

Accepted as WIP/Low through [#457](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/457) at DEV `6c92a0cd4047f73980dadda2e08f66db3a7409d5` and MAIN [#475](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/475) at `288b801ad4ec0bdd48eabb28bc004b646cd51992`. Historical delivery was subsequently parked by separate Changes 0179 and 0180. This review records the delivered design at that revision, not a current release or authorization to produce it.

## Remaining work

Retain the independent historical design and review the alternate guide, final edge treatment and actual retention and fit under [#455](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/455) before resuming the model.

## Evidence

[Change 0168](../../changes/0168-acrylic-letter-clamp.md); TEST writer [49139695198](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49139695198) and deployment [49139901042](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49139901042). Permanent DEV ordinary [49148258448](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49148258448), independent [49148269032](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49148269032) and MAIN candidate [49148299424](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49148299424). Parking: [Change 0179](../../changes/0179-park-acrylic-letter-clamp.md) and [Change 0180](../../changes/0180-parked-model-publication.md).

This review was reconstructed on 2026-12-19 from the accepted Change records and original PRs. Selected run metadata was checked against GitHub; detailed historical measurements are from the retained evidence. Historical tests were not rerun. [Source record snapshot](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/tree/d466185417c1631e5f96ccdd83e5633f067c93d7/docs/dhf/changes).
