# Historical verification method measurements

Dated research retained from the verification strategy. These measurements do not establish current runtime performance.

## 4. Evidence for the decision — prior measurements

The S123 investigation
([CBPF Change 0297, comparative verification benchmark](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2d4c1da4fd1e26320db7e8cc33b7306a8caf6033/docs/dhf/changes/0297-native-exploded-views.md))
compared the alternatives before this i003 correction. No new comparative benchmark
has been executed here.

The S123 local benchmark detected a shifted hole with unchanged volume
and bounds using analytic topology or a top mask; the top mask missed
a thickness change. The 100-hole plate took 2.89 ms for cylinder/plane
observations, 276.93 ms for warm mesh projection, 29.33 ms for STEP export,
86.65 ms for STEP import and 250.97 ms for common-volume Boolean
comparison (median of five warm repetitions, local OCCT). These are not
SolidCraft inspect.compare times. In particular, do not introduce a
rendering dependency or substitute a raster mask for the existing
0.05 mm reference tolerance. The diagnostic uses the same SolidCraft
version as the current catalog but does not change its accepted CBPF pin.

S123 subsequently measured SolidCraft 0.57.0 directly, five paired warm
repetitions after warm-up, one persistent session per model:

| Native operation (median ms) | 12 holes | 100 holes |
| --- | ---: | ---: |
| inspect.measure | 0.905 | 1.018 |
| model.faces | 28.334 | 222.521 |
| inspect.silhouette (600 rows) | 16.319 | 15.211 |
| screenshot (700 × 600) | 69.385 | 133.879 |
| STEP export | 2.026 | 7.162 |
| STEP import | 72.742 | 604.921 |
| inspect.compare | 3770.773 | 7544.050 |

Compare spacing was 0.25 mm, tolerance 0.05 mm; the reference was a
self-export, not independent design evidence. The sampled calibrated top
mask detected a shifted hole and changed width but missed thickness.
Cylinder centres missed both width and thickness; combine with nominal
dimensions. Use native silhouette only for an explicitly visible occupancy
requirement, not as a substitute for complete 3D parity. Its RPC is faster
than screenshot generation, but neither result establishes catalog-wide
speedup. See the [native plate diagnostic](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/47922042964/job/146987372170).
Publication-only model previews are not design assertions; the independent
DEV qualification omits redundant previews as described in [CI](../architecture/ci.md).

The native benchmark includes RPC and response decoding, not building the
part, executing assertions or local mask sampling. The prior deliberate
12-hole deviations were:

| Incorrect result | Bounds/volume | Cylinder centres | Sampled top silhouette | STEP comparison |
| --- | --- | --- | --- | --- |
| Shift one hole 3 mm | Miss | Detect | Detect | Detect |
| Width +1 mm | Detect | Miss | Detect | Detect |
| Thickness +1 mm | Detect | Miss | Miss | Detect |

Thus native measurement plus targeted analytic topology detected all three
tested errors; no single cheap observation did. The native PNG screenshot
was timed but not compared against an independent expected image in this
experiment. The sampled silhouette is not a full-raster dimensional
comparison. Native STEP comparison, not STEP serialization, dominated
the tested exchange cost. None of these observations proves the same
coverage or performance for arbitrary geometry.

The catalog has already used this principle in
[Change 0001](../changes/0001-independent-profile-verification.md).
For the Wood LED Display mitred profiles, both the generated body and the
imported independent reference were checked against one independent analytic
profile. Ten physical pairs passed; direct sampled comparisons fell from
21 to 15 and the native profile phase was 0.0991 s total. The summed remaining
compare time changed from 246.37 to 166.73 s across different runs; this is
not a controlled end-to-end speedup. Immutable references and other
obligations remained unchanged.

### Supplementary i003 direct STEP witness (Bolted Flange)

The published native STEP candidate was read by CadQuery/OCCT and
compared with the independent design dimensions, not with a second
STEP or a candidate-derived expectation. One closed solid, bounds,
volume, expected cylindrical geometry and open bore axes passed.
Median import plus direct inspection was 23.951 ms over seven warm
local repetitions (import 11.000 ms, inspection 11.125 ms measured
separately). The inspection included validity, geometry and line/face
intersections. Export/build time and SolidCraft RPC overhead were
excluded; these numbers are not a controlled comparison with the
native benchmark.

The example also exposed a coverage gap: a broad volume band consistent
with the proposed dimensional tolerance can admit an unintended
small pocket. Expected holes alone do not rule out additional features.
Any such relaxed volume criterion requires sufficient independent
geometry coverage, not simply fewer or less strict numeric assertions.
The existing complete verifier remains unchanged.

See [Change 0019](../changes/0019-i003-independent-verification-pilot.md)
for exact STEP provenance, actual results and local reproduction scripts.
No CadQuery dependency or new recurring verification gate is introduced.

