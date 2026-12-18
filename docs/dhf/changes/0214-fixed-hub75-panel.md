# Change 0214 — Keep purchased HUB75 panel dimensions fixed

| Field | Value |
| --- | --- |
| Status | Accepted on DEV and MAIN |
| Author | ChatGPT, at maintainer request |
| Decision | Keep the measured panel fixed; retain the shared component factory |
| Issue | [#559](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/559) |
| Base revision | `40635ab4f41e68a708b2d28a8f512575d16dc8c8` |
| Dependencies | CBPF S159, Change 0212, existing assembly verification |

## Summary

The HUB75 panel models a specific purchased module, not a configurable
product. Detailed currently exposes eleven dimensions of that hardware.
Generate it with the fixed measured dimensions, just like Basic, and
retain the complete nominal geometry and saved-document verification.

## Problem

The full Detailed contract changes five hardware dimensions and restores
each one. It also opens four edited documents. These tests demonstrate
CAD editing, but they do not prove the fit of the purchased panel.
A user changing the mount positions or internal ribs would no longer
have a representation of the same purchased product.

## Behaviour

| Current | Proposed |
| --- | --- |
| Detailed has eleven editable numeric inputs | Both variants have an empty user parameter table |
| Ten parameter changes and four edited reopens | No parameter changes; independent saved nominal reopen retained |
| Shared panel factory used by assemblies | Same factory and assembly placement retained |
| Nominal housing, connectors, arrows and blind bores | Identical independent geometry and tolerances |

The eleven dimensions describe width, height, depth, front depth,
rear inset, three rear rail dimensions, two mounting offsets and bore
diameter. These are measurements of one hardware variant, not user
choices. A different purchased panel requires a separately specified
variant. Do not remove useful inputs from the wooden cabinets.

## Requirements

| ID | Requirement |
| --- | --- |
| R1 | Detailed and Basic must expose no editable user parameters in their saved documents. |
| R2 | Detailed must retain eight closed bodies, exact component pose and ownership, nominal bounds, volumes, appearance and interference requirements. |
| R3 | The six blind mounting bores must retain X = ±72 mm, Y = −152, 0, +152 mm, radius 1.5 mm, floor Z = 2 mm and upper end Z = 15 mm. |
| R4 | Retain the independent saved nominal document check, including the complete assembly observation, and the zero-loft assertion. |
| R5 | Keep the shared factory, Basic geometry, all eleven dependent CAD cases, cabinet inputs and pins unchanged. |
| R6 | Preserve the earlier edit evidence in Git and update the current model documentation to describe fixed hardware. |

## Out of scope

No new panel variant, geometry refactor, factory API change, cabinet
parameter removal, test framework change or reduced nominal tolerance.
No changes to the current TEST publication promotion #564.

## Source design

Read the exact S159 model-authoring guide and
`api/modeling/components/decorator.yml`, with the component decorator
example. The public contract distinguishes selected-root automatic
numeric binding from a component factory collected outside that root.
Use the same fixed factory call pattern accepted for the MFT worktop,
without changing the reusable housing construction. Keep Basic's
existing placement. Verify the actual saved parameter table; syntax
alone does not establish the result.

## Verification

| Covers | Method | Expected result |
| --- | --- | --- |
| R1, R4 | Existing full saved-parameter verification | Empty user table, no edits, saved nominal assembly identities unchanged |
| R2 | Unchanged nominal Detailed YAML | Eight bodies; exact pose and ownership; ±0.0001 mm; ±0.05 mm³; appearance and interference pass |
| R3 | Existing cylindrical wall and floor inspection | Same six axes, radius, depth and floor; existing limits unchanged |
| R5 | Full candidate selection of panel, frame, screens, Wood V1 and Wood V2 | 13/13 CAD cases, unchanged consumer contracts |
| R6 | Pages tests and document/source diff | 143 Pages tests pass; historical geometry and edit evidence retained in earlier revisions |

## Rollout

1. Reserve this record before implementation.
2. Collect Detailed without selected-root binding and retain the nominal
   YAML block; remove only the obsolete changed-state contracts.
3. Update the product metadata and current verification specification.
4. Run full verification for the panel and all declared consumers.
5. Keep the candidate separate until the existing 0213 promotion is
   accepted; then follow normal DEV and MAIN gates.

## Risks and rollback

Automatic root collection could differ from the documented expectation.
The explicit empty parameter contract and full geometry checks must
detect this. Do not use a private binding workaround. Restore the earlier
entrypoint and contract through normal integration if the candidate
cannot satisfy the unchanged nominal requirements.

## Open questions

- [x] Candidate saved-document and consumer results.
- [x] Permanent acceptance and measured cost.

## Implementation checkpoint

Only the Detailed entrypoint changes: it collects the existing component
factory without selected-root binding. The shared housing source, Basic
entrypoint and all consumer sources are untouched. The nominal assembly
block is byte-identical to the preceding Detailed contract. The empty
parameter map replaces eleven published values; the ten obsolete edit
states and four edited reopens are removed. The zero-loft check and all
nominal dimensions, volumes and geometric limits remain unchanged.

## DEV acceptance checkpoint

Candidate #565 passed 143 Pages tests and all 13 full cases in
50287719000 (168.96 s CAD, 185.96 s pipeline).
The merge workflow integrated DEV
`f2a8cf53978eebdc6f7997fc7a7e3fd5cce0fd8f`.
Ordinary DEV 50289279791 and independent selected verification
50289306598 passed 143 Pages tests and all 13 cases.
The independent selection retained full verification for the directly
changed panel and the existing downstream regression policy.

| Full Detailed panel sample | Elapsed | Parameter changes |
| --- | ---: | ---: |
| 50277865689, before | 48.87 s | 10 |
| 50287719000, candidate | 10.42 s | 0 |
| 50289306598, independent DEV | 7.69 s | 0 |

All nominal bounds, body volumes, component pose, bore floors and
saved document checks passed. The two samples are not a controlled
comparison. The shared factory, Basic and all consumer contracts
remain unchanged. Ordinary DEV took 77.22 s CAD and 94.45 s pipeline;
independent DEV took 130.10 s CAD and 147.12 s pipeline.
DEV build `d46113c2b72423ae8722e4fa75d5668ee112b6c4`, renderer
50289635899, writer 50289753254 and deployment 50289823003 passed.
The receipt matches the actual source and build.
Promotion #567 subsequently passed the complete MAIN promotion gate.

## MAIN acceptance checkpoint

Promotion #567, run 50290006536, passed 755 software tests and all 82
full CAD cases (355.91 s CAD, 371.91 s pipeline). MAIN source
`48787f36b683f31094dbb70952c359d0c67c3f74` passed permanent run
50291355309: 755 software tests and 82 baseline cases, 169.70 s CAD and
182.60 s pipeline. Build `fb46868bdfca8d23061b991f72ea27467e7d3c3a`,
renderer 50292145145, trusted writer 50292246564 and deployment
50292326233 passed. The MAIN publication receipt at
`e3eab977f854af341fc89290e37dbed3a03acdc1` names that exact source and
build. No cabinet input or geometry change was introduced.
