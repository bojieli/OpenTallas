# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-17 16:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 6, 'DRT-BOX-STALL': 1, 'GRT-LABEL': 2, 'YOUNG': 33, 'NO-DATA': 12, 'KEEP': 14, 'PROGRESS': 24}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-1561730 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 16.2 | last meaningful line 13.5 h ago (86/86 lines) | NO-PROGRESS: no new non-iteration log line for 13.5 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc14 | otc-3468503-21646 | 3468503 | stats_before | 45.3 | last meaningful line 25.1 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 25.1 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc14 | otc-3566731-4650 | 3566731 | stats_before | 23.0 | last meaningful line 20.6 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 20.6 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-1396890 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 15.6 | last meaningful line 15.0 h ago (99/99 lines) | NO-PROGRESS: no new non-iteration log line for 15.0 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-1919420 | dsdv_slice_lepw_mus_C__t1 | 5_2_route | 14.5 | drt_violations best 3695 last 3695 rows 7 | before-window best 173271, window best 3695 | R5 iteration 5 report: 1935 of | DRT-BOX-STALL: iteration 5 report: 1935 of 3972 markers inside one 100 um box at x650 y-50 (> 1 | REPORT-ONLY: detail route with falling or in-box m |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t2-3896853 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 15.5 | overflow best 0.3003 last 0.4787 rows 1008 | before-window best 0.3003, window best 0.3568 | NO-PROGRESS: overflow best 0.3568 vs 0.3003 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc8 | dpkit-dsdv_slice_c1x_C__t6-3697785 | dsdv_slice_c1x_C__t6 | 5_1_grt | 18.9 | grt rounds 4 overflow 5:40000 -> 10:12188 -> 15:7543 -> 20:6764 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-3771023 | dsdv_slice_lepe_nh_mus_C__t1 | 5_1_grt | 35.6 | grt rounds 3 overflow 5:65869 -> 10:54166 -> 15:46176 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t5-1832130 | dsdv_slice_c1x_C__t5 | 5_1_grt | 16.0 | last meaningful line 2.0 h ago (370/1378 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_hg_v1__r889141819-1973961 | s2eco-dp_kv3_hg_v1__r889141819 | - | 2.2 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl23f6a148-234423 | s2eco-dp_kv3_pc_v1 | - | 3.4 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r87bd89c1f-2696542 | s2eco-dp_kv3_pc_v1 | route | 1.5 | last meaningful line 0.2 h ago (455/455 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8c6505067-3427940 | s2eco-dp_kv3_pc_v1 | route | 0.7 | last meaningful line 0.0 h ago (440/440 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v6n-3750443 | s2eco-dp_kv3_pv_v6n | - | 0.4 |  | NO-DATA: no log found |  |
| epyc10 | so_1060853_ff_86648 | so_1060853_ff_86648 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc10 | so_1060853_tt_86648 | so_1060853_tt_86648 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-bk_sel__t2-1314963 | s2eco-bk_sel__t2 | route | 0.7 | last meaningful line 0.1 h ago (568/568 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8f64f1de3-2473081 | s2eco-dp_kv3_pc_v1 | route | 2.3 | last meaningful line 0.1 h ago (467/467 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc13 | so_363095_pg_76928 | so_363095_pg_76928 | pg_check | 0.3 | last meaningful line 0.2 h ago (15/15 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-3388238 | dsdv_slice_kv512_C__t1 | 5_1_grt | 11.3 | last meaningful line 2.5 h ago (337/1346 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-2310808 | dsdv_slice_lepw_mus_C__t1 | 5_2_route | 5.0 | last meaningful line 0.3 h ago (377/378 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hgi_v7-2518908 | kv3_hgi_v7 | 3_4_place_resized | 1.4 | last meaningful line 0.1 h ago (272/272 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hgi_v8-2663523 | kv3_hgi_v8 | 3_4_place_resized | 1.4 | last meaningful line 0.0 h ago (285/285 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Wi-2726518 | kv3_hub_Wi | generate_abstract | 17.2 | last meaningful line 0.1 h ago (76/76 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1n-2750468 | kv3_pv_v1n | 2_4_floorplan_pdn | 1.4 | last meaningful line 0.1 h ago (498/498 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t8-3142885 | ot_s81sl_leaf__t8 | 5_1_grt | 1.3 | last meaningful line 0.3 h ago (222/222 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t3-1476583 | svc_hi_dsdv_svc_rs__t3 | 3_3_place_gp | 1.7 | overflow best 0.801 last 0.801 rows 17 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-1959111 | svc_lo_dsdv_svc_rs__t7 | 4_1_cts | 3.0 | last meaningful line 0.5 h ago (112/112 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc7 | otc-1404434-18926 | 1404434 | do | 1.8 | last meaningful line 0.1 h ago (182/182 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | otc-373306-2865 | 373306 | route | 0.7 | last meaningful line 0.1 h ago (422/422 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pv_v6n-1149351 | s2eco-dp_kv3_pv_v6n | s2close.queue | 5.6 | last meaningful line 5.5 h ago (5/5 lines) | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc7 | prd-s2eco-ot_s81sl_leaf__t23-3888461 | s2eco-ot_s81sl_leaf__t23 | route | 0.7 | last meaningful line 0.0 h ago (349/349 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | prd-s2eco-ot_s81sl_leaf__t40__cl86ea32b3-3299963 | s2eco-ot_s81sl_leaf__t40 | route | 1.0 | last meaningful line 0.1 h ago (416/416 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | so_1230789_short_702ee622f3 | so_1230789_short_702ee622f3 | generate_abstract | 0.2 | last meaningful line 0.1 h ago (76/76 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | so_3305020_ff_44566 | so_3305020_ff_44566 | s2close.queue | 1.2 | last meaningful line 1.0 h ago (6/6 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | so_3305020_tt_44566 | so_3305020_tt_44566 | s2close.queue | 1.2 | last meaningful line 1.0 h ago (6/6 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | so_3532038_pg_16567 | so_3532038_pg_16567 | pg_check | 0.1 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pc__cl254f2e73__r8b421e514-3194984 | s2eco-dp_kv3_pc | - | 2.4 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r877307f5d-211717 | s2eco-dp_kv3_pc_v1 | - | 2.2 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e08b358d-3557898 | s2eco-dp_kv3_pc_v1 | route | 5.7 | last meaningful line 0.2 h ago (517/517 lines) | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v6ne-3851185 | s2eco-dp_kv3_pv_v6ne | - | 0.6 |  | NO-DATA: no log found |  |
| epyc8 | s2wide_2279951 | s2wide_2279951 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | so_1471988_ff_1998 | so_1471988_ff_1998 | sta | 0.6 | last meaningful line 0.1 h ago (5598/5598 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | so_1471988_tt_1998 | so_1471988_tt_1998 | sta | 0.6 | last meaningful line 0.1 h ago (6000/6000 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | so_2854431_ff_43154 | so_2854431_ff_43154 | sta | 1.4 | last meaningful line 0.1 h ago (123554/123554 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel2 | otc-661448-25602 | 661448 | - | 10.0 |  | NO-DATA: no log found |  |
| intel2 | so_1433843_ff_70820 | so_1433843_ff_70820 | s2close.queue | 0.9 | last meaningful line 0.8 h ago (2/2 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | so_1433843_tt_70820 | so_1433843_tt_70820 | s2close.queue | 0.9 | last meaningful line 0.8 h ago (2/2 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-987274-29892 | 987274 | s2close.queue | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r0_p1__t1__pv8c197f8e-3592451 | s2eco-dp_col_h9_r0_p1__t1 | - | 1.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_857129_short_434fa013d4 | so_857129_short_434fa013d4 | scan | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-2655920 | col_h10_r0_p1__t1 | 4_2_tapbal_grt | 1.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t6-2507569 | dsdv_slice_c1x_C__t6 | 5_2_route | 19.5 |  | KEEP: S81-DSDV-PREFLOOR/c1x_t6.m11b	S81-DSDV-PREFLOOR	KEEP 12-17: c1x_t6 M11 LAYER ARM |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-1644859 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 19.9 |  | KEEP: dpkit-svc_lo_dsdv_svc_rs__t3-1644859	S81-SVC-OWNER	KEEP 12-17 09:19 PST e7 cap20 |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3148405 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 40.8 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-3416314 | svc_lo_dsdv_svc_rs__t7 | 3_5_place_dp | 40.7 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t3-3195724 | svc_lo_dsdv_svc_rs__t3 | 4_1_cts | 11.7 | last meaningful line 0.2 h ago (15203/15203 lines) | PROGRESS: log still growing |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t6-2305132 | svc_lo_dsdv_svc_rs__t6 | 3_3_place_gp | 10.0 | overflow best 0.2228 last 0.4215 rows 937 | before-window best 0.297, window best 0.2228 | PROGRESS: overflow improved 25.0 % in window |  |
| epyc10 | s81colmerge_arml_merge | s81colmerge_arml_merge | route | 45.5 | last meaningful line 1.1 h ago (3174/3174 lines) | PROGRESS: log still growing |  |
| epyc10 | s81colmerge_armm_merge | s81colmerge_armm_merge | route | 16.2 | last meaningful line 0.0 h ago (3868/3868 lines) | PROGRESS: log still growing |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t2-1492860 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 15.9 | last meaningful line 0.1 h ago (1124/1124 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-3858926 | dsdv_slice_lepw_mus_C__t1 | 5_2_route | 11.0 | drt_violations best 184919 last 184919 rows 1 | before-window best 184919, window best 184919 | PROGRESS: drt_violations: active iteration at 84889 < best completed total 184919 (in-iter |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-4019578 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 16.4 | repair_Violations best 312745 last 312745 rows 142 | before-window best 382581, window best 312745 | PROGRESS: repair_Violations improved 18.3 % in window |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-197369 | svc_lo_dsdv_svc_rs__t7 | 3_5_place_dp | 16.2 | repair_Violations best 402124 last 402124 rows 126 | before-window best 483855, window best 402124 | PROGRESS: repair_Violations improved 16.9 % in window |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r828e1c2a5-3958134 | s2eco-dp_kv3_pc_v1 | route | 7.3 | last meaningful line 0.2 h ago (518/518 lines) | PROGRESS: log still growing |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r817e6c402-3660361 | s2eco-dp_kv3_pc_v1 | route | 7.2 | last meaningful line 0.1 h ago (518/518 lines) | PROGRESS: log still growing |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r825eb3cd0-2808246 | s2eco-dp_kv3_pc_v1 | route | 7.6 | last meaningful line 0.4 h ago (516/516 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-2612202 | dsdv_slice_lepw_mus_C__t1 | 5_2_route | 14.2 | drt_violations best 5977 last 5977 rows 4 | before-window best 195632, window best 5977 | PROGRESS: drt_violations improved 96.9 % in window |  |
| epyc8 | eco2-trial-865516 | eco2-trial | eco2 | 6.5 | last meaningful line 0.0 h ago (787/787 lines) | PROGRESS: log still growing |  |
| epyc9 | otc-4181327-5958 | 4181327 | s2close.queue | 10.7 | last meaningful line 10.5 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 10.52 h < 12 h: silence is not a stall while the CPU  |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t6-3442530 | dsdv_slice_c1x_C__t6 | 5_1_grt | 18.8 | last meaningful line 14.0 h ago (290/311 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
