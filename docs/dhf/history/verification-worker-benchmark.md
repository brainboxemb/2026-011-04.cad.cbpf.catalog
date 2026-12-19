# Historical worker benchmark

### Controlled S85 benchmark (#387)

[Run 47358801890](https://github.com/brainboxemb/2026-011-02.cad.solidcraft/actions/runs/47358801890)
used the same four-CPU runner, runtime and wheel, independent outputs and
the sequence 1/3/2/4/1 workers. All five runs passed 14 variants, 93 native
edits, 1274 verification rays and 30 native snapshots, with identical
verification inventory signatures and unchanged geometry criteria.

| Workers | Native elapsed (s) | Peak sampled cgroup memory (MB) |
| --- | ---: | ---: |
| 1 (mean of two) | 96.93 | 542 |
| 2 | 58.82 | 810 |
| 3 | 52.79 | 949 |
| 4 | 51.10 | 1156 |

Three workers reduce wall time by 45.5% relative to the serial mean.
Four workers gain only another 1.70 s at increased CPU and memory cost.
Therefore the CBPF catalog uses three workers, with the serial fallback retained.
Batching independently reduced full-catalog view.pick calls from 637 to 65
and model.faces calls from 163 to 96 without removing any rays or checks.
Different CI runner timings do not establish an isolated batching speedup.
STEP comparison tolerances and sampling remain unchanged.

