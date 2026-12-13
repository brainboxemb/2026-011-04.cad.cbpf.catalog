# Step0047 — Acrylic Letter Clamp top guide and CBPF S159

Accepted Change 0168 / issue #455 / PR #457 on DEV at
`6c92a0cd4047f73980dadda2e08f66db3a7409d5`.
PR #475 promoted the exact source to MAIN at
`288b801ad4ec0bdd48eabb28bc004b646cd51992`.
The maintainer requested publication as WIP and the latest accepted CBPF step.
The catalog moved from S146 to S159
(`4f2e2dd7366e5ec91c69a6a9f51372a0ed20874f`);
SolidCraft remained 0.61.0.

## Scope and design

The top-guide variant has a 56 mm X-braced frame, two 54 mm jaws, four retaining
pads and two or three transverse dovetails per jaw. A 60 x 100 x 10 mm wooden
slat and 3 mm acrylic letter are separate reference components. Selected-face
Draft leaves the horizontal guide faces fixed. The previous all-face taper and
key underside trim are no longer required. Named profile faces, applied
linear repeat and reflected socket row preserve the count and draft parameters.

Independent CadQuery reference at the three-key state: frame 5930.500476294751
mm³, each jaw 1638.5942976297847 mm³; nominal clearances and existing bounds
tolerance 0.0001 mm and volume tolerance 0.05 mm³ retained. Both guide counts
and two additional individually edited configurations have five valid closed
solids, zero pairwise intersections and eight sampled insertion positions.
The actual SolidCraft consumer passed six edits and six saved assembly reopens.

## Evidence

| Run | Result | CAD / pipeline (s) |
| --- | --- | ---: |
| 49093594686 | S157 initial assembly; two edits and reopens | 16.71 / 31.09 |
| 49093968474 | S157 extended six edits and reopens | 30.74 / 46.27 |
| 49137456428 | Full 64-case S157 candidate | 443.49 / 461.26 |
| 49138723676 | Full 64-case S159 candidate, exact head 2fc3985c | 482.77 / 494.86 |
| 49139695198 / 49139806304 / 49139901042 | TEST publication, Pages and deployment passed | Not measured |
| 49148258448 | Permanent DEV, 64 cases | 140.49 / 156.16 |
| 49148269032 | Independent DEV, 64 full cases | 466.91 / 478.21 |
| 49148299424 | MAIN promotion, 64 full cases | 334.27 / 344.96 |
| 49149478796 | Permanent MAIN, 64 cases | 149.01 / 162.95 |
| 49149880399 / 49149970968 | MAIN Pages and deployment passed | Not measured |

The MAIN build plan identifies the exact S159 snapshot and source. Published
HTML for `models/acrylic-letter-clamp/` shows WIP and Low. The catalog card
has a passed-generation dot, and the index contains 38 owner cards.
The actual Pages deployment succeeded on 13 December 2026.

## Review and limitations

The earlier S146 all-edge R0.2 and R0.1 attempts failed. The staged-round
design retains known sharp cut edges. The independent all-edge tests for the
new top guide also did not establish the full frame requirement; CBPF #982
remains open. Publishing WIP is not acceptance of final edge rounding,
mechanical retention, fit of printed parts, load capacity or arbitrary
combinations of guide parameters.

A focused TEST publication failed after the BusPrint integration because
its active inventory had changed. The full catalog candidate restored a
complete TEST publication without changing policy. The unrelated display-title
repair was completed under Change 0169. S159 was chosen after the maintainer
requested the latest accepted step, not to bypass verification. The new
candidate was tested independently rather than reusing S157 results.

Measured CI times are elapsed automated durations, not active engineering
labor or controlled benchmarks. Active work duration was not measured.
No manufacturing claim, new step or snapshot is made by this retrospective.
The longitudinal Side Dovetail research remains separate in draft #476,
Change 0170. Its mechanical lock and final edge treatment are open.
