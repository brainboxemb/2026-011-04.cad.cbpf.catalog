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

## Luxury variant

The Luxury version rounds two junctions of one relief, repeats that R2 fillet with a six-position circular pattern, and rounds the continuous upper perimeter. The owner accepted both visual designs. The independent volume comparison and its Luxury-specific limit are described in the verification specification. The grouped cut-and-fillet pattern remains a separate CBPF capability request (#975).
