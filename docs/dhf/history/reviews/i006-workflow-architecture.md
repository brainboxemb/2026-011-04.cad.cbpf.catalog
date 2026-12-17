# i006 — Exact workflow checkout and independent publication

**Acceptance date:** 2026-12-17. **Scope:** Changes 0205 (DEV/MAIN) and 0206 (EXP), controlling issue [#538](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/538).

## 1. Outcome and boundaries

The workflow audit has been implemented and accepted on all three permanent lanes. All original CAD, promotion, release authorization and independent publication gates remain in force. The TEST renderer skips both historical CAD downloads when a current preview exists. An actual failed generation retained an earlier preview with its true source revision. The trusted MAIN writer continues to install independently rendered static packages, never candidate CAD or Hugo.

This delivery changes infrastructure, not model geometry or dependency pins. No experimental or production model release was requested or published as part of this verification. Physical MFT fit and approval remain outside this infrastructure review (#537).

| Lane | Accepted integration | Exact implementation revision | Toolchain |
| --- | --- | --- | --- |
| DEV | [#539](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/539) | `720cfb21e1bf3effc59ff15be7f8a40e3dc1ecac` | CBPF S159 |
| MAIN | [#541](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/541) | `897ead551690a93186a8eeca5b5a9546f219310b` | CBPF S159 |
| EXP | [#540](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/540) | `317418c37f1ae95ce6b925518d602c1773128435` | CBPF S121; SolidCraft 0.57.0 |
| EXP documentation closure | [#542](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/542) | `60e61fac8a784d445c0e6032c5b07afd35cfddb2` | unchanged |

DEV/MAIN models and root dependency configuration are unchanged between the audit base and accepted source. EXP retains the historical Bolted Flange selection and its explicit release request contract. EXP was adapted from its own base, not merged from a different permanent lane. All integrations used the repository's /merge policy.

## 2. Implementation ownership and audit

| Responsibility | Change | Independent evidence |
| --- | --- | --- |
| Initial checkouts | Every DEV/MAIN checkout (23 across ten workflow files) and EXP checkout (16 across five files) explicitly sets ref, depth 1, no tags and credential policy. | YAML source audit and workflow tests; no depth-0 checkout remains. |
| Source ancestry | CI and Pages restore exact required commit history instead of every branch and tag. | Real Git fixtures with unrelated refs, source dates, shallow history refusal and ancestor proof. |
| TEST fallback | The Pages adapter validates candidate evidence before requesting prior CAD. | Current, stale, unavailable and internal-only tests; successful and deliberately failed live review. |
| Workflow responsibilities | CI evidence paths and release preparation/output/summary policy moved to Python. | CI and release unit tests preserve path inventories, identities, refusal cases and existing write permissions. |
| Branch cleanup | Explicit source identity and existing lease-protected cleanup reused on EXP. | Permanent cleanup runs and tests. |
| Documentation | Architecture, workflow inventory, CI manual and instructions describe the active routes. | Final EXP Markdown-only correction #542 after finding residual historical central-renderer descriptions. |

YAML retains event conditions, permissions, setup, artifact transport and one
short pre-checkout qualification input guard. EXP's obsolete rolling TEST writer
remains disabled for historical compatibility. Current DEV TEST is not routed
through it. All existing release authority checks remain in effect. Exact
ancestry can still require substantial history for some operations; shallow
initial checkout is not equivalent to removing historical proof.

## 3. Exact acceptance evidence

CAD build and verification time measures the container batch. Total build
pipeline time includes runtime preparation and finalization; neither is full
job or publication time. Independent DEV and ordinary DEV runs overlap.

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

The DEV/MAIN ordinary, independent and promotion runs exercised all six software
modules (13 cleanup, 340 build, 219 CI, 23 merge policy, 131 Pages, 6 retained
TEST-publication tests: 732 test executions). EXP runs exercised its five
modules (13, 316, 150, 22 and 87: 588 test executions). These totals are per
run, not distinct project-wide test counts. The independent full DEV evidence
artifact 17145840938 matches the exact DEV source. The promotion log explicitly
records `exact-dev-full-qualification`; the baseline is not a reduced
unverified gate. The stable ordinary run passed after integration.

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

The actual MAIN receipt identifies renderer/source
`897ead551690a93186a8eeca5b5a9546f219310b` and generated build
`ad97391fa48dac6f9572a39356c3fc3a3280324e`.
The actual EXP final receipt identifies renderer/source
`60e61fac8a784d445c0e6032c5b07afd35cfddb2` and generated build
`391cef51cba0f79ccc4d76e742681b6dd0fbdd50`.
These are published Git records, not inferred from green CI alone.

## 4. Live TEST proof and isolation

Successful run [50010601637](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50010601637) used the unchanged Bolted Flange at
`b31e844d2d19939f1baffba583e07a7cc3878c34`. Both fallback checkouts skipped;
the published preview was current. In the draft PR an explicit temporary
RuntimeError then failed generation in [50113552836](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50113552836). Both fallback
checkouts ran, the renderer and trusted publication [50113852189](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50113852189)
succeeded, and the published review was stale with the earlier built source,
not the failing source. Its CAD directory Git tree stayed
`590da893ff29e19e25e6c24c61c9ef4df189d907`.
The entire non-TEST website tree was identical before and after the proof.

The injected failure was removed before integration. The accepted PR diff
contained zero CAD model files. DEV-only fallback and no-preview cases have
unit coverage rather than separate live experiments.

For EXP build `e571ff4a31bab50ea7924fb6a8f43388e877b09b` all sibling
root entries matched its parent. EXP website commits
`e52b0254992ce540d36e4b8b4cb4e19613ba43ad` and
`532f0665ac1b6374e39c8cbbf92bd034ef2b2915` each changed only the exp
root tree. MAIN build `ad97391fa48dac6f9572a39356c3fc3a3280324e`
preserved every other generated root. MAIN website commit
`1d8f69b4135c7c72c432f52071aaa9943b0e8c0e` preserved DEV, EXP, TEST,
.nojekyll and CNAME. These comparisons use actual before/after Git tree IDs.

## 5. Measured performance

| Operation | Measured seconds | Evidence |
| --- | ---: | --- |
| Old TEST renderer all-refs fetch | 26.85 | [50003400795](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50003400795) |
| New successful TEST exact SHA fetch | 0.69 | [50010601637](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50010601637) |
| Same TEST renderer required source ancestry | 0.70 | [50010601637](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50010601637) |
| New failed-generation TEST SHA fetch + ancestry | 0.97 + 0.84 | [50113552836](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50113552836) |
| Permanent DEV exact SHA fetch + ancestry | 0.65 + 0.67 | [50115698953](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50115698953) |
| Permanent EXP exact SHA fetch + ancestry | 0.82 + 0.64 | [50117102862](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50117102862) |
| Trusted MAIN publication command, including authorization and Git work | 58.61 | [50118877124](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50118877124) |

The measured successful TEST source retrieval fell from 26.85 to 1.39 seconds
(approximately 95% less). This compares individual observed stages on
different runners and candidate contents; it is not a controlled paired
benchmark and does not establish a whole-pipeline speedup. The old TEST job
also materialized both fallback scopes; the successful new job skips them.

The trusted writer remains a material cost. Its disposable Git repository
fetches the generated Pages branch history and required source/build ancestry.
The renderer optimization does not remove this cost. Measure and optimize
that writer separately without weakening freshness, sibling isolation,
ordering or fast-forward push checks. No target is claimed for a future change.

## 6. Errors, repeated work and chronology

- The initial audit found ten DEV/MAIN workflow files with all-ref history
  retrieval and duplicated policy. The targeted source-history approach from
  historical #479 was adapted to the independent renderer rather than merged.
- Multiple candidate checkpoints rechecked actual Pages rendering after
  policy and evidence-inventory edits. The explicit failed CAD diagnostic was
  intentional and retained as evidence, not an accepted model modification.
- EXP transfer required separate compatibility commits because its historical
  modules differ. A combined connector operation exceeded its tool-call
  limit; the work was split into bounded commits and the already-created
  commit ref update resumed rather than rewriting the branch.
- EXP's initial accepted implementation still contained old central-assembly
  text in the manual and agent instructions. #542 corrected it without changing
  code or pins. Its ordinary verification repeated the existing one-owner
  request, as required by the lane's persistent selection.
- MAIN's activation requested independent renderer refreshes. EXP advanced
  while one older renderer package was being published. Run
  [50118844106](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50118844106) refused it with `renderer ref moved`. This was a real
  failed publication attempt and the correct freshness outcome; the new
  EXP source was subsequently built, rendered and published successfully.
  It was not retried with a weakened check.
- The first retrospective PR inherited a mismatched work request and therefore selected the full catalog. Corrected its branch-specific work request to CI tests only, with no CAD tasks. The previous PR run is superseded by the existing concurrency guard. This is a work-selection correction, not an infrastructure or model-source change.
- Actual CI and Pages log timestamps on 2026-12-17 show the first sampled
  checkout at 07:45 UTC, live successful review at 08:31 UTC, final failed
  diagnostic at 17:26 UTC, DEV ordinary acceptance at 17:35 UTC, independent
  acceptance at 17:38 UTC, MAIN promotion candidate at 17:44 UTC and MAIN
  publication at 17:52:53 UTC. The final EXP receipt follows the documented
  closeout. These are elapsed workflow observations across work sessions.
  Active labor and idle/wait durations were not continuously measured; no
  claim of an uninterrupted 30-minute block is made.

## 7. Closure and remaining limits

Changes 0205/0206 are accepted on DEV, MAIN and EXP. The current review
does not release any model. The release adapters are covered by software
tests, but no new live release operation was performed. The successful TEST
fallback proof covers the previous-review route; other permutations have
unit coverage. Trusted writer performance remains a separate measurable
improvement opportunity. EXP deliberately retains the disabled historical
rolling writer and its older pin; removing that compatibility code is not
part of this delivery. MFT #537 has a successful separate candidate; design
acceptance, physical fit and promotion remain outside this infrastructure
scope.

This Markdown-only review records the existing acceptance; it does not
advance the upstream library pin or create a new model milestone.
