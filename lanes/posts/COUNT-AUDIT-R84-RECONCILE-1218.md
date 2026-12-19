# COUNT-AUDIT R84 assignments (12-18 ~17:5x). Dry diffs and posts for COORD; nothing written to any ledger.

## (4) DIE-BOUND: remove the two superseded 12-12 rows (K6). The reader is a dict, the LAST row wins, so the new pins at lines 79/80 already rule; the old rows only hide behind file order
--- lanes/DIE-BOUND.tsv (live)
+++ lanes/DIE-BOUND.tsv (dry)
-QC	sle_cland_w517_n_s10_2	97b8d14d347f0f7f01ae8b5251ab894101cbcc035d3b02d2552ce99278d660c2
-QC	sle_cland_w457_e_s9	83ec8d8b6862694b3448f0fd0a887f6e37f8b4fce92017ee4ba01256ec0be499
(the two rows kept: QC sle_cland_w457_e_s9 dbc8f86a87b7... and QC sle_cland_w517_n_s10_2 fc082a9674e9... lines 79-80)

## (7) EXPORT-HOLD: remove the 12-12 rows that name superseded records of w457 / w517 (units counted since 13:41 on the repaired records c2ee9e19 / 0bd2451d; the held records f4c69f6a / e2a6ad29 and the signed-db 7b446a97 / 8695c210 are the OLD databases, never exported, not in the index). The w515 rows (5, 6, 10) and w517_n_200 (row 2) stay.
--- lanes/EXPORT-HOLD.tsv (live)
+++ lanes/EXPORT-HOLD.tsv (dry)
-f4c69f6abaafc0fabf5a88ff01efbd188f4344822fa0c18fb3f1d9fc0d826ed2	COORD 12-12: sle_cland_w457_e_s9 SIGNED record (rerun with the strap fix), DRC on a r
-e2a6ad29c607142770259c0e4f14585a049fe6f30d0c6c1ca661d51985f5b38e	COORD 12-12: sle_cland_w517_n_s10_2 SIGNED record (rerun with the strap fix), DRC on 
-signed-db:7b446a97c856	COORD 12-12 sle_cland_w457_e_s9: same
-signed-db:8695c2107536	COORD 12-12 sle_cland_w517_n_s10_2: same


## (5) w515 (sta_cland_w515_s_s10, I8 / K11), one-line recommendation
RECOMMENDATION: treat it like w457 / w517: SIGN-QC-HEAD-R2 enqueues the repaired record after `route_bind.py check` on its database, COORD lifts the three w515 EXPORT-HOLD rows (f42e2d95, f00770b9, signed-db ce672dce) when the record is indexed, and a DIE-BOUND pin + SWAP-ALLOWED row moves the unit; until then it stays counted on b12800051d24 (3 real markers, marked). Separately the hourly LEFT alarm is a FALSE alarm (counted database b12800051d24 is written by SIGNED-VERIFIED after the pick, so the pick-time database differs): fixed in code (PR below), no ack needed (UNIT-LEFT-ACK is for the plan).

## (6) .tally.last: track it
Today it is an untracked baseline (stage1_tally REVIEW-R27); a lost or older file switches the swap guard off or pulls a unit back (I3). Proposal: PR adds `.tally.last` to count_inputs.INPUTS + hub_coord.OPTIONAL_LEDGERS so the existing input commit step (count_inputs.dirty()) commits it; one-time hub step on your 'write now': `coord-commit.sh "track .tally.last" lanes/.tally.last` (adds it to git; 482 KB, one commit per publish).

## (8) v5n state (kv3_pv_v5n), EXTRACTED live 12-18
- counted: record 2a6e8560c6c0 / database 8c8a628d6759 (the Codex database, epyc10 codex_v5n_96/kit/stage1_bf_20261217_091812), router DRC 57, stage1 yes, signed no, basis EVIDENCE.
- the KV-PV-STRAP trimmed record 735a8c8753ac / 15eb2c3bef47 (epyc10 kv3_pv_v5n/kit/stage1_bf_20261217_070127) is indexed; it was counted 12-17 00:10 and was replaced by the Codex record at 02:41 (COUNT-CHANGES backfill row 12-18, cause not recorded in the ledgers).
- evidence/KV-TRIM-SPACING.tsv has a row for 15eb2c3bef47 (23 new M5 spacing markers, 2562 -> 2562): bound to the old database, so it attaches to nothing today (no trim-spacing mark on the counted record).
- marks: layout-to-replace (outline 1080x1520.64 -> 2160x1520.64, gate C3) and router-DRC>0 (57). No DIE-BOUND, SWAP-ALLOWED, EXPORT-HOLD or hold row names it. R84 says 37 M5 inst/net unresolved on the Codex database (CODEX-RESTART-1222 item 3).
- the unit stays counted on the Codex database; moving it needs a gate (like v7e / v5ne) and a SWAP-ALLOWED row.

## (9) K2: the "after drop" line stays (in main, #316); the 15 signed units whose stale DRC FAIL mark was dropped (sweep these first; in the tally as 'DRC FAIL MARK DROPPED'):
HEAD hd_turn_b; QC cbf_q01, cbn_q00__cld7bf7197, cbn_q01__cldd6ea846, sle_cland_w2104_s_s34, sle_cland_w457_e_s9, sle_cland_w517_n_s10_2, sle_st_a_v1__cl67389ecd, sle_st_a_v1__cl989804f6__cl18eece69, sle_st_a_v1__cl989804f6__cled3c1d7b, sle_st_a_v2__pv30dda31f__pv88773f93, sle_st_a_v2__pv30dda31f__pvd2ec7769, sle_st_a_v2__pv4242de79, sle_stm_v1__cl27746664, slw_st_a_v2__cl9f076a5c.
(15 units; w457 / w517 sit on freshly swept repaired databases and will show as proven or failed at the next sweep join: first check them, the other 13 have never been measured on the counted database.)

## K12: the hub-only inputs of the count (why a private copy differs: 760 vs 827 in the reviewer's replay)
Not in git / not in the lanes ledgers, read by routed_tier + stage1_tally: (1) ~/.local/state/fleet-viz/agidock_archive_index.json and its tier_record_cache/ (verified record bodies, kept for good); (2) release_tree_plan_cache.json (the counter cache); (3) ~/.local/state/ot-auto-export/ledger.json (count_hourly.LEDGER); (4) coord/signed-store/records/*/*.json.gz; (5) coord/autopilot/kit_wave.json + kit_wave_state.json (column holds, template aliases); (6) lanes/evidence/** subtrees (LAYERS2/pinsweep/results/<sha>.json, SIGNED-DRC-SWEEP2, OPS-LANE/routed-rechecks, KV-PV-STRAP gates), several untracked or large; (7) the baseline lanes/.tally.last and .tally.scan. A replay must copy all seven; my copy runs symlink evidence/ and copy the rest of lanes/, the index, record cache, signed-store, kit_wave files (copyrun.sh in my posts' scripts) and reproduce 827 / 410 exactly.

## PRs (this message): see the report for numbers
