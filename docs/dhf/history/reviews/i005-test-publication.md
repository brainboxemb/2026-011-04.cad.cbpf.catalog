# i005 — Activate automatic one-model TEST publication

## Objective

Let the owner review unfinished model output on TEST without merging source or repeating CAD generation. Achieve a complete review update within 60 seconds where possible, retaining the existing trusted publication and release safeguards.

## Previous situation and problem

The TEST publication workflow was disabled. The initial manual route required separate owner dispatch after CI. Changing the shared workflow selected all 54 catalog cases twice on DEV, even though no CAD model changed (121.38 s ordinary and 257.30 s independent build pipeline).

The original promotion process also required exact-source independent proof; report-only commits could invalidate otherwise unchanged CAD inputs. Evidence retention and the completed build plan needed correction before reuse could be considered safe.

## Implemented changes

The initial owner-only manual workflow was installed, then superseded before its planned live review. TEST-specific policy moved to its own module. A successful same-repository CI run with an explicit TEST artifact now requested trusted MAIN publication without manual dispatch or a second CAD build.

The supporting changes added restricted Git comparison for report-only revisions, preserved original independent proof through build cleanup, retained the exact executed plan separately from the public inventory, checked published MAIN output and implemented conditional ordinary MAIN reuse. These mechanisms reject missing, stale or invalid proof and fall back to required verification. They did not authorize skipping the promotion baseline. The change-report writing skill was also introduced during this package.

## Verification method

Exercised local Git publication, source and artifact identity, refusal cases, scope isolation, preserved evidence bytes and workflow boundaries. Required the normal permanent DEV and MAIN gates for the infrastructure installation. After MAIN integration, used two actual Star Knob revisions to demonstrate automatic TEST review and deployment. Compared selected output and unrelated generated scope identities.

## Verification results

The final DEV candidate passed 547 discovered software tests with one skip and no CAD selected. Permanent DEV ordinary and independent each passed 54 cases.

| Permanent build | CAD (s) | Pipeline (s) |
| --- | ---: | ---: |
| DEV ordinary [48979748120](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48979748120) | 113.72 | 129.49 |
| DEV independent [48979757352](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48979757352) | 318.99 | 335.50 |

MAIN installation passed its required checks. Both actual Star Knob reviews published without another CAD build or manual publication.

| Measurement | First review | Second review |
| --- | ---: | ---: |
| CAD build and verification | 1.01 s | 1.12 s |
| Total build pipeline | 14.51 s | 13.30 s |
| Complete observed review update | 134 s | 130 s |
| Difference above 60 s target | 74 s | 70 s |

The second added a side image, not changed geometry. TEST contained 52 public variants, with the other 51 directory identities unchanged from DEV. MAIN, DEV and EXP generated trees remained unchanged by the reviews.

## Deviations and limitations

The 60 s objective was not achieved. The first elapsed boundary starts at a rerun update and the second at CI creation; they are not controlled equivalent measurements. CAD itself took roughly one second, so optimizing model geometry could not explain the majority of the delay.

No separate live manual review was performed before supersession. The isolated candidate did not eliminate the one-time full permanent gates for shared workflow migration. The evidence-reuse mechanisms passed their recorded tests, but no controlled live savings for ordinary MAIN reuse were established by the original delivery. Public HTTP was unavailable during the original review; generated HTML and deployment were checked. The later independent TEST architecture supersedes this historical rolling site.

## Conclusion and acceptance

The manual route was installed through [#440](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/440) and [#443](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/443). The automatic route and supporting changes were accepted through [#445](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/445) at DEV `8ccd5e65a478e1b960788f13c243e9c333ec775e` and MAIN [#450](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/450) at `59ae63141ead422b84b43157ddbee24fda987111`. Tracking issues [#439](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/439) and [#444](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/444) closed. Two actual automatic reviews demonstrate the functional objective; the performance objective remains open under [#10](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/10).

## Remaining work

Measure workflow, publication and deployment overhead with equivalent requests. Preserve original proof, exact source checks and existing verification gates. Later independent TEST publication and performance improvements have their own acceptance records.

## Evidence

| Gate | Run |
| --- | --- |
| Final DEV candidate / read-only Pages | [48979615901](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48979615901) / [48979615899](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48979615899) |
| Permanent DEV Pages / deployment | [48980036049](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48980036049) / [48980120820](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48980120820) |
| Permanent MAIN ordinary | [48980950886](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48980950886) |
| First TEST CI (attempt 2) / publisher / deployment | [48961996130](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48961996130) / [48981025762](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48981025762) / [48981146712](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48981146712) |
| Second TEST CI / publisher / deployment | [48981404628](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48981404628) / [48981459404](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48981459404) / [48981573924](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48981573924) |

Detailed original contracts and proof: [Change 0149](../../changes/0149-activate-test-publication.md), [Change 0150](../../changes/0150-change-report-authoring.md), [Change 0151](../../changes/0151-separate-test-publication.md), [Change 0152](../../changes/0152-promotion-input-proof.md), [Change 0153](../../changes/0153-reuse-report-only-evidence.md), [Change 0154](../../changes/0154-retain-promotion-proof.md), [Change 0155](../../changes/0155-retain-completed-plan.md), [Change 0156](../../changes/0156-check-published-main-output.md), [Change 0157](../../changes/0157-reuse-main-model-files.md), [Change 0158](../../changes/0158-automatic-test-publication.md). Final MAIN installation evidence is recorded in [#450](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/450).

This review was reconstructed on 2026-12-19 from the accepted Change records and original PRs. Selected run metadata was checked against GitHub; detailed historical measurements are from the retained evidence. Historical tests were not rerun. [Source record snapshot](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/tree/d466185417c1631e5f96ccdd83e5633f067c93d7/docs/dhf/changes).
