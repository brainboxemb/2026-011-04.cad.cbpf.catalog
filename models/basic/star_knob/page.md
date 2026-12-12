## TEST review status

This temporary review intentionally displays the earlier buildable Standard and Luxury geometry (source `384429946fcc398a7d324a43e2c3cdceb2314d25`). The Luxury selects the two nominal junction edges of one relief and repeats the fillet six times using a separate circular pattern; the requested grouped cut-and-fillet pattern remains blocked by [CBPF #975](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/975). The independent volume check is unchanged. This branch is for live TEST review only; the original model development remains in [PR #438](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/438).

## Design source

[Original tutorial](https://www.youtube.com/watch?v=4-Mcu9bwIks).

The tutorial corrects the initial head diameter to Ø54. The 35 mm height,
Ø28 stem, 16 mm straight rim and R130 crown remain unchanged. The relief
sketch is on XY at Z=0. The video projects the outer ring and dimensions
an arc R17 and its inner distance to the knob center at 22 mm. It then
replaces that arc by a complete circle. Our circle center is therefore
39 mm from the Z axis. A 40 mm extrusion cut and a six-position circular
feature pattern form the grip. The first relief is on +Y.

The three-point crown remains parametrically calculated pending general
sketch radius and constraint support. The lower stem has a centered Ø10 blind hole, 20 mm deep, a R2 shoulder fillet and a provisional 1 mm lower outside chamfer. The current Hole API does not expose the tutorial's 118° drill-point angle; the bore floor is flat. The shoulder and lower bevel are applied before drilling. The component has a yellow display color; no thread or physical material has been assigned.
