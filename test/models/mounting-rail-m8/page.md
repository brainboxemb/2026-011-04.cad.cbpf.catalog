## Mounting rail

Generic galvanized M8 mounting rail, modelled as a **27 × 18 × 1.25 mm**
C-profile. The standalone CAD example is **250 mm** long; the retail reference
product is sold as a 1 metre rail.

This type of light installation rail is also commonly seen at originally
German DIY/building-supply chains in the Netherlands. Its profile and punch
layout resemble the **MÜPRO MPC 27/18 system**.

## Repeating hole pattern

One **100 mm** repeat consists of:

- **Ø12.5 mm** round hole;
- **10 × 6.4 mm** longitudinal slot;
- **Ø12.5 mm** round hole;
- **15 × 8.4 mm** transverse slot.

The four feature centres are **25 mm** apart. Only `length_mm` is editable. Independent native sketch patterns retain every
complete round or slot profile, including partial 100 mm repeats, for lengths
from 50 to 2000 mm. The transverse cut is suppressed below 91.7 mm and
reactivates natively when the first transverse slot fits. At exactly a profile's
end threshold it touches the rail end; this is a geometric inclusion rule,
not a claim of adequate manufacturing edge clearance.

The historic 250 mm explicit-repeat example had eight openings. The new
length-only 250 mm example has ten. The original STEP is retained and the
actual length-driven model verifies the two additional openings against it.
Both the corner and full Simple MFT assemblies now use the length-driven
component. The obsolete explicit-repeat model is retained in Git history,
not as an active diagnostic model.

## References

Product/photo reference:
[HORNBACH — DRESSELHAUS M8 mounting rail](https://www.hornbach.nl/p/dresselhaus-montagerail-t-b-v-m8-draadeinden-en-buisklemmen-1-meter/12515908/).

Possible additional geometry references:
[MÜPRO MPC 27/18/1.25 data sheet](https://www.muepro.de/out/media/DATENBLATT_MA_MPC-SYSS_VZ_DEU_DEU.PDF)
and
[MÜPRO MPC European Technical Assessment](https://www.muepro.de/out/media/EUROPAISCHE_TECHNISCHE_BEWERTUNG_ETA-25-1243_MPC-SCHIENEN.PDF).

The MÜPRO documents are used as generic 27/18 references.
