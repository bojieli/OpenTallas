# PAIRABS M8 routing experiments

These scripts discriminate three changes to existing KV parent CTS checkpoints at
the 833 ps project target. The global-router runs are **ESTIMATE**. They retain
the full design net population and original clock connectivity, use provisional
clock/placement, and strip the parent PG and parent routing obstructions before
routing. They do not exercise canonical timing or count as routed exports.

- `exact` preserves the parent DB's ports and replaces M4/M5 blanket
  obstructions with rectangles from a child-geometry-derived LEF. Additional
  child PIN metal outside the original port is carried as OBS. Other obstruction
  layers and macro placements stay as in the widened comparison.
- `channel` uses two noninverting buffer cells to split selected two-terminal
  standard-cell crossings into hops whose bounding boxes clear the macro
  footprints. The experiment keeps unresolved crossing nets intact. Positions
  are provisional and require native legalization for a retained implementation.
- `stagger` displaces alternating macro rows within the comparison outline.
  A placement screen excludes macro collisions. Standard cells in each newly
  occupied strip move into the corresponding vacated strip for GRT. Native
  legalization still applies before detailed routing.

`run-arm.sh FAMILY MODE OUTPUT` uses the ot6 tool image as the caller UID. Launch
it with `ot-run` on a build host from the PAIRABS scratch directory containing
the Tcl files and `input/FAMILY.odb`, `input/make_tracks.tcl`, and (for
`exact`) `input/FAMILY.exact.tsv`. `prepare-exact.py BASE CANDIDATE ...` emits
the guarded TSV. Supply physical inputs by the SHA-256 inventory on the hub
under `lanes/evidence/CODEX3-PAIRABS`.

The strict router only writes a successful guide and ODB when global route
returns successfully. Runs with an overflow of 1,000 or more are stopped at
global route. Stage 1 requires native detailed routing and export, router DRC
from 5_2_route.json, a separate fresh DRC diagnostic, and the all-layer short scan.
