# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-17 15:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 6, 'GRT-LABEL': 2, 'YOUNG': 40, 'NO-DATA': 13, 'KEEP': 15, 'PROGRESS': 23}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-1561730 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 15.4 | last meaningful line 12.8 h ago (86/86 lines) | NO-PROGRESS: no new non-iteration log line for 12.8 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc14 | otc-3468503-21646 | 3468503 | stats_before | 44.6 | last meaningful line 24.9 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 24.9 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc14 | otc-3566731-4650 | 3566731 | stats_before | 22.2 | last meaningful line 20.4 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 20.4 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-1396890 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 14.9 | last meaningful line 14.3 h ago (99/99 lines) | NO-PROGRESS: no new non-iteration log line for 14.3 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t2-3896853 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 14.8 | overflow best 0.3003 last 0.5256 rows 915 | before-window best 0.3003, window best 0.3481 | NO-PROGRESS: overflow best 0.3481 vs 0.3003 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc8 | dpkit-dsdv_slice_c1x_C__t6-3697785 | dsdv_slice_c1x_C__t6 | 5_1_grt | 18.1 | grt rounds 4 overflow 5:40000 -> 10:12188 -> 15:7543 -> 20:6764 | GRT-LABEL: DESIGN-FAIL: overflow 12188 at round 10 > 1000 |  |
| epyc8 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-3771023 | dsdv_slice_lepe_nh_mus_C__t1 | 5_1_grt | 34.8 | grt rounds 2 overflow 5:65869 -> 10:54166 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t5-1832130 | dsdv_slice_c1x_C__t5 | 5_1_grt | 15.3 | last meaningful line 1.3 h ago (370/1377 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | otc-3428511-32733 | 3428511 | drv | 0.9 | last meaningful line 0.1 h ago (76/76 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | otc-3752304-8895 | 3752304 | s2close.queue | 0.7 | last meaningful line 0.5 h ago (4/4 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | otc-4172276-18552 | 4172276 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_hg_v1__r889141819-1973961 | s2eco-dp_kv3_hg_v1__r889141819 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl23f6a148-234423 | s2eco-dp_kv3_pc_v1 | - | 2.7 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r87bd89c1f-2696542 | s2eco-dp_kv3_pc_v1 | route | 0.7 | last meaningful line 0.1 h ago (447/447 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | otc-1409844-12278 | 1409844 | drv | 3.3 | last meaningful line 0.0 h ago (2356/2356 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8f64f1de3-2473081 | s2eco-dp_kv3_pc_v1 | route | 1.6 | last meaningful line 0.2 h ago (457/457 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | so_363095_ff_76928 | so_363095_ff_76928 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | so_363095_tt_76928 | so_363095_tt_76928 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | so_3710280_short_d7e9d34c68 | so_3710280_short_d7e9d34c68 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c3x_C__t1-2726719 | dsdv_slice_c3x_C__t1 | 3_5_place_dp | 4.1 | last meaningful line 0.1 h ago (153/153 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-3388238 | dsdv_slice_kv512_C__t1 | 5_1_grt | 10.5 | last meaningful line 1.7 h ago (337/1345 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-2310808 | dsdv_slice_lepw_mus_C__t1 | 5_2_route | 4.3 | last meaningful line 0.2 h ago (372/372 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-3858926 | dsdv_slice_lepw_mus_C__t1 | 5_2_route | 10.3 | drt_violations best 184919 last 184919 rows 1 | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hgi_v1__cl42bc8b12-1912551 | kv3_hgi_v1 | 3_3_place_gp | 0.9 | overflow best 0.1995 last 0.1995 rows 40 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-kv3_hgi_v6-874521 | kv3_hgi_v6 | 3_3_place_gp | 1.1 | overflow best 0.2204 last 0.369 rows 26 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-kv3_hgi_v7-2518908 | kv3_hgi_v7 | 3_1_place_gp_skip_io | 0.7 | overflow best 0.7075 last 0.726 rows 8 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-kv3_hgi_v8-2663523 | kv3_hgi_v8 | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.0 h ago (530/530 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Wi-2726518 | kv3_hub_Wi | 6_report | 16.5 | last meaningful line 0.8 h ago (164/164 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1n-2750468 | kv3_pv_v1n | 2_1_floorplan | 0.6 | last meaningful line 0.2 h ago (401/401 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t8-3142885 | ot_s81sl_leaf__t8 | 5_1_grt | 0.5 | last meaningful line 0.1 h ago (51/51 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t3-1476583 | svc_hi_dsdv_svc_rs__t3 | 3_1_place_gp_skip_io | 1.0 | overflow best 0.9245 last 0.9245 rows 9 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-1959111 | svc_lo_dsdv_svc_rs__t7 | 4_1_cts | 2.3 | last meaningful line 2.0 h ago (110/110 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | otc-1404434-18926 | 1404434 | do | 1.0 | last meaningful line 0.0 h ago (158/158 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | otc-3889360-4184 | 3889360 | drv | 0.3 | last meaningful line 0.1 h ago (39/39 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pv_v6n-1149351 | s2eco-dp_kv3_pv_v6n | s2close.queue | 4.8 | last meaningful line 4.8 h ago (5/5 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc7 | prd-s2eco-ot_s81sl_leaf__t40__cl86ea32b3-3299963 | s2eco-ot_s81sl_leaf__t40 | route | 0.2 | last meaningful line 0.0 h ago (165/165 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | so_3305020_ff_44566 | so_3305020_ff_44566 | s2close.queue | 0.5 | last meaningful line 0.3 h ago (6/6 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | so_3305020_tt_44566 | so_3305020_tt_44566 | s2close.queue | 0.5 | last meaningful line 0.3 h ago (6/6 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | so_3532038_ff_16567 | so_3532038_ff_16567 | sta | 0.4 | last meaningful line 0.1 h ago (4968/4968 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | so_3532038_tt_16567 | so_3532038_tt_16567 | sta | 0.4 | last meaningful line 0.1 h ago (5392/5392 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | eco2-trial-865516 | eco2-trial | eco2 | 5.8 | last meaningful line 0.2 h ago (596/596 lines) | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc8 | otc-3858193-30400 | 3858193 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (15/15 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pc__cl254f2e73__r8b421e514-3194984 | s2eco-dp_kv3_pc | - | 1.7 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r877307f5d-211717 | s2eco-dp_kv3_pc_v1 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r8c9cba7ae-702913 | s2eco-dp_kv3_pc_v1 | route | 5.6 | last meaningful line 0.0 h ago (1155/1155 lines) | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e08b358d-3557898 | s2eco-dp_kv3_pc_v1 | route | 5.0 | last meaningful line 0.1 h ago (511/511 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc8 | so_2713337_ff_17029 | so_2713337_ff_17029 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc8 | so_2713337_tt_17029 | so_2713337_tt_17029 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc8 | so_2854431_ff_43154 | so_2854431_ff_43154 | sta | 0.6 | last meaningful line 0.0 h ago (6379/6379 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | so_2854431_tt_43154 | so_2854431_tt_43154 | sta | 0.6 | last meaningful line 0.0 h ago (6928/6928 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t6-2503666 | s2eco-dp_ot_s81sl_leaf__t6 | - | 1.7 |  | NO-DATA: no log found |  |
| intel2 | dpkit-dsdv_slice_iq_C__t1-3851291 | dsdv_slice_iq_C__t1 | 5_1_grt | 7.5 | last meaningful line 3.0 h ago (346/1356 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| intel2 | otc-661448-25602 | 661448 | - | 9.2 |  | NO-DATA: no log found |  |
| intel2 | so_1433843_ff_70820 | so_1433843_ff_70820 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (2/2 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_1433843_tt_70820 | so_1433843_tt_70820 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (2/2 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_col_h9_r0_p1__t1__pv697f40c9-2438515 | s2eco-dp_col_h9_r0_p1__t1 | - | 1.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r0_p1__t1__pv8c197f8e-3592451 | s2eco-dp_col_h9_r0_p1__t1 | - | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r0_p1__t1__pvb3e2a60a-3599401 | s2eco-dp_col_h9_r0_p1__t1 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-2655920 | col_h10_r0_p1__t1 | 4_1_cts | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h10_r0_p1__t1__cl911743eb-1992805 | col_h10_r0_p1__t1 | postplace_setup | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t6-2507569 | dsdv_slice_c1x_C__t6 | 5_2_route | 18.7 |  | KEEP: S81-DSDV-PREFLOOR/c1x_t6.m11b	S81-DSDV-PREFLOOR	KEEP 12-17: c1x_t6 M11 LAYER ARM |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-1644859 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 19.2 |  | KEEP: dpkit-svc_lo_dsdv_svc_rs__t3-1644859	S81-SVC-OWNER	KEEP 12-17 09:19 PST e7 cap20 |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3148405 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 40.1 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-3416314 | svc_lo_dsdv_svc_rs__t7 | 3_5_place_dp | 39.9 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t3-3195724 | svc_lo_dsdv_svc_rs__t3 | 4_1_cts | 10.9 | last meaningful line 0.1 h ago (176/176 lines) | PROGRESS: log still growing |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t6-2305132 | svc_lo_dsdv_svc_rs__t6 | 3_3_place_gp | 9.2 | overflow best 0.2228 last 0.4561 rows 818 | before-window best 0.297, window best 0.2228 | PROGRESS: overflow improved 25.0 % in window |  |
| epyc10 | s81colmerge_arml_merge | s81colmerge_arml_merge | route | 44.8 | last meaningful line 0.4 h ago (3174/3174 lines) | PROGRESS: log still growing |  |
| epyc10 | s81colmerge_armm_merge | s81colmerge_armm_merge | route | 15.5 | last meaningful line 0.0 h ago (3540/3540 lines) | PROGRESS: log still growing |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t2-1492860 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 15.1 | last meaningful line 0.0 h ago (1043/1043 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-4019578 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 15.6 | repair_Violations best 320080 last 320080 rows 134 | before-window best 395856, window best 320080 | PROGRESS: repair_Violations improved 19.1 % in window |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-197369 | svc_lo_dsdv_svc_rs__t7 | 3_5_place_dp | 15.5 | repair_Violations best 409953 last 409953 rows 120 | before-window best 500471, window best 409953 | PROGRESS: repair_Violations improved 18.1 % in window |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r828e1c2a5-3958134 | s2eco-dp_kv3_pc_v1 | route | 6.5 | last meaningful line 0.2 h ago (514/514 lines) | PROGRESS: log still growing |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r817e6c402-3660361 | s2eco-dp_kv3_pc_v1 | route | 6.5 | last meaningful line 0.1 h ago (514/514 lines) | PROGRESS: log still growing |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r825eb3cd0-2808246 | s2eco-dp_kv3_pc_v1 | route | 6.8 | last meaningful line 0.2 h ago (512/512 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-1919420 | dsdv_slice_lepw_mus_C__t1 | 5_2_route | 13.7 | drt_violations best 4197 last 4197 rows 5 | before-window best 173271, window best 4197 | PROGRESS: drt_violations improved 97.6 % in window |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-2612202 | dsdv_slice_lepw_mus_C__t1 | 5_2_route | 13.4 | drt_violations best 40439 last 40439 rows 2 | before-window best 195632, window best 40439 | PROGRESS: drt_violations improved 79.3 % in window |  |
| epyc9 | otc-4181327-5958 | 4181327 | s2close.queue | 9.9 | last meaningful line 9.8 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 9.77 h < 12 h: silence is not a stall while the CPU w |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t6-3442530 | dsdv_slice_c1x_C__t6 | 5_1_grt | 18.1 | last meaningful line 13.3 h ago (290/311 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
