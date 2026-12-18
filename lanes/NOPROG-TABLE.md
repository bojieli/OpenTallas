# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-17 17:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 6, 'DRT-BOX-STALL': 2, 'GRT-LABEL': 1, 'YOUNG': 32, 'NO-DATA': 15, 'KEEP': 13, 'PROGRESS': 17}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-1561730 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 17.4 | last meaningful line 14.8 h ago (86/86 lines) | NO-PROGRESS: no new non-iteration log line for 14.8 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc14 | otc-3468503-21646 | 3468503 | stats_before | 46.6 | last meaningful line 25.3 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 25.3 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc14 | otc-3566731-4650 | 3566731 | stats_before | 24.2 | last meaningful line 20.8 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 20.8 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-1396890 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 16.9 | last meaningful line 16.3 h ago (99/99 lines) | NO-PROGRESS: no new non-iteration log line for 16.3 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-1919420 | dsdv_slice_lepw_mus_C__t1 | 5_2_route | 15.7 | drt_violations best 2424 last 2424 rows 11 | before-window best 173271, window best 2424 | R5 iteration 10 report: 1198  | DRT-BOX-STALL: iteration 10 report: 1198 of 2424 markers inside one 100 um box at x650 y-50 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-2612202 | dsdv_slice_lepw_mus_C__t1 | 5_2_route | 15.4 | drt_violations best 4358 last 4358 rows 8 | before-window best 195632, window best 4358 | R5 iteration 5 report: 3613 of | DRT-BOX-STALL: iteration 5 report: 3613 of 4745 markers inside one 100 um box at x500 y800 (> 1 | REPORT-ONLY: detail route with falling or in-box m |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t2-3896853 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 16.8 | overflow best 0.3003 last 0.4526 rows 1216 | before-window best 0.3003, window best 0.3568 | NO-PROGRESS: overflow best 0.3568 vs 0.3003 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc8 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-3771023 | dsdv_slice_lepe_nh_mus_C__t1 | 5_1_grt | 36.8 | grt rounds 3 overflow 5:65869 -> 10:54166 -> 15:46176 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r87bd89c1f-2696542 | s2eco-dp_kv3_pc_v1 | route | 2.7 | last meaningful line 0.1 h ago (512/512 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8c6505067-3427940 | s2eco-dp_kv3_pc_v1 | route | 2.0 | last meaningful line 0.1 h ago (461/461 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v6n-3750443 | s2eco-dp_kv3_pv_v6n | - | 1.6 |  | NO-DATA: no log found |  |
| epyc10 | so_1060853_ff_86648 | so_1060853_ff_86648 | - | 1.6 |  | NO-DATA: no log found |  |
| epyc10 | so_1060853_tt_86648 | so_1060853_tt_86648 | - | 1.6 |  | NO-DATA: no log found |  |
| epyc10 | so_2416607_ff_67611 | so_2416607_ff_67611 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc10 | so_2416607_tt_67611 | so_2416607_tt_67611 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-bk_sel__t2-1314963 | s2eco-bk_sel__t2 | route | 2.0 | last meaningful line 0.2 h ago (586/586 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8f64f1de3-2289739 | s2eco-dp_kv3_pc_v1 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8f64f1de3-2473081 | s2eco-dp_kv3_pc_v1 | route | 3.6 | last meaningful line 0.2 h ago (522/522 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-2310808 | dsdv_slice_lepw_mus_C__t1 | 5_2_route | 6.3 | last meaningful line 0.2 h ago (387/388 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Wi-2726518 | kv3_hub_Wi | abstract_exact | 18.5 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1n-2750468 | kv3_pv_v1n | 3_3_place_gp | 2.6 | last meaningful line 0.0 h ago (745/745 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t8-3142885 | ot_s81sl_leaf__t8 | 5_1_grt | 2.5 | last meaningful line 1.0 h ago (349/1364 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t3-1476583 | svc_hi_dsdv_svc_rs__t3 | 3_5_place_dp | 3.0 | last meaningful line 0.1 h ago (88/88 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-1959111 | svc_lo_dsdv_svc_rs__t7 | 4_1_cts | 4.3 | last meaningful line 0.5 h ago (115/115 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc7 | ot-rb-3305020-0-digest | ot-rb-3305020-0-digest | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-1404434-18926 | 1404434 | 4_1_cts | 3.0 | last meaningful line -0.0 h ago (7512/7512 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc7 | otc-3193390-1826 | 3193390 | abstract_exact | 0.2 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-3452028-32165 | 3452028 | extract | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3467761-1641 | 3467761 | extract | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-373306-2865 | 373306 | route | 2.0 | last meaningful line 0.1 h ago (487/487 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | prd-s2eco-ot_s81sl_leaf__t23-3888461 | s2eco-ot_s81sl_leaf__t23 | route | 1.9 | last meaningful line 0.2 h ago (489/489 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | prd-s2eco-ot_s81sl_leaf__t40__cl86ea32b3-3299963 | s2eco-ot_s81sl_leaf__t40 | route | 2.2 | last meaningful line 0.1 h ago (480/480 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | so_2795398_ff_41730 | so_2795398_ff_41730 | sta | 0.4 | last meaningful line 0.0 h ago (5561/5561 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | so_2795398_tt_41730 | so_2795398_tt_41730 | sta | 0.4 | last meaningful line 0.0 h ago (5970/5970 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | so_3015161_ff_34180 | so_3015161_ff_34180 | sta | 0.3 | last meaningful line 0.0 h ago (5725/5725 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | so_3015161_tt_34180 | so_3015161_tt_34180 | sta | 0.3 | last meaningful line 0.0 h ago (6169/6169 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | so_3431177_ff_58392 | so_3431177_ff_58392 | sta | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | so_3431177_tt_58392 | so_3431177_tt_58392 | sta | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | so_3450165_ff_23702 | so_3450165_ff_23702 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | so_3450165_tt_23702 | so_3450165_tt_23702 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | so_3532038_pg_16567 | so_3532038_pg_16567 | pg_check | 1.3 | last meaningful line 0.5 h ago (50/50 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v6ne-3851185 | s2eco-dp_kv3_pv_v6ne | - | 1.9 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t75-2938397 | s2eco-dp_ot_s81sl_leaf__t75 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc8 | so_1471988_pg_1998 | so_1471988_pg_1998 | pg_check | 0.8 | last meaningful line 0.3 h ago (50/50 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | so_2854431_pg_43154 | so_2854431_pg_43154 | pg_check | 1.2 | last meaningful line 0.5 h ago (36/36 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | so_2955889_ff_88290 | so_2955889_ff_88290 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | so_2955889_tt_88290 | so_2955889_tt_88290 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | so_4153143_pg_55672 | so_4153143_pg_55672 | pg_check | 0.1 | last meaningful line 0.1 h ago (15/15 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-2854641-1255 | 2854641 | s2close.queue | 1.2 | last meaningful line 1.0 h ago (10/10 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel2 | dpkit-slw_su_c__cl19bb38ef-4133671 | slw_su_c | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (124/124 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_col_h9_r0_p1__t1__pv697f40c9-1329693 | s2eco-dp_col_h9_r0_p1__t1 | - | 1.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r0_p1__t1__pv8c197f8e-1971491 | s2eco-dp_col_h9_r0_p1__t1 | - | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-2655920 | col_h10_r0_p1__t1 | 4_2_tapbal_grt | 2.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t6-2507569 | dsdv_slice_c1x_C__t6 | 5_2_route | 20.7 |  | KEEP: S81-DSDV-PREFLOOR/c1x_t6.m11b	S81-DSDV-PREFLOOR	KEEP 12-17: c1x_t6 M11 LAYER ARM |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-1644859 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 21.2 |  | KEEP: dpkit-svc_lo_dsdv_svc_rs__t3-1644859	S81-SVC-OWNER	KEEP 12-17 09:19 PST e7 cap20 |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3148405 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 42.1 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-3416314 | svc_lo_dsdv_svc_rs__t7 | 3_5_place_dp | 41.9 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t3-3195724 | svc_lo_dsdv_svc_rs__t3 | 4_1_cts | 12.9 | last meaningful line 0.8 h ago (15371/15371 lines) | PROGRESS: log still growing |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t6-2305132 | svc_lo_dsdv_svc_rs__t6 | 3_3_place_gp | 11.2 | overflow best 0.2228 last 0.4621 rows 1123 | before-window best 0.297, window best 0.2228 | PROGRESS: overflow improved 25.0 % in window |  |
| epyc10 | s81colmerge_arml_merge | s81colmerge_arml_merge | route | 46.8 | last meaningful line 0.8 h ago (3234/3234 lines) | PROGRESS: log still growing |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t2-1492860 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 17.1 | last meaningful line 0.3 h ago (1166/1166 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-3858926 | dsdv_slice_lepw_mus_C__t1 | 5_2_route | 12.3 | drt_violations best 35555 last 35555 rows 2 | before-window best 184919, window best 35555 | PROGRESS: drt_violations improved 80.8 % in window |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-197369 | svc_lo_dsdv_svc_rs__t7 | 3_5_place_dp | 17.5 | repair_Violations best 387387 last 387387 rows 137 | before-window best 463437, window best 387387 | PROGRESS: repair_Violations improved 16.4 % in window |  |
| epyc9 | otc-4181327-5958 | 4181327 | s2close.queue | 11.9 | last meaningful line 11.8 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 11.77 h < 12 h: silence is not a stall while the CPU  |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t6-3442530 | dsdv_slice_c1x_C__t6 | 5_1_grt | 20.1 | last meaningful line 15.3 h ago (290/311 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
