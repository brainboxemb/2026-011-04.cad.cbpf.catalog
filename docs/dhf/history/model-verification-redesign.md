# Historical model verification redesign (#394)

Dated development study, not the current contract. See the [verification guide](../architecture/verification.md).

Normal development needs independent design assertions, not a full platform
serialization qualification on every model build.

## First reversible step: named assembly edits

For the existing wooden cabinet, describe one complete independent baseline,
then name only placements whose geometry changes. An empty change map
explicitly restores the baseline. The loader expands the sparse edit to the
previous exact body/assembly contract. It rejects unknown labels, ambiguous
fields and mismatched baseline body inventories. Omitted values remain
independently expected baseline values, not observations from SolidCraft.
Existing native checks and reference STEP stay unchanged.

This is an intermediate compatibility step, not the final semantic test API.
Next prototype a short independent model-specific assertion suite (width,
thickness, placement, local hole positions). Check it against actual known
defects and retain the independent reference STEP.

## Execution architecture to qualify separately

- Development/PR: changed models plus impacted owners, baseline geometry,
  explicit targeted parameter cases during development.
- Permanent dev: incremental build and publication; no wait for exhaustive
  catalog checks.
- Independent asynchronous catalog regression: exact source/toolchain pins,
  source-SHA scoped concurrency, complete selected-owner evidence, visible
  failure. Automatic dev runs select changed owners and downstream consumers
  from a successful qualification ancestor, never the successful build SHA.
  Shared build/root/CI changes expand to all active owners; missing ancestry
  falls back to full. Explicit manual qualification defaults to full.
  The dispatch ref may advance; checkout and artifacts use the requested
  promoted ancestor SHA, not the moving ref head. Build cancellation does not
  cancel the scheduler or a distinct qualification. Failed or cancelled
  regressions cannot become the next regression baseline.
- Stable promotion: require qualification of the exact candidate source.
- Avoid repetitive save/reopen, unchanged material/color and local component
  checks unless they protect a concrete consumer defect. Keep representative
  persistence and linked-instance checks; do not silently lower tolerances.

Initial PR retains all existing native assertions and is not a CI speed claim.

## Focused model-owned Python tests (prototype)

`verification: focused` runs the model-owned Python sidecar in `verify/`,
mirroring the source path under `cbpf/`. For example `cbpf/model.py` maps
to `verify/model.verify.py` and `cbpf/edge/tube.py` maps to
`verify/edge/tube.verify.py`. Expected results use the same relative path
with `.expected.yml`. Legacy source-adjacent sidecars are rejected.
A named `test_*` function receives a native probe. Its usual
`edit(name, value)` opens the unmodified saved baseline and applies one
parameter in SolidCraft. Use `edit_sequence(changes)` only when retaining a
specific cumulative design contract; it opens the baseline once and yields
each measured state before the next edit. Do not retain a state for lazy
face or material queries after another edit.
Assertions read actual world geometry and only request local features when
needed. No edited-file save/reopen, no generic repeated interference/color
checks, no STEP regression. Full qualification independently runs both the
legacy full contracts and any model-owned Python tests; baseline runs neither
edit suite. This intentionally retains overlapping coverage during migration.
The full qualification artifact also contains model-checks.json.
A single-body model returns its measured body directly; an assembly returns
labelled single-body placements. Model-owned tests can inspect dimensions,
volume and planar face coordinates without duplicating complete edit snapshots.

### Basic solid design checks

Use independent dimensional and analytic volume relationships for simple
solids. For a scaled CSG cube, use the retained independent 50 mm volume
oracle and cubic scaling; do not generate expected volume from Forge.
For plates and flanges, calculate material volume from dimensions and
verify the actual cylindrical wall positions and through-bore clearance,
including parameter changes that do not alter volume. Each focused test
starts from the same saved baseline; the legacy full sequence still
covers cumulative edits and remains unchanged until equivalence is proven.

### Retiring duplicate legacy edit data

A model whose independent Python checks replace the legacy edit list declares
`"model_checks": true` in its remaining baseline YAML contract. All profiles
fail closed if the required sidecar disappears. Full verification retains
the independent saved-baseline check and STEP reference where applicable;
the model-owned tests now own parameter geometry. The single-body probe
retains the existing native recompute/restore result check without extra
RPC calls. CSG Cube is the first exact migration: the 60 mm edit preserves
the same bounds, volume tolerance, parameter table, derived-parameter
prohibition and native edit counter requirement; a separate 40 mm scale
test adds coverage. Do not remove cumulative or assembly edits just because
a new focused test exists.

