# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-17 18:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 7, 'DRT-BOX-STALL': 2, 'GRT-LABEL': 1, 'YOUNG': 29, 'NO-DATA': 15, 'KEEP': 13, 'PROGRESS': 16}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-1561730 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 17.9 | last meaningful line 15.3 h ago (86/86 lines) | NO-PROGRESS: no new non-iteration log line for 15.3 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc14 | otc-3468503-21646 | 3468503 | stats_before | 47.1 | last meaningful line 25.4 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 25.4 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc14 | otc-3566731-4650 | 3566731 | stats_before | 24.7 | last meaningful line 20.9 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 20.9 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-1396890 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 17.4 | last meaningful line 16.8 h ago (99/99 lines) | NO-PROGRESS: no new non-iteration log line for 16.8 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-1919420 | dsdv_slice_lepw_mus_C__t1 | 5_2_route | 16.2 | drt_violations best 1664 last 1664 rows 12 | before-window best 173271, window best 1664 | R5 iteration 10 report: 1198  | DRT-BOX-STALL: iteration 10 report: 1198 of 2424 markers inside one 100 um box at x650 y-50 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-2612202 | dsdv_slice_lepw_mus_C__t1 | 5_2_route | 15.9 | drt_violations best 4039 last 4039 rows 9 | before-window best 195632, window best 4039 | R5 iteration 5 report: 3613 of | DRT-BOX-STALL: iteration 5 report: 3613 of 4745 markers inside one 100 um box at x500 y800 (> 1 | REPORT-ONLY: detail route with falling or in-box m |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t2-3896853 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 17.3 | overflow best 0.3003 last 0.426 rows 1282 | before-window best 0.3003, window best 0.3568 | NO-PROGRESS: overflow best 0.3568 vs 0.3003 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc9 | otc-4181327-5958 | 4181327 | s2close.queue | 12.4 | last meaningful line 12.3 h ago (9/9 lines) | NO-PROGRESS: no new non-iteration log line for 12.3 h | REPORT-ONLY: lane-own kit (PLACE-S81-LEAF decides; |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc8 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-3771023 | dsdv_slice_lepe_nh_mus_C__t1 | 5_1_grt | 37.3 | grt rounds 3 overflow 5:65869 -> 10:54166 -> 15:46176 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r87bd89c1f-2696542 | s2eco-dp_kv3_pc_v1 | route | 3.2 | last meaningful line 0.1 h ago (518/518 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8c6505067-3427940 | s2eco-dp_kv3_pc_v1 | route | 2.5 | last meaningful line 0.0 h ago (509/509 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v6n-3750443 | s2eco-dp_kv3_pv_v6n | - | 2.1 |  | NO-DATA: no log found |  |
| epyc10 | s2wide_680927 | s2wide_680927 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | so_1060853_ff_86648 | so_1060853_ff_86648 | - | 2.1 |  | NO-DATA: no log found |  |
| epyc10 | so_1060853_tt_86648 | so_1060853_tt_86648 | - | 2.1 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-bk_sel__t2-1314963 | s2eco-bk_sel__t2 | route | 2.5 | last meaningful line 0.2 h ago (632/632 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8f64f1de3-2289739 | s2eco-dp_kv3_pc_v1 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8f64f1de3-2473081 | s2eco-dp_kv3_pc_v1 | route | 4.1 | last meaningful line 0.2 h ago (528/528 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-2310808 | dsdv_slice_lepw_mus_C__t1 | 5_2_route | 6.8 | last meaningful line 0.5 h ago (389/390 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Wi-2726518 | kv3_hub_Wi | abstract_exact | 19.0 | last meaningful line 0.3 h ago (7/7 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1n-2750468 | kv3_pv_v1n | 3_3_place_gp | 3.1 | overflow best 0.1949 last 0.1949 rows 36 | YOUNG: stage 0.7 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t8-3142885 | ot_s81sl_leaf__t8 | 5_1_grt | 3.0 | last meaningful line 1.5 h ago (349/1366 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t3-1476583 | svc_hi_dsdv_svc_rs__t3 | 3_5_place_dp | 3.5 | last meaningful line 0.5 h ago (88/88 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-1959111 | svc_lo_dsdv_svc_rs__t7 | 4_1_cts | 4.8 | last meaningful line 0.3 h ago (117/117 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc7 | otc-1404434-18926 | 1404434 | do | 3.5 | last meaningful line 0.0 h ago (7857/7857 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc7 | otc-30782-11296 | 30782 | parent | 0.0 |  | NO-DATA: empty log |  |
| epyc7 | otc-3193390-1826 | 3193390 | abstract_exact | 0.7 | last meaningful line 0.3 h ago (7/7 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | otc-373306-2865 | 373306 | route | 2.5 | last meaningful line 0.1 h ago (497/497 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc7 | otc-3993530-6106 | 3993530 | merged.clip | 0.2 |  | NO-DATA: empty log |  |
| epyc7 | prd-s2eco-ot_s81sl_leaf__t23-3888461 | s2eco-ot_s81sl_leaf__t23 | route | 2.4 | last meaningful line 0.1 h ago (495/495 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc7 | prd-s2eco-ot_s81sl_leaf__t40__cl86ea32b3-3299963 | s2eco-ot_s81sl_leaf__t40 | route | 2.7 | last meaningful line 0.1 h ago (492/492 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc7 | so_2795398_ff_41730 | so_2795398_ff_41730 | sta | 0.9 | last meaningful line 0.0 h ago (84944/84944 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | so_3015161_ff_34180 | so_3015161_ff_34180 | sta | 0.8 | last meaningful line 0.3 h ago (5731/5731 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | so_3015161_tt_34180 | so_3015161_tt_34180 | sta | 0.8 | last meaningful line -0.0 h ago (61300/61300 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | so_3305020_short_32f18cae4d | so_3305020_short_32f18cae4d | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | so_3431177_ff_58392 | so_3431177_ff_58392 | sta | 0.5 | last meaningful line 0.1 h ago (5783/5783 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | so_3431177_tt_58392 | so_3431177_tt_58392 | sta | 0.5 | last meaningful line 0.1 h ago (6198/6198 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | so_3450165_ff_23702 | so_3450165_ff_23702 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc7 | so_3450165_tt_23702 | so_3450165_tt_23702 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc7 | so_3532038_pg_16567 | so_3532038_pg_16567 | pg_check | 1.8 | last meaningful line 0.2 h ago (73/73 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v6ne-3851185 | s2eco-dp_kv3_pv_v6ne | - | 2.4 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t75-2938397 | s2eco-dp_ot_s81sl_leaf__t75 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc8 | s2wide_3089657 | s2wide_3089657 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | so_1471988_short_d9bcc3a938 | so_1471988_short_d9bcc3a938 | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | so_2955889_pg_88290 | so_2955889_pg_88290 | pg_check | 0.1 | last meaningful line 0.1 h ago (16/16 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | so_4153143_pg_55672 | so_4153143_pg_55672 | pg_check | 0.6 | last meaningful line 0.1 h ago (35/35 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | otc-2854641-1255 | 2854641 | s2close.queue | 1.7 | last meaningful line 1.5 h ago (10/10 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel2 | dpkit-slw_su_c__cl19bb38ef-4133671 | slw_su_c | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (8797/8798 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_col_h9_r0_p1__t1__pv697f40c9-1329693 | s2eco-dp_col_h9_r0_p1__t1 | - | 1.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r0_p1__t1__pv8c197f8e-1971491 | s2eco-dp_col_h9_r0_p1__t1 | - | 0.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-2655920 | col_h10_r0_p1__t1 | 4_2_tapbal_grt | 3.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t6-2507569 | dsdv_slice_c1x_C__t6 | 5_2_route | 21.2 |  | KEEP: S81-DSDV-PREFLOOR/c1x_t6.m11b	S81-DSDV-PREFLOOR	KEEP 12-17: c1x_t6 M11 LAYER ARM |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-1644859 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 21.7 |  | KEEP: dpkit-svc_lo_dsdv_svc_rs__t3-1644859	S81-SVC-OWNER	KEEP 12-17 09:19 PST e7 cap20 |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3148405 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 42.6 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-3416314 | svc_lo_dsdv_svc_rs__t7 | 3_5_place_dp | 42.4 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t3-3195724 | svc_lo_dsdv_svc_rs__t3 | 4_1_cts | 13.4 | last meaningful line 1.3 h ago (15371/15371 lines) | PROGRESS: log still growing |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t6-2305132 | svc_lo_dsdv_svc_rs__t6 | 3_3_place_gp | 11.7 | overflow best 0.2228 last 0.4485 rows 1209 | before-window best 0.297, window best 0.2228 | PROGRESS: overflow improved 25.0 % in window |  |
| epyc10 | s81colmerge_arml_merge | s81colmerge_arml_merge | route | 47.3 | last meaningful line 0.0 h ago (3242/3242 lines) | PROGRESS: log still growing |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t2-1492860 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 17.6 | last meaningful line 0.8 h ago (1166/1166 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-3858926 | dsdv_slice_lepw_mus_C__t1 | 5_2_route | 12.8 | drt_violations best 35555 last 35555 rows 2 | before-window best 184919, window best 35555 | PROGRESS: drt_violations improved 80.8 % in window |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-197369 | svc_lo_dsdv_svc_rs__t7 | 3_5_place_dp | 18.0 | repair_Violations best 381598 last 381598 rows 141 | before-window best 455140, window best 381598 | PROGRESS: repair_Violations improved 16.2 % in window |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t6-3442530 | dsdv_slice_c1x_C__t6 | 5_1_grt | 20.6 | last meaningful line 15.8 h ago (290/311 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
