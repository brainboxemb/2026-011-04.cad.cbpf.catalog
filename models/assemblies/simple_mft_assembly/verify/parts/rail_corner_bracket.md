# MFT Rail Corner Bracket — design verification

The PETG bracket supports two perpendicular 27 × 18 mm M8 mounting rails
beneath an MFT worktop. The triangular block is closed from the print-bed
datum to the worktop. The two 6 mm feet retain the original rail seats.
Bolt tool passages have 45-degree roofs. The driver passage rises from
the underside and tapers into the countersunk screw seat.

| Dimension | Nominal |
| --- | ---: |
| Arms / fixing wall | 75 / 5 mm |
| Triangular block leg / total height | 55 / 33 mm |
| Support foot / outside corner radius | 6 / 18 mm |
| Rail hole diameter / stations | Ø8.5 / 12.5 and 62.5 mm |
| Rail hole height from local bottom | 19.5 mm |
| Worktop screw / seating diameter | Ø5.5 / Ø10.5 mm |
| Driver entry / center | Ø14 / (20, 20) mm |
| Bolt tool passage | 14 mm width; 45-degree roof |

Local Z=0 is the support-foot underside. The rail sits at Z=6..33 mm.
The nominal screw seating diameter occurs at Z=28; the tapered passage
begins at Z=26.25 and reaches the Ø5.5 bore at Z=30.5. Both installed corner brackets use the standard 12.5 and 62.5 mm stations on both arms.

| ID | Expected result and method |
| --- | --- |
| MB-01 | One closed body; nominal bounds (−18, −18, 0)..(75, 75, 33) mm and volume 58804.35659717896 mm³. Independent CAD reference; errors ≤0.0001 mm and ≤0.01 mm³. |
| MB-02 | Four rail bores R4.25 at the specified stations, Z=foot+13.5, and R18 foot quarter cylinder. Check axes, radii, area and clear through-bore rays. The four horizontal bores retain cylindrical length wall thickness minus 0.4 mm. The R18 curved foot has cylindrical height foot thickness minus 1.6 mm. |
| MB-03 | Coaxial screw and driver passage; nominal cone apex (20,20,33.25), axis −Z, half-angle 45 degrees. The cone and R7 driver cylinder have trimmed surface areas 153.080408 and 711.824806 mm². Check the cone and screw bore at baseline and the trimmed driver cylinder after edits, using independently derived areas. The 0.4 mm entry cones retain the nominal bore radii; check all six cone apexes, signed directions and areas. |
| MB-04 | Check all thirteen published dimensions, PETG prototype and existing material and fixing-pattern witnesses. Run nine cumulative edits against the independent geometry table. |
| MB-05 | Verify both consuming assemblies, including both installed brackets. No unintended interferences, original placement frames and original rail/insert references retained. |
| MB-06 | In the independent reference, require zero positive-volume interference for the four complete tool sweeps and the Ø10.5 screw-head insertion. A 0.1 mm radial witness shell at the actual screw seat must be fully supported. Use Ø14 tool sweep at the nominal 5 mm wall and Ø13 at the 6 mm edited wall; 14 mm is not guaranteed for the thicker wall. |

The reproducible independent geometry is in
`reference/finished_corner_reference.py` (CadQuery 2.8.0). The original closed but unfinished geometry remains in `reference/support_free_reference.py`.
The outer edges are beveled 0.8 mm before the openings are cut. At six convex three-way corners, the three 45-degree planes meet without an additional triangular cut. Each corner follows the independently defined pairwise plane constraints; the resulting volume differs by 0.256 mm³ from the alternate clipped-corner style. The bottom remains at Z=0. The inner rail corner and tunnel mouth geometry remain unchanged.

The old upper/lower gusset dimensions are replaced by one corner leg
and screw-seat thickness. The thickness edit uses 4.5 mm instead of
the former 6 mm upper plate edit, to preserve screw-seat material
when the tool passages and screw-center edits interact. The obsolete
lower-plate thickness is removed; the nine other edit transactions
retain their independently specified dimensions.

The original production STEP is immutable and describes the former open
bracket. Its nominal volume is 50452.76362585045 mm³. The new design
intentionally adds 8351.59297132851 mm³ relative to that reference.
The earlier asymmetric upper bracket (61953.10531006265 mm³) is historical; it is no longer installed in the current MFT.
Neither the geometric checks nor the 45-degree roof design establish
slicer performance, actual fastener clearance, printed strength or creep.
