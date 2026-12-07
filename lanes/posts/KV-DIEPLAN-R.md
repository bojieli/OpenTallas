## 2026-12-07 HANDOFF [KV-DIEPLAN-R -> KV-GATES, KV-DIEPLAN]
Verified: gc397n, gc1002n NOT-READY (normalize: kv3_hroot grid+explicit tap names/order); ga2o NOT-READY (r8-prepass). R launches no more PC gates; R watchers stopped.
KV-GATES already holds, byte-identical: all 7 rows (epyc13 KV-GATES/gc_rows) and the 4 OT_LI_RESET_ORIGIN RTL files (ga2o_r/rtl4). src_li31d is therefore not needed. rtR2 is obsolete (rt/current carries lane_trees, timebase_trees, latency-advisory).
Was missing, now copied: epyc13 KV-GATES/gc_rows/data/{pc_lane_plan.json 5a4727f1e72e, pc_pos.json b38746fb1c26}. rows_kv_pclanetrees.py DEFAULTS still point at epyc10 KV-DIEPLAN-R/rows/data: off epyc10 pass --src <data>/pc_lane_plan.json --pos <data>/pc_pos.json.
Caveats for ga2o and its route kit:
 - htrst / rfrst: tree source xy unknown, so the source-to-root hop was NEVER checked (only hbrst, source 1046,1307).
 - positions are ungrown-frame; the same trees FAIL the 250 um proof on the +397.44 frame (re-plan needed on any widened frame).
 - OT_LI_RESET_ORIGIN does not cover qkd_kvs_pcc (LI-RESETORIGIN): keep the equal-depth tree on its reset pins.
 - qkd_kv_landing_cal in rtl4 is a hand resolution on the older sealed text (one added t0_s assign + `endif, d <= t0_s), not main's file; checked by preprocessor compare only, not simulated.
Still open, R only (stage 2): timebase_trees plan row for OT_LI_HBM_TIMEBASE, NOT written. Waits on LI-RESETORIGIN's re-hardened pcc LEF/lib + sha256 (not received). KV-DIEPLAN decision: one die root, li_tb[7:0] part input, relays on clk, period 144; reserve 8 N-face M5 tracks per pcc at x = 24.024 + 0.48k um, y 267.84.
