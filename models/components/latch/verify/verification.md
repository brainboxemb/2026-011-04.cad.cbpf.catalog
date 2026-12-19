# Latch — verification specification

The over-centre latch consists of eight physical bodies in three rigid
functional groups: Base, Handle and Bail. The model represents the
purchased latch in its original assembled pose. It is not a moving joint
or a load simulation.

## Design dimensions and independent geometry

Overall length is 73 mm. The mounting foot is 43 mm long, with a 16.5 mm
nominal mounting width, 2 mm sheet thickness and two Ø4.2 mm mounting
holes at 14 mm pitch. The handle is 16.5 mm wide and the pull bail is
23.5 mm wide. The original source fixes the pose and all internal
dimensions; there are no editable user parameters.

The following independent body expectations are expressed in the
assembled world frame, with volume rounded to six decimal places.
The exact numbers are retained in [model.expected.yml](model.expected.yml).

| Group / body | Minimum (mm) | Maximum (mm) | Volume (mm³) |
| --- | --- | --- | ---: |
| Base / foot | (−21, −10.85, 0) | (22, 10.85, 11.5) | 1812.692881 |
| Base / locking spring | (6.5, −4.2, 2) | (21.85, 4.2, 18) | 197.992581 |
| Base / spring rivet | (6.85, −2.15, 0) | (11.15, 2.15, 3.24) | 29.322055 |
| Handle / operating handle | (−19.6, −8.25, 2.4) | (36.5, 8.25, 14.5) | 2511.063687 |
| Handle / hinge pin | (−17.9, −8.45, 5.4) | (−14.1, 8.45, 9.2) | 191.665426 |
| Bail / pull bail | (−36.5, −11.75, 2.2) | (1.65, 11.75, 11.5) | 1315.194288 |
| Bail / lower-Y rivet | (−5.6, −11.12, 3.4) | (−0.4, −6.25, 8.6) | 68.306968 |
| Bail / upper-Y rivet | (−5.6, 6.25, 3.4) | (−0.4, 11.12, 8.6) | 68.306968 |

## Group placement

The three groups are distinct definitions directly below Latch, with
no child components and the specified bodies owned by each group.

| Group | Origin (mm) | Local X / Y / Z axes in world frame |
| --- | --- | --- |
| Base | (−36.5, 0, 0) | +X / +Y / +Z |
| Handle | (−36.5, 0, 14.5) | +X / −Y / −Z |
| Bail | (−36.5, 0, 0) | +Y / +Z / +X |

## Requirements and inspection

| ID | Expected result | Inspection and acceptance |
| --- | --- | --- |
| LA-01 | Eight closed bodies, three groups, exact placement and body ownership as above. | Measure each body and match independently by bounds and volume. Coordinate and origin error ≤0.0001 mm; volume error ≤0.05 mm³; axis-component error ≤1e−8. No extra body-owning definitions or placements. |
| LA-02 | Galvanized steel for seven bodies, spring steel for the locking spring. Density 7.85 g/cm³ for all; colors #B7BDC2 and #9EA5AB respectively. No unintended interferences. | Inspect material, density (≤1e−9 g/cm³ error), mass (≤1e−9 kg from volume × density), color and complete interference report. No reported interference, unchecked body or truncated report. |
| LA-03 | Four sheet bodies have the required developed geometry below. | Inspect each independently matched sheet definition with SolidCraft flat-pattern summary. Exact rule names and counts; numeric limits below. |
| LA-04 | All eight bodies match the original independent production STEP. | Compare surfaces and volumes: distance ≤0.05 mm, volume difference ≤0.05 mm³, spacing 0.25 mm. Use the pinned eight-body STEP, not the current export. |
| LA-05 | The saved nominal model reopens with the same body ownership, poses, geometry, material, sheet development and no editable inputs. | Open the saved model, repeat the assembly checks and compare occurrence identities. |

## Sheet development

| Body | Thickness (mm) / K | Bend or roll checks | Cuts / pockets |
| --- | --- | --- | --- |
| Mounting foot | 2 / 0.40 | Four R0.6 bends, absolute angle 90° | Seven circles and one annular pocket |
| Locking spring | 0.7 / 0.42 | Roll 90° R0.8; roll 262° R1; both length 8.4 mm | One circle, no pockets |
| Operating handle | 1.6 / 0.40 | Two bends | Seven cutouts |
| Pull bail | 2 / 0.40 | Six bends | Two cutouts |

The foot's developed hole centers and radii (mm) are:

| Centers | Radius |
| --- | ---: |
| (38.5, 0), (52.5, 0) | 2.1 |
| (45.5, 0) | 1.6 |
| (45.5, ±15.299114858) | 2.05 |
| (20.5, ±10.699114858) | 1.95 |

The underside pocket at (45.5, 0) has outer R2, inner R1.6 and depth
0.4 mm from Z=0 to 0.4. The spring's flat size is
34.629645340118074 × 8.4 × 0.7 mm, with a Ø3.2 hole at (2.5, −4.2).
Use the exact cutout and pocket entries in YAML.

The developed hole centers and flat-size components have a 1e−6 mm
absolute limit. The remaining declared numeric sheet fields, including
thickness, K-factor, radii, angles and pocket depths, have a 1e−7
absolute limit in their respective units. Rule names and counts must
match exactly. The handle and bail check counts, not every individual
developed cutout coordinate or bend radius. Their formed geometry is
also covered by the independent STEP comparison.

## Execution and limitations

Run the single Latch product in full verification. The nominal assembly
and its saved reopen are checked without synthetic parameter edits.
Historical artificial part and linked-instance diagnostics are not
current product requirements. No moving joint, elastic preload, load,
fatigue, physical fit or fabricated-part tolerance is established.

## References

- [Independent source and STEP](../reference/README.md)
- [Design background](../README.md)
- [Verification guide](../../../../docs/dhf/architecture/verification.md)
- [Historical qualification](../../../../docs/dhf/history/design/models/components/latch/qualification.md)
