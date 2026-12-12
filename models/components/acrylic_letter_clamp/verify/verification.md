# Acrylic Letter Clamp

The clamp holds a flat acrylic character on a 60 × 10 mm slat. Two short
hooks extend 4 mm under the wood edges. The frame is 70 mm long and each jaw
is 54 mm long. The default has three dovetails per jaw at Y −20, 0 and +20.
The two-key source option has centers at Y ±10. The letter H is rotated
90 degrees about Z and is 60 mm across the wood.

| Check | Method and expected result |
|---|---|
| AC-01 | Measure five closed solids; bounds in model.expected.yml |
| AC-02 | Independent volume: three-key frame 10746.832330369005 mm³; each jaw 1750.432253652193 mm³; letter 6370.832763209781 mm³ |
| AC-03 | Section: 4 mm underlap per side, 52 mm gap, wood Z0–10, frame Z−3.2 to 13 |
| AC-04 | Three keys per jaw, or two on a source rebuild; pitch 20 mm; wider inner end and foot |
| AC-05 | Letter H spans X ±30, Y ±26.8854655, Z13–16; rotation 90°; inboard keys flush with Z13 |
| AC-06 | R0.2 rounds on blank and arms and opening corners; final guide edges remain open under CBPF #982 |
| AC-07 | Check zero positive-volume intersections among five components; linked jaw definition |
| AC-08 | Two-key independent reference: frame 11254.57847193849 mm³; each jaw 1526.222303770804 mm³ |

Bounds tolerance 0.0001 mm; volume tolerance 0.05 mm³. Reference script uses
CadQuery and fontTools offline. Source selection is not a saved-document
parameter edit. Pitch remains an associative length. The default H is centered
using its baseline; other glyphs may need longitudinal adjustment and rounded
glyphs can overshoot the nominal capital height. Their actual fit is not tested.
Snap fit, retention and remaining guide fillets are open.
