# i006 — Exact workflow checkout and independent publication

## Objective

Reduce unnecessary Git retrieval and separate independent rendering from trusted publication while preserving source identity and existing CAD/release gates.

## Previous situation and problem

Workflows retrieved more history than necessary, duplicated policy and downloaded historical CAD fallback even when a current preview existed. The trusted publisher also had substantial Git costs.

## Implemented changes

Made checkouts exact and shallow initially; retrieved only required ancestry. Validated current TEST evidence before requesting fallback. Moved evidence and release policy into existing Python modules, keeping workflow permissions and the independent publisher unchanged. Adapted EXP separately.

## Verification method

Audited the YAML, ran real Git fixtures and module tests, verified ordinary and independent DEV, MAIN promotion and EXP gates, then exercised successful and deliberately failed live TEST reviews. Compared actual before/after Git tree IDs for sibling-scope isolation.

## Verification results

Successful TEST source retrieval fell from 26.85 s to 1.39 s in two observed runs. Ordinary DEV CAD took 147.12 s; full DEV 367.34 s; MAIN ordinary 186.48 s. The trusted MAIN publication command took 58.61 s. The full DEV result exceeded the 240 s plan goal. The observed checkout reduction does not prove a system-wide speedup.

## Deviations and limitations

Different runner conditions prevent a controlled timing comparison. An outdated EXP renderer was correctly refused after its branch advanced. The initial retrospective PR accidentally selected the entire catalog; the branch-specific request was corrected. EXP needed additional documentation corrections. Active labor was not measured.

## Conclusion and acceptance

Changes 0205 and 0206 were accepted on DEV, MAIN and EXP on 17 December 2026. Live TEST fallback and isolation were demonstrated; the overall performance objective was not achieved. The publication architecture was accepted, not a model release.

## Remaining work

Later observation (19 December 2026): run 50465242820 took 492 s end-to-end, including 399.61 s CAD and 413.00 s build pipeline. All 34 owners and 82 targets were selected because the build module still declares impact: models. Snapshot changes therefore cause full CAD qualification. Under #10, separate dependency-based selection from full-catalog performance; require equivalent measured before/after results. No corrective implementation is accepted here.

## Evidence

| Lane | Accepted integration | Exact implementation revision | Toolchain |
| --- | --- | --- | --- |
| DEV | [#539](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/539) | `720cfb21e1bf3effc59ff15be7f8a40e3dc1ecac` | CBPF S159 |
| MAIN | [#541](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/541) | `897ead551690a93186a8eeca5b5a9546f219310b` | CBPF S159 |
| EXP | [#540](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/540) | `317418c37f1ae95ce6b925518d602c1773128435` | CBPF S121; SolidCraft 0.57.0 |
| EXP documentation closure | [#542](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/542) | `60e61fac8a784d445c0e6032c5b07afd35cfddb2` | unchanged |

| Gate | Run | Cases / profile | CAD (s) | Pipeline (s) |
| --- | --- | --- | ---: | ---: |
| DEV final module candidate | [50114432840](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50114432840) | 219 CI + 131 Pages tests; no CAD | — | — |
| DEV ordinary | [50114807619](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50114807619) | 82 baseline | 147.12 | 163.27 |
| DEV independent | [50114844379](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50114844379) | 82 full | 367.34 | 380.48 |
| MAIN promotion candidate | [50116579761](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50116579761) | 82 baseline; exact DEV full proof reused | 151.79 | 167.73 |
| MAIN ordinary | [50117698736](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50117698736) | 82 baseline | 186.48 | 202.91 |
| EXP candidate | [50116468753](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50116468753) | 1 full | 4.94 | 22.92 |
| EXP permanent | [50116828828](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50116828828) | 1 full | 5.64 | 21.35 |
| EXP documentation candidate | [50118570142](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50118570142) | 1 full | 4.35 | 20.22 |
| EXP documentation permanent | [50118885093](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50118885093) | 1 full | 4.94 | 19.09 |

| Pages gate | Run | Result |
| --- | --- | --- |
| DEV candidate Pages | [50114432997](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50114432997) and [50114432854](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50114432854) | Read-only preview and independent render passed |
| DEV permanent | [50115698953](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50115698953) | Exact DEV receipt; build `cc053288bf4c7bdfef16b8f86f8a92e59962c4f1` |
| MAIN promotion preview | [50116579798](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50116579798) | Read-only passed |
| MAIN permanent | [50118730818](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50118730818) | 382 static files; exact MAIN renderer and CAD source |
| MAIN trusted publication | [50118877124](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50118877124) | Published `1d8f69b4135c7c72c432f52071aaa9943b0e8c0e` |
| EXP candidate pilot | [50116468815](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50116468815) | 26 scope tests, 38 static files |
| EXP permanent | [50117102862](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50117102862) | Published `e52b0254992ce540d36e4b8b4cb4e19613ba43ad` |
| EXP documentation pilot | [50118570190](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50118570190) | Read-only passed |
| EXP final permanent | [50119138724](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50119138724) | Published `532f0665ac1b6374e39c8cbbf92bd034ef2b2915` |

| Operation | Measured seconds | Evidence |
| --- | ---: | --- |
| Old TEST renderer all-refs fetch | 26.85 | [50003400795](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50003400795) |
| New successful TEST exact SHA fetch | 0.69 | [50010601637](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50010601637) |
| Same TEST renderer required source ancestry | 0.70 | [50010601637](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50010601637) |
| New failed-generation TEST SHA fetch + ancestry | 0.97 + 0.84 | [50113552836](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50113552836) |
| Permanent DEV exact SHA fetch + ancestry | 0.65 + 0.67 | [50115698953](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50115698953) |
| Permanent EXP exact SHA fetch + ancestry | 0.82 + 0.64 | [50117102862](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50117102862) |
| Trusted MAIN publication command, including authorization and Git work | 58.61 | [50118877124](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50118877124) |

The [original delivery record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/df53812f8bca0f4ae52f8bbe5e5c8a2a7ebdf8b1/docs/dhf/history/reviews/i006-workflow-architecture.md) retains the exact revisions, detailed checks, original chronology and follow-up evidence. This review was rewritten on 2026-12-19 from that record; no historical tests were rerun.
