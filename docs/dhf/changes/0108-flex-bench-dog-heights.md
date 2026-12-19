# Change 0108 — Flex Bench Dog working height and insertion depth

| Field | Value |
| --- | --- |
| Status | Accepted on DEV (historical scope) |

## Objective

Make above-worktop height and insertion length independently adjustable.

## Previous situation and problem

Previously fixed head/stem lengths prevented changing working height and insertion depth separately. Compound top face selection also obstructed a direct head chamfer.

## Implemented changes

Added above_worktop_mm and insertion_length_mm default 20 mm each. Retained fixed 4 mm slot root; derived cut depth from insertion length. Chamfered independent head before collar join to select its unique top. Kept nominal geometry, configuration and original reference.

## Verification method

Independent CadQuery reconstruction verified eight height/configuration combinations and zero symmetric difference from reordered chamfer. Added five saved height transactions, edited reopen and changed-height configurations; retained original ten edits and two transitions and actual MFT consumer.

## Verification results

Both owners passed, including original STEP, new height checks and four assembly edits. CAD 65.00 s / pipeline 82.85 s; dog 9.56 s, MFT 64.50 s. Permanent gates passed and #373 closed.

## Deviations and limitations

Head 20/25 mm and insertion 15/20 mm are tested samples, not continuous range. Necessary conditions upper >2.1 mm, insertion >4 mm are not sufficient. Different runner and added checks invalidate direct timing comparison. No roof rounding.

## Conclusion and acceptance

Accepted via [#375](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/375) at `c9aac5c7cffe9943e33630b67cbb3929bf3e5a92`. Two functional inputs accepted; nominal reference unchanged.

## Remaining work

Keep fixed root and independent height oracle; qualify new ranges or root design separately.

## Evidence

Historical runs: [48530537592](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48530537592), [48530945009](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48530945009), [48530963808](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48530963808), [48530950309](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48530950309).

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/e740b9636a05fb8b12194c714595676ec96af063/docs/dhf/changes/0108-flex-bench-dog-heights.md) preserves the complete original decisions, requirements and evidence. Historical integration was checked against retained PR metadata. No historical tests were rerun.

## Original acceptance contract

The following original scope and requirements are retained as historical conditions, not new implementation instructions.

Issue #373. Expose `above_worktop_mm` and `insertion_length_mm` independently, both default 20 mm. Retain the datum Z=0, 4 mm solid slot root, current collar/head/leg geometry, Free/Installed behaviour and nominal independent reference. The root thickness remains a fixed physical design choice; an editable third dimension and rounding the flat root (#260) are out of scope. Use the existing source Stepdown from Change 0107 and the pinned CBPF S128 18dfc7c33ce0191dc572619cb4c41fbc374efb17, SolidCraft 0.57.0. No other owner, pin, activation, publication or tolerance changes.

### Design and verification

Head height controls the upper cylinder and engraving plane. Insertion length controls cone/cylinder extent, bottom chamfer, slot sketch plane and derived cut depth (insertion length minus 4 mm). Chamfer the independent head cylinder before joining the stop collar; its unique top face gives the direct semantic selection instead of a fixed XYZ pick on a composite with multiple upward faces. This is a history order change, not a physical shape change. Read pinned authoring and API contracts for dimensions, cylinder/Sketch/extrusion, chamfer, Edges/Faces and configuration. Existing independent CadQuery reconstruction was adapted locally to the proposed two dimensions while retaining its separate two-box cross, solid fillets and independent logo. Nominal Free/Installed volumes reproduced exactly; all eight height/configuration combinations valid; moving the top chamfer before the collar join yielded zero symmetric solid difference in all eight CadQuery cases. Values and probe in #373.

### Checkpoints

1. Add two independent inputs and the derived slot length. No redundant exposed dimensions. Keep fixed root 4 mm and all other original defaults. No claimed validated continuous range; sampled head heights 20/25 mm, insertion lengths 15/20 mm.
2. Extend the independent oracle without replacing any reference STEP bytes. Add saved edit checks for independent upper/lower and combined heights, edited reopen, return to nominal, and Free/Installed with changed dimensions. Verify seating collar and slot termination/engraving positions by independent geometry observations; preserve all FB-01–FB-05.
3. Full exact-head qualification of Flex Bench Dog and Simple MFT assembly including original STEP, six original inputs, all original tests and new height cases. No changed-state expected value measured from candidate; preserve limits. Document source and geometry evidence independently.
4. Integrate with /merge only after successful candidate checks and inspect permanent DEV gates. Record actual timing and any gaps.
