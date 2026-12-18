# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-17 19:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 7, 'DRT-BOX-STALL': 1, 'GRT-LABEL': 1, 'NO-DATA': 11, 'YOUNG': 24, 'KEEP': 14, 'PROGRESS': 15}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-1561730 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 18.9 | last meaningful line 16.3 h ago (86/86 lines) | NO-PROGRESS: no new non-iteration log line for 16.3 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc14 | otc-3468503-21646 | 3468503 | stats_before | 48.1 | last meaningful line 25.6 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 25.6 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc14 | otc-3566731-4650 | 3566731 | stats_before | 25.7 | last meaningful line 21.1 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 21.1 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-1396890 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 18.4 | last meaningful line 17.8 h ago (99/99 lines) | NO-PROGRESS: no new non-iteration log line for 17.8 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-2612202 | dsdv_slice_lepw_mus_C__t1 | 5_2_route | 16.9 | drt_violations best 2185 last 2185 rows 12 | before-window best 195632, window best 2185 | R5 iteration 10 report: 2796  | DRT-BOX-STALL: iteration 10 report: 2796 of 3011 markers inside one 100 um box at x500 y800 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t2-3896853 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 18.3 | overflow best 0.3003 last 0.4896 rows 1443 | before-window best 0.3003, window best 0.3613 | NO-PROGRESS: overflow best 0.3613 vs 0.3003 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc9 | otc-4181327-5958 | 4181327 | s2close.queue | 13.4 | last meaningful line 13.3 h ago (9/9 lines) | NO-PROGRESS: no new non-iteration log line for 13.3 h | REPORT-ONLY: lane-own kit (PLACE-S81-LEAF decides; |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc8 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-3771023 | dsdv_slice_lepe_nh_mus_C__t1 | 5_1_grt | 38.3 | grt rounds 3 overflow 5:65869 -> 10:54166 -> 15:46176 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | otc-3206506-11056 | 3206506 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8c6505067-3427940 | s2eco-dp_kv3_pc_v1 | route | 3.5 | last meaningful line 0.2 h ago (521/521 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v6n-3750443 | s2eco-dp_kv3_pv_v6n | - | 3.1 |  | NO-DATA: no log found |  |
| epyc10 | so_1060853_ff_86648 | so_1060853_ff_86648 | - | 3.1 |  | NO-DATA: no log found |  |
| epyc10 | so_1060853_tt_86648 | so_1060853_tt_86648 | - | 3.1 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-bk_sel__t2-1314963 | s2eco-bk_sel__t2 | route | 3.5 | last meaningful line 0.1 h ago (646/646 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8f64f1de3-2289739 | s2eco-dp_kv3_pc_v1 | - | 1.6 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8f64f1de3-2473081 | s2eco-dp_kv3_pc_v1 | route | 5.1 | last meaningful line 0.0 h ago (1716/1716 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc7 | acl-1319204 | acl | s2close.queue | 0.2 | last meaningful line 0.2 h ago (8/8 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-2310808 | dsdv_slice_lepw_mus_C__t1 | 5_2_route | 7.8 | drt_violations best 153977 last 153977 rows 1 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Wi-2726518 | kv3_hub_Wi | abstract_exact | 20.0 | last meaningful line 0.3 h ago (10/10 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1n-2750468 | kv3_pv_v1n | 3_5_place_dp | 4.1 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t3-1476583 | svc_hi_dsdv_svc_rs__t3 | 3_5_place_dp | 4.5 | last meaningful line 1.5 h ago (88/88 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-1959111 | svc_lo_dsdv_svc_rs__t7 | 4_1_cts | 5.8 | last meaningful line 0.2 h ago (124/124 lines) | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc7 | otc-1404434-18926 | 1404434 | 4_1_cts | 4.5 | last meaningful line 0.1 h ago (8088/8088 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc7 | otc-30782-11296 | 30782 | macros_only_27 | 1.0 | last meaningful line 0.0 h ago (299/299 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3993530-6106 | 3993530 | macros_only_9 | 1.2 | last meaningful line -0.0 h ago (1715/1715 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | prd-s2eco-ot_s81sl_leaf__t23-3888461 | s2eco-ot_s81sl_leaf__t23 | route | 3.4 | last meaningful line 0.2 h ago (546/546 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc7 | so_1187795_short_6e695e3b7a | so_1187795_short_6e695e3b7a | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_2795398_pg_41730 | so_2795398_pg_41730 | pg_check | 0.9 | last meaningful line 0.3 h ago (50/50 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | so_3015161_pg_34180 | so_3015161_pg_34180 | pg_check | 0.7 | last meaningful line 0.1 h ago (36/36 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | so_3431177_pg_58392 | so_3431177_pg_58392 | pg_check | 0.6 | last meaningful line 0.1 h ago (35/35 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | so_3450165_ff_23702 | so_3450165_ff_23702 | - | 1.5 |  | NO-DATA: no log found |  |
| epyc7 | so_3450165_tt_23702 | so_3450165_tt_23702 | - | 1.5 |  | NO-DATA: no log found |  |
| epyc8 | otc-3621198-23028 | 3621198 | drv | 0.2 | last meaningful line 0.0 h ago (161/161 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v6ne-3851185 | s2eco-dp_kv3_pv_v6ne | - | 3.4 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t75-2938397 | s2eco-dp_ot_s81sl_leaf__t75 | - | 2.2 |  | NO-DATA: no log found |  |
| epyc8 | so_4153143_short_10ea6eee4a | so_4153143_short_10ea6eee4a | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-2854641-1255 | 2854641 | s2close.queue | 2.7 | last meaningful line 2.5 h ago (10/10 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel2 | dpkit-slw_su_c__cl19bb38ef-4133671 | slw_su_c | 4_1_cts | 2.0 | last meaningful line 0.1 h ago (9012/9012 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_col_h9_r0_p1__t1__pv697f40c9-3823029 | s2eco-dp_col_h9_r0_p1__t1 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_3896485_ff_82364 | so_3896485_ff_82364 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_3896485_tt_82364 | so_3896485_tt_82364 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-2655920 | col_h10_r0_p1__t1 | 5_1_grt | 4.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t6-2507569 | dsdv_slice_c1x_C__t6 | 5_2_route | 22.2 |  | KEEP: S81-DSDV-PREFLOOR/c1x_t6.m11b	S81-DSDV-PREFLOOR	KEEP 12-17: c1x_t6 M11 LAYER ARM |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-1644859 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 22.7 |  | KEEP: dpkit-svc_lo_dsdv_svc_rs__t3-1644859	S81-SVC-OWNER	KEEP 12-17 09:19 PST e7 cap20 |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3148405 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 43.6 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-3416314 | svc_lo_dsdv_svc_rs__t7 | 3_5_place_dp | 43.4 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t3-3195724 | svc_lo_dsdv_svc_rs__t3 | 4_1_cts | 14.4 | last meaningful line 2.3 h ago (15371/15371 lines) | PROGRESS: log still growing |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t6-2305132 | svc_lo_dsdv_svc_rs__t6 | 3_3_place_gp | 12.7 | overflow best 0.2228 last 0.4773 rows 1375 | before-window best 0.297, window best 0.2228 | PROGRESS: overflow improved 25.0 % in window |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t2-1492860 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 18.6 | last meaningful line 0.3 h ago (1392/1392 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-3858926 | dsdv_slice_lepw_mus_C__t1 | 5_2_route | 13.8 | drt_violations best 2888 last 2888 rows 5 | before-window best 184919, window best 2888 | PROGRESS: drt_violations improved 98.4 % in window |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-1919420 | dsdv_slice_lepw_mus_C__t1 | 5_2_route | 17.2 | drt_violations best 22 last 22 rows 47 | before-window best 173271, window best 22 | PROGRESS: drt_violations improved 100.0 % in window |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t6-3442530 | dsdv_slice_c1x_C__t6 | 5_1_grt | 21.6 | last meaningful line 16.8 h ago (290/311 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
