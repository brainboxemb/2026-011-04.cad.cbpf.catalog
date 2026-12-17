# Change 0205 — Align workflows with the catalog architecture

| Field | Value |
| --- | --- |
| Status | Accepted on DEV, MAIN and EXP |
| Author | ChatGPT, at maintainer request |
| Decision | Correct checkout overhead, restore thin workflows and current documentation |
| Issue | [#538](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/538) |
| Base revision | `d032c3fac1230e75e4e63586760d1674939348af` |
| Dependencies | Changes 0195–0198 (independent Pages); #479 / Change 0172 (historical exact-history diagnostic) |

## Summary

The TEST renderer fetches the entire repository even though it renders one exact PR revision. Restore targeted Git retrieval without losing correct model modification dates. Review workflow ownership against the current architecture and remove executable policy from YAML. Keep model development separate.

## Problem

The actual TEST renderer checkout in run 50003400795 took 28 s; its all-refs fetch took 26.85 s. All ten DEV workflow files are byte-identical on MAIN. EXP has a different historical workflow set. The architecture document describes independent publication, but still includes legacy routes, and the CI manual omits the independent candidate and release distribution workflows. Release workflows embed identity and result validation in shell scripts.

## Behaviour

| Current | Intended |
| --- | --- |
| All-refs checkout for Pages renderers | Exact SHA, depth 1, no tags; recover only needed source ancestry in the Pages module |
| TEST checks out DEV and previous review unconditionally | Retrieve fallback inputs only when a public CAD preview could not be generated |
| Workflow details and stale routes spread across YAML and documentation | One current responsibility map, short workflow headers and tested module policy |
| Full history also fetched for CI and releases | Explicitly justify needed source ancestry and remove unnecessary refs without weakening gates |

## Requirements and verification

| ID | Requirement | Independent check |
| --- | --- | --- |
| R1 | Every Pages producer must start from the exact event SHA, not a moving branch. Its source checkout must use depth 1 and no tags. | Parse workflow YAML in module tests; inspect actual Git fetch commands in a live candidate. |
| R2 | Model last-modified timestamps and required source ancestry must remain identical to full source-history results. | Real Git fixtures with historical source, unrelated branches and a shallow renderer. Compare dates and trees; reject incomplete history; ensure unrelated refs are not fetched. |
| R3 | Current preview generation must not read old CAD output. Failed public generation must retain existing fallback priority and actual provenance. | Test successful generation, verification failure with valid preview, failed generation, internal-only failure and invalid evidence; inspect live successful and failed reviews. |
| R4 | Document each current workflow and job with trigger, inputs, outputs, module ownership, checkout and permissions. | Compare the inventory against actual MAIN, DEV and EXP sources; check architecture and CI manual agree with active routes. |
| R5 | YAML must contain orchestration and module invocations only. Move identity, ancestry, result handling and other executable policy into the appropriate existing modules. | Read changed YAML and run behavior/refusal tests; retain actual security and promotion gates. |
| R6 | Preserve independent renderers, trusted MAIN publication, exact evidence, and separate model verification. | Existing module tests, exact-head candidate, ordinary and independent DEV gates, MAIN promotion and live scope isolation. |

## Out of scope

CAD geometry, toolchain pins, new publication architecture, and bypassing accepted checks. Do not mix this change into MFT review #537. No merge of EXP into DEV.

## Rollout

1. Reserve this record and inventory all workflow files at the current permanent revisions.
2. Transfer the relevant proven targeted-history approach to the current Pages producers; test checkout and source dates.
3. Avoid fallback checkout when candidate previews are available. Measure actual review rendering.
4. Review the remaining CI and release history needs and move shell policy into tested modules; update workflow documentation and remove obsolete diagnostic routes only after checking dependencies.
5. Apply normal DEV and MAIN acceptance and independently transfer compatible EXP changes. Record exact timings and any remaining blockers.

## Risks and rollback

A shallow checkout alone makes Git path history incomplete. Fail before publishing if the required source ancestry cannot be restored. Keep read-only rendering separate from the trusted writer and retain all source identity checks. Revert via normal merge policy if any output or gate changes. The CI module watches ci.yml with full impact, so permanent verification must still run; the first PR can test just CI and Pages without unrelated CAD models.

## Open checks

- [x] Exact candidate and measured Pages checkout.
- [x] Live successful and failed-generation TEST review, with provenance and sibling isolation.
- [x] DEV/MAIN CI and release checkout/policy audit.
- [x] Exact restored candidate and permanent DEV/MAIN acceptance.
- [x] Independent EXP compatibility transfer and acceptance.

## Implementation checkpoint — Pages producers

The candidate changes all four DEV/MAIN Pages producer checkouts to exact depth 1 without tags, restores only the immutable renderer ancestry inside the Pages module, and tests incomplete-history refusal. It also reads candidate evidence to decide whether TEST needs the two fallback checkouts. Verification failure alone does not trigger a fallback if the current preview exists. Architecture and CI manual now identify the current producer, writer, lifecycle, release-distribution and diagnostic jobs. The workflow source headers link the module and documentation.

Remaining: real CI qualification and timing comparison; live TEST success and failed-generation proof; remaining CI/release checkout and shell-policy migration; EXP compatibility; source integration and live permanent acceptance. Do not claim a speedup until measured.

## Implementation checkpoint — CI and releases

The DEV/MAIN candidate uses explicit shallow, no-tag checkouts for every workflow job. The CI history module restores only the exact requested source ancestry. Independent qualification additionally retrieves and checks the dispatch revision. Release preparation restores the MAIN and build histories it needs; distribution restores the release history. The release adapter owns checkout checks, preflight outputs, publication identity, distribution results and summaries. Existing owner confirmation and permission conditions remain in YAML. The evidence adapter preserves the three existing archive path inventories, including drawings, while removing duplicated lists from CI YAML. Post-merge cleanup uses the exact merge revision. The historical branch-specific receiver job is removed; its implementation and tests are retained for diagnostic reproduction.

Real candidate results before the evidence-inventory refactor:

| Revision | CI | Pages PR | Independent DEV render |
| --- | --- | --- | --- |
| `335ae6914ea91f517954d9e6331eb78eb8ad0f99` | 50006995712 passed; 208 CI and 131 Pages tests | 50006995709 passed | Not run |
| `bcf610a5782f0b75e1552f26e1713eaa4e6f5292` | 50008709019 passed | 50008709067 passed | 50008709041 passed |
| `455618c31db7b4230e645f831a9ec84f5775b47b` | 50009094313 passed; 216 CI and 131 Pages tests | 50009094238 passed | 50009094220 passed |

For the last two renderer jobs, the exact SHA fetch took 0.62 and 0.85 s; the targeted ancestry retrieval took 0.66 and 0.77 s. The previous all-refs TEST fetch measured 26.85 s. These are actual individual stages on different candidate runners, not a paired benchmark or a complete publication speedup. The successful TEST path must still be exercised with a real CAD artifact.

The next exact-head check uses the unchanged active Bolted Flange as a small diagnostic. It runs the CI and Pages suites and one full CAD variant. The TEST package verifies the new evidence upload paths, exact renderer, and skipped fallback checkouts. No CAD source changes or permanent model release is requested. Once measured, the work request can return to module-only tests. Failed-generation fallback and permanent acceptance remain separate checks; EXP has not been changed.

## Live failure diagnostic — draft only

The successful diagnostic run 50010601637 published the Bolted Flange from
`b31e844d2d19939f1baffba583e07a7cc3878c34`. The current TEST receipt and plan
confirm that exact source and current preview. All 219 CI and 131 Pages tests
passed. Both fallback checkouts were skipped.

To exercise R3 end to end, intentionally stop only the selected Bolted Flange
before CAD generation with a temporary explicit RuntimeError in its entry file.
Keep this PR a draft. Expect CI failure and a successful Pages review, with both
fallback checkouts executed. The published review must identify the new renderer
but retain the preceding successful CAD source and mark the preview stale.
Compare the published CAD artifact bytes with the original. No permanent scope
may be changed by this experiment. Restore the exact original model file before
requesting review and return build.yml to module-only verification. This is a
temporary failure injection, not a model change or new production feature.

### Diagnostic result and restoration

| Check | Result |
| --- | --- |
| Exact failed candidate | `d01d579a3ccf097dc4746ccdddf354b6b0e09b0f`; run 50113552836 |
| Module tests | 219 CI and 131 Pages passed |
| CAD generation | Failed as intended at load_model; verification not run |
| Fallback checkouts | Both previous review and DEV executed successfully |
| Pages package | Renderer succeeded; artifact 17144178944; exact candidate source |
| Trusted publication | Run 50113852189 succeeded; current receipt refers to run 50113552836 |
| Published preview | stale, build_status failed, verification_status not_run; original built source `b31e844d2d19939f1baffba583e07a7cc3878c34` |
| Exact CAD bytes | Identical Git subtree `590da893ff29e19e25e6c24c61c9ef4df189d907` before and after |
| Permanent site isolation | Every top-level gh-pages entry except test identical between `95eaaa4e8bcc6819fa4c729242f6aad1e0edf5e9` and `f239daf9a5ecc0e6b7cc0fb9c291b1151d4ab5af` |

The previous successful preview is retained without claiming it was generated
from the failing revision. The DEV-only fallback and missing-preview cases
are covered by the focused unit tests; the live diagnostic proves the
previous-review route, not every fallback permutation.

Restore the exact Bolted Flange entry from the successful candidate.
The final work request selects CI and Pages tests, no CAD models and no TEST
output. No diagnostic source change is permitted in the acceptance diff.

### Final architecture review and EXP transfer boundary

All ten DEV/MAIN workflow files now use explicit shallow/no-tag checkouts.
The only remaining multiline shell block checks the requested qualification
SHA and branch before checking out candidate code. Retain that small
bootstrap guard; it is not duplicated release or CAD policy. The final
architecture review removes obsolete rolling TEST and activation wording.

EXP was inventoried at `dc9c21a91863bb3752b3060b9729449b4935406d`.
It uses CBPF S121 and SolidCraft 0.57.0 with one selected Bolted Flange owner.
Its CI contains a disabled historical TEST writer, an explicit experimental
release request and an independent EXP renderer/pilot. A wholesale DEV
workflow or module replacement would break those contracts. Transfer the
targeted history helpers and compatible checkout/evidence changes separately
from its own source. Retain the EXP release-request authorization and toolchain.
Verify its existing module tests, one CAD owner and isolated Pages publication.
No source lane merge or reset is authorized. This transfer must follow DEV
candidate acceptance; the current diagnostic does not establish EXP acceptance.

## Closure

Accepted through #539 (DEV), #541 (MAIN), and the independent Change 0206 / #540 and #542 (EXP). All ordinary and independent acceptance gates passed and exact Pages receipts were checked. See the [i006 delivery review](../history/reviews/i006-workflow-architecture.md) for run IDs, measured timings, scope isolation, the rejected stale EXP publication, documentation correction and remaining writer performance limitation.
