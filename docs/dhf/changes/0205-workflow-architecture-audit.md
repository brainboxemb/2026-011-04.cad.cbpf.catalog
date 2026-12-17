# Change 0205 — Align workflows with the catalog architecture

| Field | Value |
| --- | --- |
| Status | In development; audit started |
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

- [ ] Exact candidate and measured Pages checkout.
- [ ] Complete CI/release ref and policy audit; EXP compatibility.
- [ ] Architecture/documentation review and live permanent acceptance.

## Implementation checkpoint — Pages producers

The candidate changes all four DEV/MAIN Pages producer checkouts to exact depth 1 without tags, restores only the immutable renderer ancestry inside the Pages module, and tests incomplete-history refusal. It also reads candidate evidence to decide whether TEST needs the two fallback checkouts. Verification failure alone does not trigger a fallback if the current preview exists. Architecture and CI manual now identify the current producer, writer, lifecycle, release-distribution and diagnostic jobs. The workflow source headers link the module and documentation.

Remaining: real CI qualification and timing comparison; live TEST success and failed-generation proof; remaining CI/release checkout and shell-policy migration; EXP compatibility; source integration and live permanent acceptance. Do not claim a speedup until measured.
