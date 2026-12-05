# QC power closure, 2026-12-05

## Placed power grids

The hub's nine QC-PG-UNPOWERED rows are listed in `row_inventory.json`, with the kit inspected for each. Eight kits already have passing placement receipts. Four of these also have final-database PSM passes. A missing field means the corresponding receipt was absent at the inspected path.

On `cbn_q00__cldbcda913`, the fresh placement check found 5,208 disconnected shapes at all four NK children. Five other macros were connected. CODEX-D applied the FABLE-REVIEW-QC-HEAD PG-only ECO in `pg_eco.tcl` to a private copy of the 3_place database, using the NK view from the passing r002o CBF kit. The 2,584 signal pin definitions matched between the two kit LEFs. The obstruction rectangle sets differed only on M6, where 532 rectangles left the obstruction set. The Tcl verifies unchanged instance placements and net bindings during the master swap.

The ECO added 76,842 M6/M7 vias. OpenROAD reopened the written placement. The same pg_macro_reach checker measured 9 macros and 2,448 connected shapes, with zero disconnected. The smaller shape denominator reflects the new M6 supply pins. The original results remain in `ninth_place_before.json` and the new results in `ninth_place_after.json`.

The repaired placement is on epyc10 under `/srv/opentallas-scratch3/claude/CODEX-D/cbn_q00_cldbcda913_place/`. Its 3_place.odb, DEF and replacement LEF are pinned in `ninth_SHA256SUMS`. The source kit is the ninth-row entry named above in the inventory. Use its 3_place.odb, the replacement LEF at /views/qfd_tile_nk_a0c.lef and an empty writable /result with `pg_eco.tcl`. The historical Tcl always emits files named 6_final.odb and 6_final.def. The retained files here are named for their actual placement stage.

## Routed CBF power and FF timing

The original cbf_q00__cl1b5a6458 export begins 08580b90. With the corrected child FF model, its recorded retime had 936 internal violations and WNS −47.74 ps. The source of that retime is `old_library_hold.tsv`.

The newer r002o CBF database begins 61d58a29. It loads the corrected qfd_tile_nk_a0c FF library with SHA-256 5c67353c5afd15798cf20d5417153c4f55b11b87168b8676af2be79c43410d5a. Its measured TT setup is +11.74 ps. Its internal FF WNS is 0.00 ps. Its two failing input paths are arst_n at −108.15 ps and start_i[0] at −108.02 ps. Router DRC is zero from 5_2_route.json. Its original unmodified timing record and the other timing extracts use the kits' recorded 0 ps setup / 25 ps hold uncertainty profile.

`trace_contacts.py` compares the four instantiated NK children in a parent DEF to the real M6 stripes from the signed child DEF. For each stripe it counts written, same-supply M6/M7 vias that land on a crossing M7 strap with metal coverage. The signed child DEF archive hashes to b1dc715facc9571b887a993211201a600aa3da3080962c034a04bf5b7081f5f5. All 2,128 stripes had zero contacts in the old CBF. In the new CBF, all had contacts and the total was 76,842. Run `compare.sh REPAIRED.def UNPOWERED.def CHILD.def.zst NEW_OUTPUT_DIR` to exercise both controls. This geometric witness supplements the final database's whole-net PSM checks.

## SLE ECO record

For sle_st_a_v2__pv4242de79 attempt_3 ECO x1, the FF endpoint table reproduces −119.88 ps and 1,036 input-start violations. The local minimal profile permits parent qualification when the complete internal FF census has zero violations. The record sets release_qualified false and reports a missing parent PASS. TT setup is −4.67 ps. The ECO router count is zero. The archived export and the hub merged-DRC PASS both name ODB d1fd73cad5de. `sle_timing.json` pins the signoff, endpoint and router metric sources.
