# Truthful abstract seam allocation workload

The stock planner projects 172,102,115 obstruction rows for the exact native r21 W14a checkpoint. The 264 `hd_tile` placements account for 110,179,872 of those visits. The authoritative per-type census `observations/plan-work-census.log` comes from the same checkpoint, 600 µm tiles, and the 2.7 µm offset. These counts include repeated transformations of identical library geometry at each physical placement.

A read-only control used 12 actual `hd_tile` placements with R0 and MY orientations. The original implementation visited 5,008,176 local rectangle shapes and completed in 66.91 s. The cached implementation ran in 6.76 s. The two executions emitted the same ordered 182,897 intervals with identical coordinates. The sample's 9.90× improvement is for the obstruction projection phase. Extrapolating the original sample to the exact whole-die workload gives about 38.3 CPU minutes for that phase at the measured throughput.

The source caches oriented master rectangles and applies the original band-intersection criteria. It preserves the existing layer width, routing guide, block obstruction and terminal-placement rules. It is on the review branch at `29e229f5b9a`, with 34 focused tests passing. The already-running serial allocator keeps its stock implementation. Its continuation archives the existing exact seam assignment before applying pruned cuts.

Raw evidence is under `epyc9:/srv/opentallas-scratch2/claude/academic-wide-1201/head_r21_native/observations`:
`plan-work-census.log`, `seam-cache-bench.log`, and the two-second `plan-perf.data` CPU sample.
