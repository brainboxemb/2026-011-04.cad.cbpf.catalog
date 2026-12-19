# MFT rail corner assembly — verification requirements

| ID | Requirement and acceptance | Evidence |
| --- | --- | --- |
| MC-01 | Four closed physical bodies: linked X/Y rails, bracket and insert; original occurrence frames, material and fit. Nominal rails 150 mm, Z −27..0; bracket Z −33..0, volume 58804.35659717896 mm³; insert min Z −26.8, volume 6544.030830062914 mm³. | Independent nominal YAML; all four frames, bounds, volumes and complete interference at each edit (0.0001 mm / 0.05 mm³; directions 1e−8). |
| MC-02 | Native linked rail length sequence 150 → 85 → 175 → 150 mm. Both rails follow length; complete openings fit physical end boundaries; transverse slot absent at 85 mm with stable shared switch. | Independent folded section/volume, local bore axes and native switch inspection. |
| MC-03 | Save/reopen the 85 mm state and preserve all four physical envelopes, volumes and absent shared cut. | Native edited reopen: all four frames and envelopes, stable native ownership and switch identity, complete interference and original volume persistence check; then restore nominal. |
| MC-04 | Pinned original assembly STEP: both rails retain original complete profiles plus exactly two added openings; bracket has the approved closed triangular core and tapered access; insert remains identical within existing comparison limits. | Owner-local rail profile proof, independent current bracket volume, original volume 50452.76362585045 mm³ and signed difference +8351.59297132851 mm³ (0.05 mm³), sampled nonidentity. Insert comparison at 0.05 mm / mm³. |

The obsolete explicit-repeat case was retired separately (#131). The current contract is the actual linked length-driven example, not duplicate geometry or physical load evidence.

Nominal rail origin is (0,0,−13.5), bracket origin (0,0,−33), and insert origin (0,0,−26.8). At every edited length only the positive X or Y rail end moves; all other frame vectors and bounds remain unchanged. The interference result must cover all four physical occurrences without budget exhaustion or truncation. Materials and appearance remain nominal/reopen contract checks, not separately checked at each edit.

The revised bracket is checked separately against its independent CadQuery geometry, including the tool passages. The historical comparison retains the original reference and records the intentional design difference. No strength or manufactured fit claim.

## Executable evidence

`rail_corner.expected.yml`, `rail_corner.verify.py` and `corner_rail_profiles.py` retain the existing checks and original STEP bytes.

[Historical verification record](../../../../../docs/dhf/history/design/models/subassemblies/mft_rail_corner_assembly/qualification.md) is retained unchanged.
