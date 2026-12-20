# Change 0242 — Run only documentation checks and skip redundant DEV website renders

| Field | Value |
| --- | --- |
| Status | Accepted on DEV |
| Date | 2026-12-20 |
| Author | ChatGPT, at maintainer request |
| Decision | Address report-only testing and unnecessary Pages dispatch; park other performance work |
| Issue | [#10 — CI and CAD cost](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/10) |
| DEV base | `2c46ab4e5e69675f264bef9c2034867ba4b9d9b3` |
| Dependencies | Change 0230 exact report-only proof; existing runner and Pages dispatch; trusted published pages-build.json |

## Summary

A proven internal report change must run only the existing documentation checks. After merge, DEV must not regenerate an already current website solely because a report changed. Keep existing fallback, independent DEV evidence, manual dispatch and all other acceptance rules.

## Problem and behaviour

PR #640 changed four regular Markdown files only. Run [50630563944](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50630563944) ran 260 CI and 148 Pages test methods; the job took 53 s (61 s wall). The suites took 26.971 and 12.896 s. DEV selected no software or CAD, but rendered 405 files again. The merge-to-deployment interval was 134 s. The previous report-only acceptance in Change 0230 also ran full software suites.

| Current | Intended |
| --- | --- |
| Proven report-only PR selects all CI and Pages tests | Select the CI module and run only its existing documentation layout test file |
| A successful DEV push always dispatches Pages | For a proven report-only push or merge-policy dispatch, retain an already deployed, current DEV scope; otherwise dispatch as before |
| Ordinary and independent DEV choose work from separate successful ancestors | Unchanged; empty impact remains recorded, not silently treated as full CAD verification |
| Mixed or uncertain changes, explicit requests, MAIN/EXP, manual recovery | Unchanged |

## Requirements and verification

| ID | Requirement | Independent check and expected result |
| --- | --- | --- |
| R1 | Use the existing exact same-repository PR proof and watched-path checks; no new request field. | Existing Git/event fixtures for regular reports, mixed/unknown paths, symlink/mode, dependency, stale/missing history, explicit requests. Only proven reports use the shortcut. |
| R2 | Run the six existing documentation layout checks only. | Runner test verifies exact unittest discovery pattern; normal explicit CI request still runs the entire module. Live report-only PR: six checks, no Pages suite, no CAD. Target CI job <15 s under ordinary runner conditions; record actual queue and job time separately. |
| R3 | On DEV push or exact merge-policy bot dispatch only, prove both the last source change and all changes since the deployed renderer are unwatched regular report paths. Require an exact trusted DEV publication receipt, current unchanged build revision, no release branch, and a successful deployment of the inspected gh-pages revision. | Unit tests: current receipt permits no dispatch; changed renderer input, changed CAD/build, release branch, missing/invalid receipt, unsuccessful deployment, unknown history, manual dispatch, missing or wrong bot request SHA, other branch all retain dispatch. |
| R4 | No changes to independent DEV, TEST lifecycle, trusted writer, promotion, model sources or verification profiles. | Full affected CI software candidate and existing permanent gates; exact source and build identities recorded. |
| R5 | On an actual Markdown-only DEV merge with current published output, do not start a new DEV renderer. | Inspect ordinary DEV log, build/Pages scope identities and Actions; no redundant Pages dispatch. If proof is unavailable record why normal dispatch remains necessary. |

## Out of scope

General software-test selection, runner caching, CAD performance, report-generation features, MAIN/EXP changes, and removal of independent DEV or TEST lifecycle workflows. No new workflow, service, persistent record or second input parser.

## Implementation order

1. Reuse the report-only selector; mark the internal selection reason and run the existing named documentation test file.
2. In the existing dispatch adapter, check report-only DEV push/merge-dispatch ancestry and the current published receipt before dispatch. Query only the current refs and the exact published receipt/deployment, not history scans or artifact downloads. Conservatively dispatch when any proof is absent. No release-based optimization while a release branch exists (release assets can change independently).
3. Add focused regression cases; update current architecture/manual.
4. Test the CI module, merge through /merge after exact candidate passes, retain existing permanent gates.
5. Demonstrate a real report-only candidate and merge; record actual job steps and evidence.

## Risks and rollback

A publication may be stale even with no new CAD output. Do not equate an empty impact with a current website: compare to the deployed renderer and build, and require successful deployment. If the branch moves or proof is unavailable, keep normal dispatch. Revert this bounded change through the usual PR policy if any required execution is skipped.

The ordinary merge policy dispatches CI using the bot with an exact source SHA (observed #640 run 50630729998). A manual owner dispatch always retains the recovery route. The dispatch step passes the existing source_sha input; no new work-request field.

## Implementation checkpoint

Implementation PR [#645](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/645) merged at `f32735c95763ba7dc9ca1f45199395f0f74d9c9c`. The initial candidate CI run [50652958446](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50652958446) failed one malformed renderer receipt test. The next revision added explicit SHA validation and recognized the actual merge-policy dispatch: the bot sends an exact source SHA. The corrected [CI run 50653089208](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50653089208) passed 269 CI and 149 Pages test methods; independent [Pages 50653089183](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50653089183) passed. Both code candidates requested only modules ci and pages, no CAD. The permanent DEV checks retain their normal impact selection. This single-file documentation PR exercises the actual report-only route with root build.yml unchanged.

## Open questions

- [x] Real report-only CI: six tests, 9 s job. Automatic DEV merge explicitly skipped Pages; build and published revision unchanged.
- [x] Permanent acceptance: 84/84 baseline and full, website deployment passed. No MAIN promotion requested.

[Final engineering review](../history/reviews/change0242-report-only-work.md).
