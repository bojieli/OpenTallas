# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-05 17:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'UNSIGNABLE': 2, 'GRT-LABEL': 1, 'NO-DATA': 23, 'YOUNG': 79, 'EXCLUDED': 1, 'KEEP': 1, 'PROGRESS': 12}. Hosts without report: ['intel1', 'epyc2'].

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-hd_lep0N_h-2228881 | hd_lep0N_h | 4_2_tapbal_grt | 13.1 | last meaningful line 12.0 h ago (56/489 lines) | NO-PROGRESS: no new non-iteration log line for 12.0 h | REPORT-ONLY: lane-own kit (HEAD-CTL-SHIFT decides; |
| epyc13 | dpkit-slw_su_c__cl19bb38ef-2428376 | slw_su_c | tt_setup_repair_grt | 10.3 | repair_Violations best 0 last 0 rows 68 | UNSIGNABLE: tt_setup_repair_grt.log latest setup WNS -357.83 ps (< -300, gate TT >= -42); jo | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc9 | dpkit-kv3_hg_v1p2-2334242 | kv3_hg_v1p2 | tt_setup_repair | 3.6 | repair_Violations best 58499 last 58499 rows 11 | UNSIGNABLE: tt_setup_repair.log latest setup WNS -322.20 ps (< -300, gate TT >= -42); job ag | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc9 | dpkit-kv3_pv-985998 | kv3_pv | 5_1_grt | 10.2 | grt rounds 2 overflow 5:45319 -> 10:43744 | GRT-LABEL: DESIGN-FAIL: overflow 43744 at round 10 > 1000 |  |
| epyc10 | dpkit-KIT-2965096 | KIT | pregrt_ff_hold | 8.1 | repair_TNS best 43330.7 last 43330.7 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc10 | dpkit-cbn_q01__cld9ff4c40-3698938 | cbn_q01 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.9987 last 0.9987 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-cbn_q11__cl5cc92dfe-2482191 | cbn_q11 | 5_2_route | 8.3 | drt_violations best 54646 last 54646 rows 1 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t60-455466 | ot_s81sl_leaf__t60 | 5_2_route | 3.5 | drt_violations best 167074 last 167074 rows 1 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | eco2-base-1084159 | eco2-base | - | 3.0 |  | NO-DATA: no log found |  |
| epyc10 | eco2-base-3970169 | eco2-base | - | 4.3 |  | NO-DATA: no log found |  |
| epyc10 | eco2-eco1b-1307329 | eco2-eco1b | - | 2.8 |  | NO-DATA: no log found |  |
| epyc10 | eco2-fin-3788377 | eco2-fin | 6_report | 0.2 | last meaningful line 0.0 h ago (122/122 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | ot-rb-2120627-0-digest | ot-rb-2120627-0-digest | - | 0.8 |  | NO-DATA: no log found |  |
| epyc10 | ot-rb-3495509-0-digest | ot-rb-3495509-0-digest | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-1842670-19430 | 1842670 | - | 2.2 |  | NO-DATA: no log found |  |
| epyc10 | otc-1883357-17027 | 1883357 | flow | 2.0 | repair_TNS best 1.08783e+07 last 1.08783e+07 rows 43 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | otc-2721853-12990 | 2721853 | 5_2_route | 8.2 | last meaningful line 0.3 h ago (1295/1296 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | otc-3530396-28193 | 3530396 | session | 0.4 | last meaningful line 0.3 h ago (1588/1588 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-3987489-25329 | 3987489 | gen_lint_yosys | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | p3ovf-route-v1 | p3ovf-route-v1 | 5_2_route | 4.0 | last meaningful line 0.4 h ago (1301/1302 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc13 | dpkit-cbn_q01__cldd6ea846-3926585 | cbn_q01 | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.0 h ago (49/49 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-cbn_q11__cl49ae4555-3842991 | cbn_q11 | 3_2_place_iop | 0.7 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepe_mu_LP__t2-162775 | dsdv_slice_lepe_mu_LP__t2 | 5_2_route | 12.7 | drt_violations best 140002 last 140002 rows 1 | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc13 | dpkit-sle_fw_v2__cl69f5e854-361604 | sle_fw_v2 | 5_2_route | 12.5 | last meaningful line 0.3 h ago (295/296 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | dpkit-sle_fw_v2__cl69f5e854-3678140 | sle_fw_v2 | postcts_gate_FF | 13.3 | last meaningful line 0.7 h ago (107559/107559 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2970374 | slw_fe_v1 | postcts_gate_FF | 13.8 | last meaningful line 0.5 h ago (120518/120518 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc13 | eco2-base-3199321 | eco2-base | - | 1.5 |  | NO-DATA: no log found |  |
| epyc13 | otc-1219786-18763 | 1219786 | route | 4.1 | last meaningful line 0.0 h ago (660/660 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc13 | otc-2693619-15414 | 2693619 | 5_2_route | 2.2 | drt_violations best 78 last 78 rows 7 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc13 | otc-2963076-6985 | 2963076 | - | 1.9 |  | NO-DATA: no log found |  |
| epyc13 | otc-306220-9559 | 306220 | - | 8.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-3098135-13734 | 3098135 | - | 6.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-5719-15830 | 5719 | chain-launch | 0.2 | last meaningful line 0.0 h ago (242/242 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t9-780335 | dsdv_slice_c1x_C__t9 | 3_1_place_gp_skip_io | 3.0 | overflow best 0.871 last 0.8747 rows 8 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mu_C__t1-1620068 | dsdv_slice_lepw_mu_C__t1 | 4_1_cts | 4.2 | last meaningful line 0.0 h ago (155/155 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-kit-2185315 | kit | 4_1_cts | 8.4 | last meaningful line 0.0 h ago (10928/10929 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc7 | dpkit-native5m-487824 | native5m | 5_2_route | 4.6 | drt_violations best 61656 last 61656 rows 1 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_bftile__t1-573202 | ot_s81_bftile__t1 | merged_gds_drc | 1.3 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-ot_s81sl_leaf__t46-3284766 | ot_s81sl_leaf__t46 | 5_2_route | 12.1 | last meaningful line 0.3 h ago (299/300 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t60-2292827 | ot_s81sl_leaf__t60 | pregrt_ff_hold | 3.9 | repair_Violations best 2700 last 2773 rows 41 | YOUNG: stage 0.8 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-2011398 | ot_s81sl_leaf__t75 | 4_1_cts | 4.0 | last meaningful line 0.0 h ago (11074/11074 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | eco2-base-3224369 | eco2-base | - | 2.1 |  | NO-DATA: no log found |  |
| epyc7 | libinteg_rg_slw_fw_v1__clf51c11d8__clc7ddab13__025ee0b4384e_TT | libinteg_rg_slw_fw_v1 | regen_TT | 0.0 | last meaningful line 0.0 h ago (1015/1015 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1620847-32297 | 1620847 | 5_2_route | 4.2 | drt_violations best 74 last 74 rows 7 | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc7 | otc-1760977-6372 | 1760977 | 5_2_route | 4.1 | drt_violations best 153760 last 153760 rows 1 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc7 | otc-41540-417 | 41540 | detail-launch | 6.1 | last meaningful line 0.5 h ago (884/884 lines) | YOUNG: evidence 6.1 h < 7.5 h |  |
| epyc7 | otc-544613-10690 | 544613 | detail-launch | 6.0 | last meaningful line 0.0 h ago (891/891 lines) | YOUNG: evidence 6.0 h < 7.5 h |  |
| epyc7 | otc-761242-20810 | 761242 | - | 3.0 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-KIT-2840920 | KIT | 5_1_grt | 2.9 | last meaningful line 0.0 h ago (3509/3541 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | 5_2_route | 55.4 | last meaningful line 0.4 h ago (1313/1314 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t3-1583744 | dsdv_slice_c1x_C__t3 | 3_5_place_dp | 7.1 | last meaningful line 1.0 h ago (54/54 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-r8c9.ctl-324818 | r8c9.ctl | 3_5_place_dp | 4.0 | last meaningful line 1.3 h ago (66/66 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | dpkit-r8c9.opt-424117 | r8c9.opt | 3_5_place_dp | 3.9 | last meaningful line 1.3 h ago (67/67 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-3781457 | sle_st_a_v2 | 3_3_place_gp | 0.3 | overflow best 0.3928 last 0.3942 rows 29 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-sle_st_a_v2__pv4242de79-3528185 | sle_st_a_v2 | 3_4_place_resized | 0.4 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-3296602 | slw_hc2 | 4_1_cts | 0.5 | last meaningful line 0.1 h ago (103/103 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl19bb38ef-4053239 | slw_su_c | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (347/347 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl92142dac-157460 | slw_su_c | 4_1_cts | 4.1 | last meaningful line 0.1 h ago (8797/8797 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl92142dac-4051733 | slw_su_c | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (360/360 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t1-3612444 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 4.4 | last meaningful line 2.0 h ago (49/49 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4-3560328 | svc_hi_dsdv_svc_rs__t4 | 3_5_place_dp | 2.6 | last meaningful line 0.8 h ago (68/68 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | eco2-base-3023962 | eco2-base | - | 2.8 |  | NO-DATA: no log found |  |
| epyc8 | libinteg_rg_s81p_slice_station__t49__23fe3077eb28_TT | libinteg_rg_s81p_slice_station__t49__23fe3077eb28_TT | regen_TT | 0.0 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | libinteg_rg_slw_fe_v1__clfe325744__cldb4efe33__22f433990c26_TT | libinteg_rg_slw_fe_v1 | regen_TT | 0.0 | last meaningful line 0.0 h ago (579/579 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | ot-rb-4187340-0-iter0 | ot-rb-4187340-0-iter0 | iter0 | 0.1 | last meaningful line 0.0 h ago (213/213 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-2508792-29173 | 2508792 | detail-launch | 0.8 | last meaningful line 0.3 h ago (677/677 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | otc-2874952-7669 | 2874952 | cor_g | 0.7 | last meaningful line 0.5 h ago (155/209 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | otc-3073152-19135 | 3073152 | cor_g | 0.6 | last meaningful line 0.5 h ago (155/179 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | otc-3834696-24385 | 3834696 | - | 12.5 |  | NO-DATA: no log found |  |
| epyc8 | so_177735_pg_43737 | so_177735_pg_43737 | pg_check | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | so_184292_tt_97803 | so_184292_tt_97803 | sta | 0.0 | last meaningful line 0.0 h ago (4896/4896 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | so_202591_ff_82168 | so_202591_ff_82168 | sta | 0.0 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | so_202591_tt_82168 | so_202591_tt_82168 | sta | 0.0 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-KIT-3316450 | KIT | 5_1_grt | 8.2 | last meaningful line -0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-coll_core-2559779 | coll_core | 5_1_grt | 8.7 | last meaningful line 0.5 h ago (281/1294 lines) | YOUNG: evidence 0.7 h < 6 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-1703379 | dsdv_slice_c1x_C__t3 | 3_3_place_gp | 4.1 | overflow best 0.5698 last 0.5698 rows 38 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-early_reset_route-2313001 | early_reset_route | tt_setup_repair | 6.5 | repair_Violations best 23896 last 23896 rows 12 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N-2072199 | hd_lep0N | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (274/274 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N_h-3744004 | hd_lep0N_h | 4_2_tapbal_grt | 5.5 | last meaningful line 3.5 h ago (56/65 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3-1366479 | kv3_pv_v3 | pregrt_ff_hold | 9.8 | repair_TNS best 146661 last 146661 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-1869666 | ot_s81sl_leaf__t74 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (348/348 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-726002 | ot_s81sl_leaf__t74 | hold_after_tt_grt | 7.2 | repair_Remaining best 280082 last 280082 rows 9 | YOUNG: stage 0.6 h < 1 h |  |
| epyc9 | dpkit-reserve_route-1015301 | reserve_route | tt_setup_repair | 7.1 | repair_Violations best 20629 last 20638 rows 147 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t13-2624708 | serdes__t13 | 5_1_grt | 8.6 | last meaningful line 0.0 h ago (169/169 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-3697067 | sle_ctl | 4_1_cts | 2.7 | last meaningful line 0.1 h ago (16095/16095 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc9 | dpkit-sle_su_c-1502457 | sle_su_c | 4_1_cts | 4.2 | last meaningful line 0.0 h ago (9322/9322 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc9 | dpkit-sle_su_l1__cl5ea486db-2708516 | sle_su_l1 | 5_1_grt | 3.3 | last meaningful line 0.0 h ago (159/159 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_c__cl19bb38ef-1506383 | slw_su_c | 4_1_cts | 4.2 | last meaningful line 0.0 h ago (8930/8930 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc9 | eco2-base-1566342 | eco2-base | - | 4.1 |  | NO-DATA: no log found |  |
| epyc9 | libinteg_rg_sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9__2bb0cd6a1a2f_TT | libinteg_rg_sle_hc2 | regen_TT | 0.1 | last meaningful line 0.0 h ago (176/176 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | libinteg_rg_slw_hc0__cl4f54b7a3__pvd0aa3ddc__62fdba3ab04d_TT | libinteg_rg_slw_hc0 | regen_TT | 0.1 | last meaningful line 0.0 h ago (250/250 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-231392-156 | 231392 | - | 2.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-347784-22171 | 347784 | detail-launch | 4.9 | last meaningful line 0.1 h ago (816/816 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc9 | otc-3980473-14262 | 3980473 | - | 2.5 |  | NO-DATA: no log found |  |
| intel2 | dpkit-cbx_q10__cl89936551_h-3632095 | cbx_q10 | pregrt_ff_hold | 1.7 | last meaningful line 0.0 h ago (720/720 lines) | YOUNG: evidence 0.2 h < 2.5 h |  |
| intel2 | dpkit-cbx_q10__cl94a12200_h-3371114 | cbx_q10 | 5_1_grt | 1.9 | last meaningful line 0.0 h ago (189/189 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2039369 | serdes__t1 | 5_2_route | 14.3 | last meaningful line 0.7 h ago (300/301 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| intel2 | dpkit-serdes__t1__clb45db5be-892107 | serdes__t1 | 5_2_route | 4.0 | last meaningful line 0.2 h ago (303/304 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| intel2 | eco2-base-291400 | eco2-base | signoff | 1.0 | last meaningful line 1.0 h ago (2/2 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | otc-1221495-31269 | 1221495 | - | 7.5 |  | NO-DATA: no log found |  |
| intel2 | otc-1320449-25176 | 1320449 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | otc-2093343-9648 | 2093343 | 3_5_place_dp | 2.9 | last meaningful line 0.0 h ago (77/77 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-2202396-28893 | 2202396 | merged_9 | 2.9 | last meaningful line -0.0 h ago (278/278 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-3234913-5949 | 3234913 | 3_5_place_dp | 2.1 | last meaningful line 0.1 h ago (162/162 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | otc-4128700-317 | 4128700 | 5_1_grt | 0.3 | last meaningful line 0.0 h ago (167/167 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | so_457516_pg_96381 | so_457516_pg_96381 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-hd_lep0N_w-969774 | hd_lep0N_w | 4_2_tapbal_grt | 22.0 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc9 | dpkit-KIT-1986106 | KIT | 5_2_route | 3.9 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc10 | dpkit-KIT-2965452 | KIT | pregrt_ff_hold | 8.1 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc10 | otc-1886385-32533 | 1886385 | flow_retry | 2.2 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-kv3_pv_v3e-2491716 | kv3_pv_v3e | pregrt_ff_hold | 10.2 | repair_TNS best 0 last 0 rows 807 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc13 | otc-209515-10808 | 209515 | 5_1_grt | 8.4 | grt_hold_TNS best 0.6 last 5.615 rows 17 | before-window best 28756.8, window best 0.6 | PROGRESS: grt_hold_TNS improved 100.0 % in window |  |
| epyc13 | otc-3937971-19892 | 3937971 | 4_1_cts | 0.5 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-ot_s81sl_leaf__t46-2816358 | ot_s81sl_leaf__t46 | 5_2_route | 12.4 | drt_violations best 328226 last 328226 rows 4 | before-window best 414112, window best 328226 | PROGRESS: drt_violations improved 20.7 % in window |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-1077478 | col_h9_r2__t1 | 5_2_route | 14.1 | drt_violations best 24123 last 24123 rows 2 | before-window best 120491, window best 24123 | PROGRESS: drt_violations improved 80.0 % in window |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-2750889 | col_h9_r2__t1 | pregrt_ff_hold | 2.9 | repair_TNS best 0 last 0 rows 143 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | drcabort-router-3155399 | drcabort-router | route | 8.3 | last meaningful line 0.1 h ago (1462/1462 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-sle_hc0__cl05696ed1-1127803 | sle_hc0 | 5_2_route | 14.6 | drt_violations best 13543 last 13543 rows 2 | before-window best 104253, window best 13543 | PROGRESS: drt_violations improved 87.0 % in window |  |
| intel2 | otc-1644977-5741 | 1644977 | 5_2_route | 7.3 | drt_violations best 37214 last 37214 rows 2 | before-window best 149537, window best 37214 | PROGRESS: drt_violations improved 75.1 % in window |  |
| intel2 | otc-2306462-24447 | 2306462 | route | 6.6 | last meaningful line 0.0 h ago (1013/1013 lines) | PROGRESS: log still growing |  |
