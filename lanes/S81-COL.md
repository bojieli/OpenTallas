
## 27 Dec 01:0x PST - WARNING from COL-REBUILD: flaw in the core-master swap (run/swap/swapcore.py, used by run/bprep.sh, bprep.keep0915.sh and mjob2.sh in OPEN-BOARD/S81-COL-1225)
- swapcore.py changes a station core's master (XS4 D2) and keeps the old routed wiring. It checks size and pin names only. The new master's M4/M5 obstruction differs, so old wires can cross it.
- The first route pass releases only the nets in w/o/v4nets.txt (--extra-nets) plus moved pins; frozen wires over the new obstruction stay. The view check (coreblk) looks only for core metal the view LACKS, not for wires over view obstructions.
- MEASURED: pvee6f8140 first short scan: 160 macro overlaps (M5 152, M4 8), 125 nets, 0 of them released, all on u_bound.u_u_r0_u_t2 (base566_x2c3). The scan stopped the run (rc 8), so no bad database was produced.
- Fix (COORD agreed 27 Dec): run the flow's short scan (--die-pads, --pins-json) on the pre-route database adopt/reviewed.odb and append the nets of macro_sites to w/o/v4nets.txt before the route. No check changed. Tool: hub ~/coord/lanes/evidence/COL-REBUILD/run/obsnets.sh W.
- Any column (or other block) rebuilt by swapping masters on a routed database has the same exposure: check its sign-off chain ran the short scan and reports macro overlaps 0.

## 27 Dec 03:5x PST - CORRECTION to the COL-REBUILD swap warning above
- "Append to w/o/v4nets.txt" is NOT enough on a column's first launch: onepass3h.sh line 7 (when w/o/v4_old is absent) rewrites o/v4nets.txt with the via-conflict nets only, so appended nets are lost. It holds only on a relaunch.
- What works: keep the nets in a separate file and merge it after line 7. COL-REBUILD uses w/o/release_extra.txt (run/extra.sh) + run/patch_op_extra.py on its private onepass3h.sh, under hub ~/coord/lanes/evidence/COL-REBUILD/.
- MEASURED: pv81a5dbf4 (list preserved) first short scan: 0 macro overlaps.
