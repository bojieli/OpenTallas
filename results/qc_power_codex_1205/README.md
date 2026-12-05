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

## Fresh final-database checks and the ROM-only merge

| Routed database | TT setup (ps) | Raw FF hold (ps) | Router DRC | Fresh final drt::check_drc |
| --- | ---: | ---: | ---: | ---: |
| cbf_q00__cl1b5a6458, 61d58a29 | +11.74 | −108.15 | 0 | 1,022 |
| cbf_q01, baafcca6 | +40.59 | −89.74 | 0 | 1,040 |
| cbf_q01, b43803d2, private PG ECO | +32.13 | +11.23 | 0 recorded on seed | 1,110 |
| sle_st_a_v2__pv4242de79, d1fd73ca | −4.67 | −119.88 | 0 | 541 |

Three router counts were read directly from the corresponding kit's 5_2_route.json. For b43803d2 the available evidence is the archived signoff record of seed 57e3e92b, which attributes zero to its 5_2_route.json. The archive metadata names an x2 export while its embedded signoff inputs point to x1. No raw 5_2_route.json was recovered for this arm. The PG ECO changed only the power geometry. The written NETS, COMPONENTS and PINS sections match the seed byte-for-byte, including all signal routing. The timing replay used the seed's routed SPEF and the edited ODB, with the exact child FF library. The archived SPEF was not re-extracted. The private export is epyc13:/srv/opentallas-scratch3/claude/CODEX-D/cbf_q01_57_pg/. The two cbf_q01 records serve as controls outside the nine target rows.

Each fresh drt::check_drc report in final_drc.json has its own SHA-256 and marker histogram. The hub records stock parent-level merged passes on baafcca6 and d1fd73ca. A stock parent-level pass on CBF permits additional unfilled child logic. For the actual NK build bfa23d1f, the child-layout inventory independently reproduced a static failure to establish a ROM-only-empty merge. Its eight ot_qwen_tile_lsl_rawfault_m3 instances have no matching database in the checked core inventory. Both node candidates match only 1,044 of 2,567 signal pins. The ROM wrapper candidate matches 527 of 528. See nk_subcore_static.json and the historical provider reference from results/qc_nl_legacy_terminal_1102. The wrapper contains logic around the raw ot_rom_4096x266_m8 macro.

The release milestone therefore remains open. Recover the rawfault layout with GDS SHA-256 4d0e45e3328e8b0341fa1c32ad3520984ddfe0d6c0db7f8d598e2a0268e6f470, match its physical pins and PG to the NK view, and recover or rebuild the exact node and ROM wrapper. Run merged DRC with those logic bodies filled and only the raw ROM empty. The referenced rawfault archive is on retired intel1. Its recorded relative archive path was absent on the permitted hosts checked.

In parallel the routed 61d58a29 hold experiment legally placed four HB4s at each of the two failing capture pins, removed seven filler cells and selected ten signal nets. Global routing emitted hei_grt.odb. The incremental detailed-route result and post-ECO timing were pending at the measured negative result. The hub's one-shot codex-d-qc-1205-collect.service collects this arm, both PSM checks and the permissive parent-level merged runs into the lane post. It runs fresh final DRC if the hold arm produces a final database. Production kits, holds and counts were not changed.
