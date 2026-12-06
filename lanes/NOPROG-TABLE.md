# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-05 17:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'GRT-LABEL': 1, 'YOUNG': 93, 'NO-DATA': 24, 'EXCLUDED': 1, 'KEEP': 1, 'PROGRESS': 13}. Hosts without report: ['intel1', 'epyc2'].

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-hd_lep0N_h-2228881 | hd_lep0N_h | 4_2_tapbal_grt | 12.8 | last meaningful line 11.8 h ago (56/489 lines) | NO-PROGRESS: no new non-iteration log line for 11.8 h | REPORT-ONLY: lane-own kit (HEAD-CTL-SHIFT decides; |
| epyc9 | dpkit-coll_core-2559779 | coll_core | 5_1_grt | 8.4 | grt rounds 2 overflow 5:6453 -> 10:2766 | GRT-LABEL: DESIGN-FAIL: overflow 2766 at round 10 > 1000 |  |
| epyc10 | dpkit-KIT-2965096 | KIT | pregrt_ff_hold | 7.9 | repair_TNS best 43330.7 last 43330.7 rows 1 | YOUNG: evidence 2.0 h < 2.5 h |  |
| epyc10 | dpkit-cbn_q01__cld9ff4c40-3698938 | cbn_q01 | 1_2_yosys | 0.0 | last meaningful line -0.0 h ago (158/158 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q11__cl5cc92dfe-2482191 | cbn_q11 | 5_2_route | 8.1 | drt_violations best 54646 last 54646 rows 1 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t60-455466 | ot_s81sl_leaf__t60 | 5_2_route | 3.3 | drt_violations best 167074 last 167074 rows 1 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | eco2-base-1084159 | eco2-base | - | 2.7 |  | NO-DATA: no log found |  |
| epyc10 | eco2-base-3079227 | eco2-base | - | 7.8 |  | NO-DATA: no log found |  |
| epyc10 | eco2-base-3970169 | eco2-base | - | 4.0 |  | NO-DATA: no log found |  |
| epyc10 | eco2-eco1b-1307329 | eco2-eco1b | - | 2.5 |  | NO-DATA: no log found |  |
| epyc10 | eco2-eco5r2-1005881 | eco2-eco5r2 | - | 2.8 |  | NO-DATA: no log found |  |
| epyc10 | ecoshort-odb_ci3__hbm__q_spt2 | ecoshort-odb_ci3__hbm__q_spt2 | odb_ci3__hbm__q_spt2 | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | ot-rb-2120627-0-digest | ot-rb-2120627-0-digest | - | 0.6 |  | NO-DATA: no log found |  |
| epyc10 | otc-1842670-19430 | 1842670 | - | 2.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-2721853-12990 | 2721853 | 5_2_route | 8.0 | last meaningful line 0.5 h ago (1293/1294 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | otc-3351359-32159 | 3351359 | ss | 0.4 | last meaningful line 0.3 h ago (10/10 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-3530396-28193 | 3530396 | session | 0.2 | last meaningful line 0.2 h ago (1588/1588 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | p3ovf-route-v1 | p3ovf-route-v1 | 5_2_route | 3.8 | last meaningful line 0.1 h ago (1301/1302 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc10 | so_3495509_ff_73318 | so_3495509_ff_73318 | merged_gds_drc | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | so_3495509_tt_73318 | so_3495509_tt_73318 | merged_gds_drc | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-cbn_q01__cldd6ea846-3926585 | cbn_q01 | 1_1_yosys_canonicalize | 0.0 | last meaningful line 0.0 h ago (170/170 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-cbn_q11__cl49ae4555-3842991 | cbn_q11 | 2_1_floorplan | 0.2 | last meaningful line 0.0 h ago (118/118 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-ctl-274823 | ctl | 3_5_place_dp | 7.8 | last meaningful line 0.1 h ago (203/203 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | dpkit-cut-275349 | cut | 3_5_place_dp | 7.8 | last meaningful line 0.8 h ago (222/222 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepe_mu_LP__t2-162775 | dsdv_slice_lepe_mu_LP__t2 | 5_2_route | 12.2 | last meaningful line 0.2 h ago (297/298 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v3e-2491716 | kv3_pv_v3e | pregrt_ff_hold | 9.7 | repair_TNS best 2301.84 last 2301.84 rows 599 | YOUNG: current repair table younger than 2 h |  |
| epyc13 | dpkit-sle_fw_v2__cl69f5e854-361604 | sle_fw_v2 | 5_2_route | 12.0 | last meaningful line 0.2 h ago (289/290 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | dpkit-sle_fw_v2__cl69f5e854-3678140 | sle_fw_v2 | postcts_gate_FF | 12.8 | last meaningful line 0.3 h ago (107559/107559 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | dpkit-sle_su_l1__cl5ea486db-3519780 | sle_su_l1 | 3_4_place_resized | 0.6 | last meaningful line 0.0 h ago (251/251 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2970374 | slw_fe_v1 | postcts_gate_FF | 13.3 | last meaningful line 0.1 h ago (120518/120518 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | eco2-base-3199321 | eco2-base | - | 1.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-1219786-18763 | 1219786 | route | 3.6 | last meaningful line 0.1 h ago (260/260 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc13 | otc-2397056-11286 | 2397056 | detail-launch | 2.1 | last meaningful line 0.1 h ago (820/820 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc13 | otc-2423748-27493 | 2423748 | detail-launch | 2.1 | last meaningful line 0.0 h ago (644/644 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc13 | otc-2693619-15414 | 2693619 | detail-launch | 1.7 | last meaningful line 0.2 h ago (604/604 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | otc-2963076-6985 | 2963076 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc13 | otc-306220-9559 | 306220 | - | 7.8 |  | NO-DATA: no log found |  |
| epyc13 | otc-3098135-13734 | 3098135 | - | 5.8 |  | NO-DATA: no log found |  |
| epyc13 | otc-3937971-19892 | 3937971 | sw | 0.0 | last meaningful line 0.0 h ago (8/8 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t9-780335 | dsdv_slice_c1x_C__t9 | 2_1_floorplan | 2.8 | last meaningful line 0.0 h ago (102/102 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mu_C__t1-1620068 | dsdv_slice_lepw_mu_C__t1 | 4_1_cts | 3.9 | last meaningful line 0.0 h ago (141/141 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-kit-2185315 | kit | 4_1_cts | 8.1 | last meaningful line 0.3 h ago (10884/10884 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc7 | dpkit-native5m-487824 | native5m | 5_2_route | 4.3 | drt_violations best 61656 last 61656 rows 1 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_bftile__t1-573202 | ot_s81_bftile__t1 | 5_2_route | 1.1 | drt_violations best 16 last 16 rows 4 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t46-3284766 | ot_s81sl_leaf__t46 | 5_2_route | 11.9 | last meaningful line 0.2 h ago (297/298 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t60-2292827 | ot_s81sl_leaf__t60 | pregrt_ff_hold | 3.7 | repair_TNS best 583370 last 583370 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-2011398 | ot_s81sl_leaf__t75 | 4_1_cts | 3.8 | last meaningful line 0.0 h ago (11003/11003 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc7 | eco2-base-3224369 | eco2-base | - | 1.8 |  | NO-DATA: no log found |  |
| epyc7 | libinteg_rg_sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9__2bb0cd6a1a2f_FF | libinteg_rg_sle_hc2 | regen_FF | 0.0 | last meaningful line 0.0 h ago (151/151 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1539320-27994 | 1539320 | inc | 4.0 | last meaningful line 3.3 h ago (230/255 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc7 | otc-1620847-32297 | 1620847 | 5_2_route | 3.9 | drt_violations best 74 last 74 rows 7 | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc7 | otc-1760977-6372 | 1760977 | 5_2_route | 3.9 | drt_violations best 153760 last 153760 rows 1 | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc7 | otc-41540-417 | 41540 | detail-launch | 5.9 | last meaningful line 0.3 h ago (884/884 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc7 | otc-544613-10690 | 544613 | detail-launch | 5.7 | last meaningful line 0.0 h ago (754/754 lines) | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc7 | otc-761242-20810 | 761242 | - | 2.8 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-KIT-2840920 | KIT | 5_1_grt | 2.6 | last meaningful line 0.0 h ago (3406/3406 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | 5_2_route | 55.1 | last meaningful line 0.1 h ago (1313/1314 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-1077478 | col_h9_r2__t1 | 5_2_route | 13.8 | drt_violations best 120491 last 120491 rows 1 | YOUNG: evidence 6.1 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t3-1583744 | dsdv_slice_c1x_C__t3 | 3_5_place_dp | 6.9 | last meaningful line 0.8 h ago (54/54 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-r8c9.ctl-324818 | r8c9.ctl | 3_5_place_dp | 3.7 | last meaningful line 1.0 h ago (66/66 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-r8c9.opt-424117 | r8c9.opt | 3_5_place_dp | 3.7 | last meaningful line 1.0 h ago (67/67 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-3781457 | sle_st_a_v2 | port_bind | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_a_v2__pv4242de79-3528185 | sle_st_a_v2 | 2_2_floorplan_macro | 0.1 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-3296602 | slw_hc2 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (98/98 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl92142dac-157460 | slw_su_c | 4_1_cts | 3.8 | last meaningful line 0.3 h ago (8784/8784 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t1-3612444 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 4.2 | last meaningful line 1.8 h ago (49/49 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4-3560328 | svc_hi_dsdv_svc_rs__t4 | 3_5_place_dp | 2.3 | last meaningful line 0.5 h ago (68/68 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | eco2-base-3023962 | eco2-base | - | 2.6 |  | NO-DATA: no log found |  |
| epyc8 | libinteg_rg_s81p_slice_station__t49__23fe3077eb28_TT | libinteg_rg_s81p_slice_station__t49__23fe3077eb28_TT | regen_TT | 0.1 | last meaningful line 0.1 h ago (16/16 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | libinteg_rg_slw_fw_v1__clf51c11d8__clc7ddab13__025ee0b4384e_TT | libinteg_rg_slw_fw_v1 | regen_TT | 0.1 | last meaningful line 0.0 h ago (1017/1017 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | ot-rb-3043516-0-iter0 | ot-rb-3043516-0-iter0 | iter0 | 0.4 | last meaningful line 0.0 h ago (345/345 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-2508792-29173 | 2508792 | detail-launch | 0.6 | last meaningful line 0.1 h ago (677/677 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | otc-2874952-7669 | 2874952 | cor_g | 0.4 | last meaningful line 0.3 h ago (155/187 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-3008499-21133 | 3008499 | full | 0.4 | last meaningful line 0.3 h ago (114/114 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-3073152-19135 | 3073152 | cor_g | 0.3 | last meaningful line 0.3 h ago (155/166 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-3834696-24385 | 3834696 | - | 12.2 |  | NO-DATA: no log found |  |
| epyc8 | so_3848517_short_f67fb64f45 | so_3848517_short_f67fb64f45 | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | so_3848606_ff_29275 | so_3848606_ff_29275 | sta | 0.0 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | so_3848606_tt_29275 | so_3848606_tt_29275 | sta | 0.0 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | so_3848615_ff_13061 | so_3848615_ff_13061 | sta | 0.0 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | so_3848615_tt_13061 | so_3848615_tt_13061 | sta | 0.0 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | so_3848619_ff_40378 | so_3848619_ff_40378 | sta | 0.0 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | so_3848619_tt_40378 | so_3848619_tt_40378 | sta | 0.0 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | svc2sb-2441029 | svc2sb | 3_5_place_dp | 0.6 | last meaningful line 0.0 h ago (132/132 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-1703379 | dsdv_slice_c1x_C__t3 | 3_3_place_gp | 3.8 | last meaningful line 0.0 h ago (325/325 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-early_reset_route-2313001 | early_reset_route | tt_setup_repair | 6.2 | repair_Viol best 989 last 989 rows 45 | YOUNG: stage 0.9 h < 1 h |  |
| epyc9 | dpkit-hd_lep0N-2072199 | hd_lep0N | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (165/165 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N_h-3744004 | hd_lep0N_h | 4_2_tapbal_grt | 5.2 | last meaningful line 3.3 h ago (56/64 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p2-2334242 | kv3_hg_v1p2 | 4_1_cts | 3.4 | last meaningful line 0.0 h ago (8042/8042 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv-985998 | kv3_pv | 5_1_grt | 10.0 | last meaningful line 0.7 h ago (273/1283 lines) | YOUNG: evidence 1.8 h < 6 h |  |
| epyc9 | dpkit-kv3_pv_v3-1366479 | kv3_pv_v3 | pregrt_ff_hold | 9.6 | repair_TNS best 146661 last 146661 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-1869666 | ot_s81sl_leaf__t74 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (223/223 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-726002 | ot_s81sl_leaf__t74 | 5_1_grt | 7.0 | last meaningful line 0.1 h ago (171/171 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-reserve_route-1015301 | reserve_route | tt_setup_repair | 6.8 | repair_Violations best 20649 last 20688 rows 94 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-3697067 | sle_ctl | 4_1_cts | 2.4 | last meaningful line 0.3 h ago (16029/16029 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc9 | dpkit-sle_su_c-1502457 | sle_su_c | 4_1_cts | 3.9 | last meaningful line 0.3 h ago (9308/9308 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc9 | dpkit-sle_su_l1__cl5ea486db-2708516 | sle_su_l1 | hat_gate_before_TT | 3.1 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_c__cl19bb38ef-1506383 | slw_su_c | 4_1_cts | 3.9 | last meaningful line 0.2 h ago (8916/8916 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc9 | eco2-base-1566342 | eco2-base | - | 3.9 |  | NO-DATA: no log found |  |
| epyc9 | libinteg_rg_s81p_slice_station__t51_ot_s81_station_t51_native_e__810a14d93792_FF | libinteg_rg_s81p_slice_station__t51_ot_s81_station_t51_native_e__810a14d93792_FF | regen_FF | 0.1 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | libinteg_rg_slw_fe_v1__clfe325744__cldb4efe33__22f433990c26_TT | libinteg_rg_slw_fe_v1 | regen_TT | 0.1 | last meaningful line 0.1 h ago (709/709 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-2311455-2595 | 2311455 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-231392-156 | 231392 | - | 1.8 |  | NO-DATA: no log found |  |
| epyc9 | otc-347784-22171 | 347784 | detail-launch | 4.7 | last meaningful line 0.3 h ago (766/766 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc9 | otc-3980473-14262 | 3980473 | - | 2.2 |  | NO-DATA: no log found |  |
| intel2 | dpkit-cbf_q00_s2-3314770 | cbf_q00_s2 | 3_5_place_dp | 1.7 | last meaningful line 0.0 h ago (153/153 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-cbx_q10__cl89936551_h-3632095 | cbx_q10 | hold_gate | 1.4 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-cbx_q10__cl94a12200_h-3371114 | cbx_q10 | 5_1_grt | 1.7 | last meaningful line 0.0 h ago (151/151 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2039369 | serdes__t1 | 5_2_route | 14.0 | last meaningful line 0.8 h ago (298/299 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| intel2 | dpkit-serdes__t1__clb45db5be-892107 | serdes__t1 | 5_2_route | 3.7 | last meaningful line 0.3 h ago (301/302 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| intel2 | dpkit-sle_ctl__cla4f6f12f-1655006 | sle_ctl | 3_5_place_dp | 3.1 | last meaningful line 0.0 h ago (147/147 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | eco2-base-291400 | eco2-base | signoff | 0.8 | last meaningful line 0.8 h ago (2/2 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | otc-1221495-31269 | 1221495 | - | 7.3 |  | NO-DATA: no log found |  |
| intel2 | otc-2093343-9648 | 2093343 | 3_4_place_resized | 2.6 | last meaningful line 0.3 h ago (331/331 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | otc-2202396-28893 | 2202396 | - | 2.7 |  | NO-DATA: no log found |  |
| intel2 | otc-3234913-5949 | 3234913 | 3_5_place_dp | 1.8 | last meaningful line 0.0 h ago (61/61 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-4128700-317 | 4128700 | 5_1_grt | 0.0 | last meaningful line 0.0 h ago (152/152 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-837951-18727 | 837951 | - | 7.5 |  | NO-DATA: no log found |  |
| intel2 | so_457516_pg_96381 | so_457516_pg_96381 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-hd_lep0N_w-969774 | hd_lep0N_w | 4_2_tapbal_grt | 21.8 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc9 | dpkit-KIT-1986106 | KIT | 5_2_route | 3.6 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc10 | dpkit-KIT-2965452 | KIT | pregrt_ff_hold | 7.9 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc10 | otc-1883357-17027 | 1883357 | flow | 1.8 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | otc-1886385-32533 | 1886385 | flow_retry | 1.9 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-slw_su_c__cl19bb38ef-2428376 | slw_su_c | tt_setup_repair_grt | 9.8 | last meaningful line 0.2 h ago (44/44 lines) | PROGRESS: log still growing |  |
| epyc13 | otc-209515-10808 | 209515 | 5_1_grt | 7.9 | grt_hold_TNS best 0 last 0 rows 16 | PROGRESS: grt_hold_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | dpkit-ot_s81sl_leaf__t46-2816358 | ot_s81sl_leaf__t46 | 5_2_route | 12.2 | drt_violations best 328226 last 328226 rows 4 | before-window best 451611, window best 328226 | PROGRESS: drt_violations improved 27.3 % in window |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-2750889 | col_h9_r2__t1 | pregrt_ff_hold | 2.7 | repair_TNS best 0 last 0 rows 7 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | drcabort-router-3155399 | drcabort-router | route | 8.0 | last meaningful line 0.1 h ago (1458/1458 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-KIT-3316450 | KIT | pregrt_ff_hold | 7.9 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-serdes__t13-2624708 | serdes__t13 | hat_gate_before_FF | 8.4 | last meaningful line 0.2 h ago (36/36 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-sle_hc0__cl05696ed1-1127803 | sle_hc0 | 5_2_route | 14.3 | drt_violations best 104253 last 104253 rows 1 | before-window best 104253, window best 104253 | PROGRESS: drt_violations: active iteration at 21165 < best completed total 104253 (in-iter |  |
| intel2 | otc-1644977-5741 | 1644977 | 5_2_route | 7.0 | drt_violations best 37214 last 37214 rows 2 | before-window best 149537, window best 37214 | PROGRESS: drt_violations improved 75.1 % in window |  |
| intel2 | otc-2306462-24447 | 2306462 | route | 6.3 | last meaningful line 0.0 h ago (785/785 lines) | PROGRESS: log still growing |  |