Simple MFT now retains its six historical cumulative native edit states in a
short Python sequence rather than repeating 67 cylindrical wall specifications
per state. The independent analytic formula matches all seven prior volume
and wall oracles, including the eight dog holes covered by slots. It preserves
bounds, volume tolerances, through-hole rays, slot arc center/direction,
native edit counters, parameter tables, material/mass/appearance checks and
the original STEP reference. A separate pitch-only test protects the known
diagonal-slot regression. The model-checks artifact stores actual parameter
tables, measured bodies and native check observations for each edit.

Plate, Bolted Flange and Vent Plate now use the same direct Python sequence
for their 3, 8 and 9 historical cumulative edit states. Their analytical
volumes and independent face/center contracts match every old state.
Keep distinct independent baseline edits as separate named tests; remove
only the one first-edit test per model that exactly duplicates the initial
cumulative state. For round openings the native cylinder check also checks
the exact radius-specific hole inventory using the same face observation.

### Representative edited persistence: HUB75 wood frame V1

The legacy full cabinet contract contains 24 edit/restore states. Each still
checks native parameter values, measured bodies, placement ownership and
identity, transforms, contacts, local cylinder axes, material/appearance and
the existing recompute/restore exception evidence. The 23 independent STEP
body comparisons are unchanged.

Edited-file persistence has a distinct purpose: confirm that a non-default
design survives serialization. The V1 contract now selects five explicit
reopens: changed/restored frame thickness (all 23 placements), a changed
corner radius (feature geometry), changed opening width (linked occurrence
positions), and the final restored baseline. The other 19 edits remain
fully observed in memory. This deliberately reduces repeated serialization
coverage, not design-state coverage. The saved baseline is still reopened
before edits. Other assembly contracts keep their previous all-edits default.
The evidence marks each edited reopen as passed or not_requested and never
reuses a preceding state's reopen evidence.

### Corner bracket variants

Fillet, chamfer and sharp now share one independent model-owned screw-seat
check. The formulas reproduce all 16 cylindrical walls, four signed conical
faces, four clear through bores and the bounding box at every old cumulative
state. Retain the original numeric volume oracle per state because the
intersecting print relief and structural bevel volume is not a simple
analytic primitive. Preserve the 12/12/11 cumulative edits and the fillet
STEP reference; no tolerance changes. Sharp still forbids the unused
inner-corner parameter. Baseline YAML retains its independent geometry.

### Remaining ordinary solid sequences

MFT Rail Corner Bracket/Insert, Wall Hook and Bracket retain their historical
10/8/8/7 cumulative native edits, including restores. Independent formulas
reproduce every historical face, cone, planar coordinate and bound oracle;
Bracket also has analytic volume. The more complex solid volumes retain the
original independent per-state values, including the previous tolerances.
Retain existing saved baseline, presentation/appearance and STEP assertions.

### Atomic solid edits and PR evidence

An `edit_sequence` step can be a `(name, value)` pair or a nonempty parameter
change map. The map is sent in one native transaction and one observation,
including a coupled restoration; it is never decomposed into independent
edits. Unknown or wholly unchanged maps fail before editing. Sample Plate,
both guide rails, the frame tube, both tube clamps, Plastic Enclosure Pi and
Flex Bench Dog retain all 37 previous edit states and five STEP comparisons.
Analytic or retained independent volume expectations are unchanged.

Each PR retains its own source-SHA-scoped verification artifact with the build
plan, actual model-check observations and available baseline/STEP evidence,
also after a failed verification. Failed model tests retain the error type
and message rather than only a failed status. This is diagnostic evidence,
not publication or a new qualification requirement.


### One native edit sequence for HUB75 wood frame V1 (#10)

The six focused Python assertions use the same changed values already present
in the independent 24-state legacy assembly contract. Full qualification
now evaluates those unchanged functions on the actual native state already
observed by the legacy verifier, before any subsequent edit or reopen.
`REUSE_ASSEMBLY_EDITS` must explicitly map every test to one unique exact
single-parameter legacy state; unmapped, missing, repeated or mismatched
requests fail closed. No synthetic expected state substitutes for measurement.
The report links each assertion to its native parameter evidence and edit
index. All 24 edit/restore states, five edited reopens, geometry, material,
identity, interference and 23 independent STEP comparisons remain mandatory.
The explicit focused profile still runs the six tests starting from separate
saved baselines; full qualification no longer repeats those six native
transactions. This is intentionally a change in fresh-baseline execution
coverage, not a deletion of design assertions or tolerance relaxation.
