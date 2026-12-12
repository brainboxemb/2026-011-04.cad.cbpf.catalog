## Reference basis

The Simple MFT worktop is a photo-based study of the CRAFTMAKER ProStation S30
replacement worktop. The model covers the worktop plate, not the complete
workbench.

The product photograph shown below identifies the replacement worktop. The original front reference was used to estimate the hole and slot pattern. The local
2D expectation is kept beside it so the inferred layout can be reviewed without
opening SolidCraft.

Product photograph source: [CRAFTMAKER replacement worktop](https://cdn.myshoptet.com/usr/www.craftmaker.nl/user/shop/big/181_craftmaker-pro-station-s30-vervangend-mdf-werkblad-met-gaten-voor-20-mm-bankhaken.jpg?ff=1&x=1024&y=1024&q=85&ts=69836430&sg=38cb01fe). The local source is `craftmaker_s30_worktop.jpg`; the page uses its `_w320` derivative.

## Known dimensions

Published replacement-top dimensions used by the model are:

- 805 × 555 × 18 mm;
- Ø20 mm dog holes.

The front reference supports a 9 × 7 hole grid. The current nominal pitch is
76 mm in X and Y.

## Photo-based slot estimate

The front reference was aligned against the known worktop envelope and visible
hole grid. These values are estimates, not manufacturer specifications.

Eight slots are visible: two in each quadrant.

Current nominal values:

- slot width: **24 mm**;
- end-cap centre distance: **80 mm**;
- overall slot length: about **104 mm**;
- slot angle: approximately **45°**.

For each quadrant, the inner slot starts at diagonal grid ring 1
(`±76, ±76`) and extends outward. The outer slot starts at diagonal grid ring
3 (`±228, ±228`) and extends inward. The four diagonal ring-2 positions
(`±152, ±152`) are intentionally left without dog holes.

The model first chamfers the four external corners of the stock. A single
revolved radial profile forms the Ø20 mm bore and its 1 mm × 45° top lead-in.
A 9 × 7 rectangular feature pattern starts at the lower-left station and omits all twelve diagonal grid
positions at rings 1, 2 and 3. The eight ring-1 and ring-3 stations belong to
the slot ends; the four ring-2 stations are left without holes. The center
and its four immediate axial neighbours are also left solid. The model then cuts one diagonal slot and chamfers its top rim. A linear
feature pattern repeats that cut and chamfer together. Two feature mirrors
create the other quadrants. This leaves 46 finished circular holes and eight
finished slots without redundant circular cuts. The shared 1 mm × 45° top
chamfer gives Ø22 mm dog-hole entries and 26 mm slot entry width while the
through openings remain Ø20 mm and 24 mm wide.

The 76 mm pitch, 20 mm corner cuts and slot dimensions remain photo-derived
estimates.

## Reuse

The worktop is a standalone reusable CBPF component. Assemblies should import
`SimpleMFT` from this owner rather than duplicating the worktop geometry. Select MDF or another material
at the consumer using the public `with_material` interface; the geometry class
has no material or appearance constructor fields.
