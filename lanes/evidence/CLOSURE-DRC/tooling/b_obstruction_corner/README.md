# PR (b): obstruction recipe + corner recipe in rt

Today only two-net EOL markers have a merged planner (eol_ripset.py). It can fully clean 15 of the 134 HEAD+QC DRC-FAIL units.
Lane scripts that worked (this dir, from epyc13 QC-DRC-REPAIR2/ref): eco_reroute_blk.tcl (ECO_BLOCK="LAYER x0 y0 x1 y1;..." in nm, obstructions
created before global_route and destroyed before write_db), eco_run_blk.sh, blkrun.sh, verify.sh, diag_corner.py.
rt already has the route side: hold_eco_internal_route.tcl reads OT_HEI_BLOCK_TSV ("x0 y0 x1 y1" um rows) + OT_HEI_BLOCK_LAYERS, but ONE list is
applied to EVERY listed layer; the corner recipe needs a different rect on M2 and on M3.

## What to add
1. eol_ripset.py (or a sibling drc_ripset.py) `plan --classes two-net,same-net,corner`:
   - same-net EOL keep-out (1 net in srcs, drc_truth REAL-CANDIDATE "own-metal cover < 0.999"): action rip that net; block spot on the marker layer =
     marker box grown 30 nm each side (EXTRACTED QC-DRC-REPAIR2 post 12-18 09:30: w457, w517, w537, w515_s, h17_n7_s8, h17_n9_s10 cleared; h16_n9_s11 left a short).
   - a two-net EOL marker that an earlier rip left at the SAME box (input: the previous result's marks): same block spot.
   - Corner Spacing M2 (REAL-CANDIDATE): rip the marker net; TWO rects, with vx = marker x0 - 14 nm, y0 = marker y0:
     M2 [vx-80, y0-36, vx+80, y0+34] and M3 [vx-27, y0-116, vx+28, y0+104] (EXTRACTED same lane 11:30: qfd_qc_su_lane_w_l1 3 of 3 cleared; an M2-only 70x30 nm rect did NOT work).
   - clock nets stay skipped (PR c). Metal Spacing M1 and M6: reported `no_lever`, never ripped.
   - output `block_<layer>.tsv` per layer (exists) and a per-layer manifest the route reads.
2. hold_eco_internal_route.tcl: accept per-layer block files (OT_HEI_BLOCK_DIR with block_M2.tsv, block_M3.tsv ...): each file's rects only on its layer.
   Keep OT_HEI_BLOCK_TSV behaviour unchanged. All obstructions destroyed before write_db (already so).
3. After the route: the written db must hold exactly the base's obstruction set (route_bind check --base-odb enforces it; add the count to the log).
4. Ceiling: when netinfo max_guide is above the computed ceiling, do not force it (DRT-0155 fires on a KEPT net's guide: cbf_q11 net86834, sle_stm_v1 _004720_, both not ripped).

## Tests and mutations
1. Planner: fixture marks (same-net M2, corner M2, two-net, clock-net, M1): actions = rip, rip, rip, skipped, no_lever. MUTATION: treat 1-net EOL as
   `not_this_class` -> red; rip a clock net without the flag -> red.
2. Rect arithmetic for the corner recipe on one known marker: exact four numbers per layer. MUTATION: drop the -14 nm shift or swap M2/M3 -> red.
3. Tcl model test (image): per-layer files create obstructions only on their layer, and 0 temporary obstructions remain in the written db.
   MUTATION: comment out the dbObstruction_destroy loop -> red; apply M2 rects on M3 too -> red.
4. A rerun cleans old block files (exists for block.tsv; extend to the manifest).
5. max_guide M8 with ceiling M7 -> ft empty and a note; max_guide M7 -> ft M7. MUTATION: keep the force -> red.
FALSIFIER recorded for the recipe itself: a rerouted net may be laid over a FROZEN neighbour (h16_n9_s11: Short M2 _03003_). The wave must run the merged
short scan and stop on shorts > 0; the planner should put the frozen neighbour's net in the rip set when it is inside the block rect.
