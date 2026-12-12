# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-12 10:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'GRT-LABEL': 2, 'YOUNG': 69, 'NO-DATA': 27, 'KEEP': 58, 'PROGRESS': 10, 'PAUSED': 90}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t7-370860 | svc_lo_dsdv_svc_rs__t7 | 3_3_place_gp | 21.5 | overflow best 0.2268 last 0.5611 rows 2089 | before-window best 0.2268, window best 0.3789 | NO-PROGRESS: overflow best 0.3789 vs 0.2268 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-PLANROWS decide |
| epyc8 | dpkit-hd_lep0N-715168 | hd_lep0N | 5_1_grt | 2.2 | grt rounds 0 overflow  | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| intel2 | dpkit-kv3_hg_v1__r889141819-3492917 | kv3_hg_v1__r889141819 | 5_1_grt | 4.5 | grt rounds 1 overflow 5:42803 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8c6505067-239488 | kv3_pc_v1 | 5_2_route | 45.0 | last meaningful line 0.2 h ago (293/294 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t26-1043433 | ot_s81sl_leaf__t26 | 5_2_route | 1.2 | last meaningful line 0.1 h ago (293/293 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-2947059-23714 | 2947059 | reroute | 0.5 | last meaningful line 0.1 h ago (1901/1901 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | otc-3466855-20747 | 3466855 | trial | 0.0 | last meaningful line 0.0 h ago (102/102 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-3485342-24353 | 3485342 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r87bd89c1f-1346980 | s2eco-dp_kv3_pc_v1 | - | 6.1 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t47-3418448 | s2eco-dp_ot_s81sl_leaf__t47 | - | 2.4 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t71-2267015 | s2eco-dp_ot_s81sl_leaf__t71 | - | 3.2 |  | NO-DATA: no log found |  |
| epyc10 | so_1181352_short_48dbbcd619 | so_1181352_short_48dbbcd619 | scan | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | so_2597627_pg_6939 | so_2597627_pg_6939 | abstract_exact | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | so_3129826_ff_95928 | so_3129826_ff_95928 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc10 | so_3129826_tt_95928 | so_3129826_tt_95928 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc10 | so_3332016_ff_85803 | so_3332016_ff_85803 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc10 | so_3332016_tt_85803 | so_3332016_tt_85803 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc10 | tiles_chainSb_tiles_t2_10 | tiles_chainSb_tiles_t2_10 | drt | 0.3 | last meaningful line 0.0 h ago (712/712 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | tiles_chainSb_tiles_t2_22 | tiles_chainSb_tiles_t2_22 | drt | 0.1 | last meaningful line 0.0 h ago (529/529 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | tiles_chainSb_tiles_t2_23 | tiles_chainSb_tiles_t2_23 | drt | 0.2 | last meaningful line 0.1 h ago (456/456 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | tiles_chainSb_tiles_t3_6 | tiles_chainSb_tiles_t3_6 | drt | 0.1 | last meaningful line 0.0 h ago (373/373 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-hd_serdes-3495263 | hd_serdes | 5_2_route | 2.5 | drt_violations best 2251 last 2251 rows 4 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-4099784 | kv3_pc_v1 | 5_2_route | 5.3 | drt_violations best 96 last 96 rows 4 | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v6n-3999996 | kv3_pv_v6n | abstract_exact | 26.8 | last meaningful line 1.1 h ago (9/9 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc13 | otc-1363585-12277 | 1363585 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-1365096-21496 | 1365096 | route | 0.0 | last meaningful line 0.0 h ago (705/705 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_ot_s81sl_leaf__t25__cl431c660f-3928875 | s2eco-dp_ot_s81sl_leaf__t25 | - | 1.3 |  | NO-DATA: no log found |  |
| epyc13 | so_1129880_ff_87078 | so_1129880_ff_87078 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | so_1129880_tt_87078 | so_1129880_tt_87078 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-kit-2510217 | kit | 5_2_route | 2.3 | drt_violations best 52423 last 52423 rows 1 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc14 | prd-s2eco-dp_ot_s81sl_leaf__t59-32037 | s2eco-dp_ot_s81sl_leaf__t59 | route | 0.3 | last meaningful line 0.0 h ago (503/503 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | prd-s2eco-dp_slw_su_c__cl92142dac-2737463 | s2eco-dp_slw_su_c | s2close.queue | 2.0 | last meaningful line 2.0 h ago (11/11 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | dpkit-kit-2059455 | kit | 5_1_grt | 0.4 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1n-1236197 | kv3_pv_v1n | 3_5_place_dp | 4.9 | last meaningful line 0.0 h ago (177/177 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v2n-3928077 | kv3_pv_v2n | abstract_exact | 33.8 | last meaningful line 1.4 h ago (9/9 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-3938335 | sle_ctl | 5_2_route | 11.9 | last meaningful line 0.5 h ago (386/387 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc7 | otc-2495800-3670 | 2495800 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-2571421-19688 | 2571421 | added | 0.0 | last meaningful line 0.0 h ago (48/48 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2588973-9528 | 2588973 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-3161275-5821 | 3161275 | reroute | 2.2 | last meaningful line 0.2 h ago (1467/1467 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | otc-3307192-9899 | 3307192 | - | 2.2 |  | NO-DATA: no log found |  |
| epyc7 | otc-3414010-18766 | 3414010 | - | 2.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-3425788-32320 | 3425788 | 4_1_cts | 2.1 | last meaningful line 0.2 h ago (56/56 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | otc-3965384-19929 | 3965384 | 4_1_cts | 1.8 | last meaningful line 0.0 h ago (215/215 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r817e6c402-2940210 | s2eco-dp_kv3_pc_v1 | - | 2.2 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r825eb3cd0-2579489 | s2eco-dp_kv3_pc_v1 | - | 2.3 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-cbn_q00__cld7bf7197-3380860 | cbn_q00 | 5_1_grt | 1.3 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kit-866362 | kit | 5_2_route | 2.2 | last meaningful line 0.2 h ago (319/320 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hub_Wi-2987325 | kv3_hub_Wi | 5_1_grt | 1.5 | last meaningful line 0.8 h ago (384/1397 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-675540 | kv3_pc_v1 | 5_1_grt | 0.3 | last meaningful line 0.0 h ago (167/167 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t39-3914848 | ot_s81sl_leaf__t39 | 5_2_route | 0.9 | last meaningful line 0.1 h ago (296/297 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-sle_ctl__cla4f6f12f-3456803 | sle_ctl | 5_1_grt | 1.2 | last meaningful line 0.0 h ago (197/197 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t3-2224090 | svc_lo_dsdv_svc_rs__t3 | 2_4_floorplan_pdn | 1.9 | last meaningful line 0.0 h ago (501/501 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-396492-24969 | 396492 | reroute | 0.5 | last meaningful line 0.2 h ago (1507/1507 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | otc-718996-32058 | 718996 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | otc-731818-23401 | 731818 | reroute | 2.2 | last meaningful line 0.2 h ago (1460/1460 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t51-2595818 | s2eco-dp_ot_s81sl_leaf__t51 | - | 1.7 |  | NO-DATA: no log found |  |
| epyc8 | so_443453_ff_13866 | so_443453_ff_13866 | s2close.queue | 0.4 | last meaningful line 0.3 h ago (36/36 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | so_443453_tt_13866 | so_443453_tt_13866 | s2close.queue | 0.4 | last meaningful line 0.3 h ago (36/36 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t2_19 | tiles_chainSb_tiles_t2_19 | drt | 0.1 | last meaningful line 0.0 h ago (546/546 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t2_20 | tiles_chainSb_tiles_t2_20 | drt | 0.2 | last meaningful line 0.0 h ago (427/427 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t2_21 | tiles_chainSb_tiles_t2_21 | drt | 0.1 | last meaningful line 0.0 h ago (596/596 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t2_26 | tiles_chainSb_tiles_t2_26 | drt | 0.2 | last meaningful line 0.0 h ago (322/322 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t3_4 | tiles_chainSb_tiles_t3_4 | drt | 0.1 | last meaningful line 0.0 h ago (456/456 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t3_8 | tiles_chainSb_tiles_t3_8 | drt | 0.1 | last meaningful line 0.0 h ago (478/478 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_nh_mus_LP__t1-3640719 | dsdv_slice_lepe_nh_mus_LP__t1 | 5_2_route | 4.0 | drt_violations best 1563 last 1563 rows 3 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc9 | dpkit-kit-2851217 | kit | 5_2_route | 2.2 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v7-2584779 | kv3_pv_v7 | abstract_exact | 33.8 | last meaningful line 0.2 h ago (7/7 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc9 | otc-2367960-32048 | 2367960 | - | 2.4 |  | NO-DATA: no log found |  |
| epyc9 | otc-2673686-8456 | 2673686 | trial | 0.8 | last meaningful line 0.1 h ago (108/108 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | otc-2871445-12458 | 2871445 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc9 | otc-3055999-25116 | 3055999 | - | 15.6 |  | NO-DATA: no log found |  |
| epyc9 | otc-3758965-31508 | 3758965 | reroute | 0.2 | last meaningful line 0.0 h ago (1298/1298 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-849862-7592 | 849862 | trial | 1.5 | last meaningful line 0.2 h ago (105/106 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_hd_lep0N-2384300 | s2eco-dp_hd_lep0N | - | 16.0 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_slw_su_c__cl19bb38ef-23051 | s2eco-dp_slw_su_c | s2close.queue | 3.7 | last meaningful line 3.5 h ago (124/124 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc9 | so_3742505_ff_25020 | so_3742505_ff_25020 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (197/197 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_3742505_tt_25020 | so_3742505_tt_25020 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (197/197 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_3743376_ff_42207 | so_3743376_ff_42207 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (25/25 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_3743376_tt_42207 | so_3743376_tt_42207 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (25/25 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_3743963_ff_11817 | so_3743963_ff_11817 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (202/202 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_3743963_tt_11817 | so_3743963_tt_11817 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (202/202 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t2_14 | tiles_chainSb_tiles_t2_14 | drt | 0.2 | last meaningful line 0.0 h ago (639/639 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t2_17 | tiles_chainSb_tiles_t2_17 | drt | 0.2 | last meaningful line 0.0 h ago (629/629 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t2_24 | tiles_chainSb_tiles_t2_24 | drt | 0.0 | last meaningful line 0.0 h ago (626/626 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t2_25 | tiles_chainSb_tiles_t2_25 | drt | 0.2 | last meaningful line 0.0 h ago (324/324 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t3_7 | tiles_chainSb_tiles_t3_7 | drt | 0.0 | last meaningful line 0.0 h ago (586/586 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | tiles_e7sb_fix_t3_5 | tiles_e7sb_fix_t3_5 | fix | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg-3731039 | kv3_hg | 5_2_route | 8.5 | last meaningful line 1.5 h ago (438/439 lines) | YOUNG: evidence 6.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p3__r81da466fe-2385167 | kv3_hg_v1p3__r81da466fe | 5_2_route | 7.2 | last meaningful line 1.2 h ago (443/444 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p3__r838481cd7-1844245 | kv3_hg_v1p3__r838481cd7 | 5_2_route | 7.5 | last meaningful line 1.2 h ago (443/444 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p3__r8c662a835-2386059 | kv3_hg_v1p3__r8c662a835 | 5_2_route | 7.2 | last meaningful line 1.2 h ago (444/445 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p6-1293762 | kv3_hg_v1p6 | 5_2_route | 7.7 | last meaningful line 1.0 h ago (443/444 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| intel2 | dpkit-serdes__t3-3640977 | serdes__t3 | 5_2_route | 78.7 | last meaningful line 0.7 h ago (338/339 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel3 | otc-487385-16580 | 487385 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-488309-16907 | 488309 | deck_pin | 0.7 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-488757-25664 | 488757 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-489465-14567 | 489465 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-783763-21871 | 783763 | cuts | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-633778 | col_h10_r0_p1__t1 | 4_2_tapbal_grt | 10.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-1093281-16506 | 1093281 | winroute | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-1351542-22266 | 1351542 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-877556-30306 | 877556 | - | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-col_h10_r1__t1__cl95b37463__pv0713a75a-321283 | s2eco-col_h10_r1__t1 | - | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-col_h9_r0_p1__t1__pv8c197f8e-423038 | s2eco-col_h9_r0_p1__t1 | - | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_1155525_ff_51729 | so_1155525_ff_51729 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_1155525_tt_51729 | so_1155525_tt_51729 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_1327950_ff_837 | so_1327950_ff_837 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_1327950_tt_837 | so_1327950_tt_837 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_1354307_ff_89355 | so_1354307_ff_89355 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_1354307_tt_89355 | so_1354307_tt_89355 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_986505_short_441c87a625 | so_986505_short_441c87a625 | scan | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | prd-s2eco-col_h10_r0_p4__t1__pvcc166a6d-83747 | s2eco-col_h10_r0_p4__t1 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvcd889288-1632034 | s2eco-col_h10_r2__t1 | - | 2.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-3742907 | col_h10_r0_p1__t1 | 4_1_cts | 1.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h10_r0_p4__t1__pv5b623e07-399979 | col_h10_r0_p4__t1 | 6_report | 9.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h10_r0_p4__t1__pvd11cc58b-395862 | col_h10_r0_p4__t1 | 5_2_route | 9.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-col_h9_r0_p2__t1__cl9f71e63d__pv2744f675-610023 | s2eco-col_h9_r0_p2__t1 | - | 3.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-col_h9_r0_p3__t1__cl8ce97bcb__pvd2159f4a-1990625 | s2eco-col_h9_r0_p3__t1 | - | 4.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-col_h9_r0_p4__t1__cl8ef405e8__pv775e5cef-4027926 | s2eco-col_h9_r0_p4__t1 | - | 1.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | otc-446937-31765 | 446937 | - | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h10_r0_p4__t1__pvc9270d09-2675876 | col_h10_r0_p4__t1 | 5_2_route | 9.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-col_h9_r0_p2__t1__cl0045af7b__pve183b536-1811985 | s2eco-col_h9_r0_p2__t1 | - | 1.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_3805390_short_b162a9693e | so_3805390_short_b162a9693e | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_3921791_short_2e14828af1 | so_3921791_short_2e14828af1 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | otc-270375-18719 | 270375 | s2close.queue | 2.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p2__t1__cl9f71e63d__pva4376595-1114281 | s2eco-dp_col_h9_r0_p2__t1 | - | 1.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p2__t1__cl9f71e63d__pva4376595-3567280 | s2eco-dp_col_h9_r0_p2__t1 | - | 2.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p5__t1__pvb22875c0-1055949 | s2eco-dp_col_h9_r0_p5__t1 | - | 1.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pv07945c1e-2915310 | col_h10_r0_p4__t1 | 3_5_place_dp | 2.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pv07945c1e-4012469 | col_h10_r0_p4__t1 | 5_1_grt | 1.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-756583 | col_h10_r0_p4__t1 | 4_1_cts | 8.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r2__t1__cl99efd374__pv9ae398c2-545180 | col_h10_r2__t1 | 4_1_cts | 7.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv13474472-2485558 | col_h9_r0_p3__t1 | 5_2_route | 13.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pv3544fb31-2496658 | col_h9_r0_p4__t1 | abstract_exact | 13.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pv461b5256-2660676 | col_h9_r1__t1 | 5_2_route | 13.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pv534ef85e-2664722 | col_h9_r1__t1 | 5_2_route | 13.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pv70f04488-2676677 | col_h9_r1__t1 | 5_2_route | 13.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pv87d52780-2679775 | col_h9_r1__t1 | 5_2_route | 13.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8ea75ee5-3545472 | col_h9_r1__t1 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9c5966b7-3572876 | col_h9_r1__t1 | 5_2_route | 12.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pva2370bfd-3587995 | col_h9_r1__t1 | 5_2_route | 12.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-3598193 | col_h9_r1__t1 | 5_2_route | 12.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvac06e607-3611640 | col_h9_r1__t1 | 5_1_grt | 12.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadb6c679-2947510 | col_h9_r1__t1 | 5_2_route | 13.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvafa6f454-2955288 | col_h9_r1__t1 | 5_2_route | 13.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvbb600efe-2958658 | col_h9_r1__t1 | 5_2_route | 13.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc22584f3-2959647 | col_h9_r1__t1 | 5_2_route | 12.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-3330235 | col_h9_r1__t1 | 5_2_route | 12.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvebe696ff-3336223 | col_h9_r1__t1 | 5_2_route | 12.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-3388918 | col_h9_r1__t1 | 5_2_route | 12.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-3429150 | col_h9_r1__t1 | 5_2_route | 12.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-2722718 | col_h9_r1__t1 | 5_2_route | 13.3 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel3 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-3440470 | col_h9_r1__t1 | 5_2_route | 12.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-3504810 | col_h9_r1__t1 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-4153284 | col_h9_r2__t1 | 4_1_cts | 7.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4-545285 | col_h9_r2__t1 | 4_1_cts | 7.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | codex_seam1212_full3_merge | codex_seam1212_full3_merge | route | 7.5 | last meaningful line 0.2 h ago (310/310 lines) | PROGRESS: log still growing |  |
| epyc10 | dpkit-hd_lep0N-3061942 | hd_lep0N | 5_2_route | 11.3 | drt_violations best 75 last 90 rows 47 | before-window best 99, window best 75 | PROGRESS: drt_violations improved 24.2 % in window |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r84d0332e1-2622874 | kv3_pc_v1 | abstract_exact | 8.5 | last meaningful line 1.9 h ago (5/5 lines) | PROGRESS: log still growing |  |
| epyc10 | otc-1773186-3467 | 1773186 | s2close.queue | 7.3 | last meaningful line 7.3 h ago (11/11 lines) | PROGRESS: computing (0.99 cores), quiet 7.26 h < 12 h: silence is not a stall while the CP |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-3322798 | kv3_pc_v1 | 5_2_route | 5.8 | drt_violations best 0 last 0 rows 12 | PROGRESS: drt_violations reached 0 |  |
| epyc14 | otc-125574-2830 | 125574 | drt | 9.0 | last meaningful line 4.3 h ago (344/344 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-kv3_pc_v1__cl7f648944__r8b2213035-1584076 | kv3_pc_v1 | 5_1_grt | 0.7 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc7 | otc-1158383-20436 | 1158383 | merge | 11.4 | last meaningful line 11.3 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 11.27 h < 12 h: silence is not a stall while the CPU  |  |
| epyc8 | otc-3297878-4867 | 3297878 | s2close.queue | 9.6 | last meaningful line 9.5 h ago (8/8 lines) | PROGRESS: computing (1 cores), quiet 9.51 h < 12 h: silence is not a stall while the CPU w |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t1-1418156 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 13.8 | overflow best 0.2186 last 0.4455 rows 815 | before-window best 0.2976, window best 0.2186 | PROGRESS: overflow improved 26.5 % in window |  |
| epyc10 | dpkit-hd_lep0N-2500284 | hd_lep0N | 5_2_route | 37.0 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-ot_s81sl_leaf__t16-29660 | ot_s81sl_leaf__t16 | 3_3_place_gp | 57.5 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | otc-3343726-407 | 3343726 | - | 0.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | prd-s2eco-col_h10_r1__t1__cl95b37463__pv86f5e3b9-2248918 | s2eco-col_h10_r1__t1 | - | 2.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | prd-s2eco-col_h10_r1__t1__cl95b37463__pvce76611c-3604765 | s2eco-col_h10_r1__t1 | - | 6.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t16-2583437 | s2eco-dp_ot_s81sl_leaf__t16 | s2close.queue | 8.5 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t24__cl81374cd8-2583160 | s2eco-dp_ot_s81sl_leaf__t24 | s2close.queue | 8.5 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t54__cl706d9749-2039652 | s2eco-dp_ot_s81sl_leaf__t54 | - | 3.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | so_3373821_tt_56360 | so_3373821_tt_56360 | sta | 14.6 |  | PAUSED: container cgroup is frozen |  |
| epyc14 | dpkit-cbf_q01-381031 | cbf_q01 | 5_2_route | 19.9 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-cbf_q11-3470343 | cbf_q11 | 5_2_route | 25.0 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-cbn_q01__cldd6ea846-3807784 | cbn_q01 | postcts_gate_TT | 20.7 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-cbn_q11__cl49ae4555-1645774 | cbn_q11 | 4_1_cts | 18.7 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pv_v2e-3531697 | kv3_pv_v2e | 4_1_cts | 5.5 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-1075810 | sle_hc2 | 4_1_cts | 23.3 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-sle_st_a_v1__cl67389ecd-1487749 | sle_st_a_v1 | postcts_gate_TT | 18.8 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-sle_st_a_v1__cl989804f6__cl18eece69-1730771 | sle_st_a_v1 | 5_2_route | 22.7 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-sle_stm_v1__cl27746664-3172347 | sle_stm_v1 | 5_2_route | 21.3 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-slw_fe_v2__cle312294d-1434235 | slw_fe_v2 | stage1 | 34.2 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-1281686 | slw_hc3 | 5_2_route | 26.9 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-slw_st_a_v1__clb036e152-1169924 | slw_st_a_v1 | 6_report | 23.2 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-1705788-29693 | 1705788 | - | 18.6 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-288398-21618 | 288398 | - | 38.0 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | prd-s2eco-dp_slw_hc2__cla3497502__cl16607c7a-884569 | s2eco-dp_slw_hc2 | - | 19.3 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | so_2420095_short_868d57c8a3 | so_2420095_short_868d57c8a3 | scan | 39.7 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv-484228 | kv3_pv | 4_1_cts | 5.1 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v1-985137 | kv3_pv_v1 | 4_1_cts | 5.0 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v12-1143970 | kv3_pv_v12 | 4_1_cts | 4.9 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v12e-2168316 | kv3_pv_v12e | 4_1_cts | 4.7 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v1e-1069636 | kv3_pv_v1e | 4_1_cts | 4.9 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v2-2315044 | kv3_pv_v2 | 3_5_place_dp | 4.6 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v2n-2706902 | kv3_pv_v2n | 3_5_place_dp | 4.5 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v2ne-2894256 | kv3_pv_v2ne | 3_5_place_dp | 4.4 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v3n-583555 | kv3_pv_v3n | 3_5_place_dp | 3.5 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v4-621724 | kv3_pv_v4 | 3_5_place_dp | 3.4 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v4e-669783 | kv3_pv_v4e | 3_5_place_dp | 3.4 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v6e-515151 | kv3_pv_v6e | 3_5_place_dp | 5.1 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v6ne-531640 | kv3_pv_v6ne | postplace_setup | 5.1 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v8-542174 | kv3_pv_v8 | postplace_setup | 5.1 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v8e-555144 | kv3_pv_v8e | postplace_setup | 5.1 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pve-564169 | kv3_pve | 3_5_place_dp | 5.1 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | cm_armG_merge | cm_armG_merge | route | 13.9 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_hub_Wi-4168762 | kv3_hub_Wi | port_bind | 59.3 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_pv_v12e-1434239 | kv3_pv_v12e | 5_2_route | 17.8 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_pv_v12e-557872 | kv3_pv_v12e | 5_1_grt | 13.8 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_pv_v4ne-3402325 | kv3_pv_v4ne | 3_5_place_dp | 5.3 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_pv_v5-3526159 | kv3_pv_v5 | 3_5_place_dp | 5.2 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_pv_v5e-3575454 | kv3_pv_v5e | 3_5_place_dp | 5.2 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_pv_v5n-3626616 | kv3_pv_v5n | 3_5_place_dp | 5.2 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_pv_v5ne-3681532 | kv3_pv_v5ne | 3_5_place_dp | 5.1 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | otc-2962602-26483 | 2962602 | s2close.queue | 59.5 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | ppr-dpkit-kv3_pv_v4n-3472468-1682668 | ppr-dpkit-kv3_pv_v4n-3472468 | tcl | 3.5 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | prd-s2eco-dp_kv3_hgi_v6-2259629 | s2eco-dp_kv3_hgi_v6 | - | 40.2 |  | PAUSED: container cgroup is frozen |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t11-3629212 | s2eco-dp_ot_s81sl_leaf__t11 | - | 43.1 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-col_h9_r0_p6__t1__pv082a7609-2729319 | col_h9_r0_p6__t1 | 6_report | 33.7 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t2-3993615 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 36.4 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-3267909-13244 | 3267909 | s2close.queue | 0.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-613787-13732 | 613787 | - | 44.2 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-855876-22036 | 855876 | - | 44.0 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-897259-4883 | 897259 | s2close.queue | 58.4 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-col_h10_r2__t1__clac068e56-818005 | s2eco-col_h10_r2__t1 | - | 3.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | prd-s2eco-dp_hd_ctl-203458 | s2eco-dp_hd_ctl | - | 1.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_kv_leaf__t4-3238496 | s2eco-dp_ot_s81sl_kv_leaf__t4 | - | 0.4 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_kv_leaf__t4-326987 | s2eco-dp_ot_s81sl_kv_leaf__t4 | - | 3.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t12-2160523 | s2eco-dp_ot_s81sl_leaf__t12 | - | 1.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t12-2508338 | s2eco-dp_ot_s81sl_leaf__t12 | - | 0.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t41-906701 | s2eco-dp_ot_s81sl_leaf__t41 | - | 3.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t43-4070440 | s2eco-dp_ot_s81sl_leaf__t43 | s2close.queue | 8.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t43-4070870 | s2eco-dp_ot_s81sl_leaf__t43 | s2close.queue | 8.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t56-4070667 | s2eco-dp_ot_s81sl_leaf__t56 | s2close.queue | 8.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t73-2539221 | s2eco-dp_ot_s81sl_leaf__t73 | - | 2.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-kv3_pv_v3e-886719 | kv3_pv_v3e | 4_1_cts | 11.5 |  | PAUSED: Docker reports the container paused |  |
| intel2 | dpkit-kv3_pv_v6n-801631 | kv3_pv_v6n | 4_1_cts | 11.6 |  | PAUSED: Docker reports the container paused |  |
| intel2 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv49636389-3758542 | s2eco-dp_col_h9_r1__t1 | s2close.queue | 8.5 |  | PAUSED: Docker reports the container paused |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t15-3758368 | s2eco-dp_ot_s81sl_leaf__t15 | s2close.queue | 8.5 |  | PAUSED: Docker reports the container paused |  |
| intel3 | acl-754008 | acl | - | 0.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi-2814781 | kv3_hgi | 5_1_grt | 2.1 | last meaningful line 0.2 h ago (380/1387 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi_v1__cl141fc26e-2815534 | kv3_hgi_v1 | 5_1_grt | 2.0 | last meaningful line 0.3 h ago (380/1389 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi_v1__cl42bc8b12-2816241 | kv3_hgi_v1 | 5_1_grt | 1.2 | last meaningful line 0.8 h ago (380/1387 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi_v2__cle0015330-2819120 | kv3_hgi_v2 | 5_1_grt | 2.0 | last meaningful line 1.2 h ago (379/1392 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi_v5-2820440 | kv3_hgi_v5 | 5_1_grt | 1.2 | last meaningful line 0.0 h ago (386/388 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi_v5-3148360 | kv3_hgi_v5 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (157/157 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi_v8-2821008 | kv3_hgi_v8 | 5_1_grt | 1.2 | last meaningful line 0.3 h ago (394/1401 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-ot_s81sl_leaf__t31-3820554 | ot_s81sl_leaf__t31 | 5_1_grt | 1.2 | last meaningful line 0.8 h ago (161/161 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-ot_s81sl_leaf__t58-3971100 | ot_s81sl_leaf__t58 | 5_1_grt | 0.9 | last meaningful line 0.6 h ago (162/162 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | otc-444211-24925 | 444211 | merged_1 | 0.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | otc-595282-21028 | 595282 | macros_only_0 | 0.5 | last meaningful line 0.1 h ago (185/185 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | otc-597073-23096 | 597073 | landing | 0.5 | last meaningful line 0.3 h ago (5/5 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | prd-s2eco-cbx_q10__cl89936551-7f8354c2 | s2eco-cbx_q10 | sqh_s2 | 0.9 | last meaningful line 0.8 h ago (6/6 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | prd-s2eco-dp_coll_core-421235 | s2eco-dp_coll_core | - | 0.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
