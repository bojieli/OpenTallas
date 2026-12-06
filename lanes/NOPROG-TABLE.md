# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-05 17:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'UNSIGNABLE': 2, 'GRT-LABEL': 2, 'NO-DATA': 23, 'YOUNG': 77, 'EXCLUDED': 1, 'KEEP': 1, 'PROGRESS': 10}. Hosts without report: ['intel1', 'epyc2'].

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-hd_lep0N_h-2228881 | hd_lep0N_h | 4_2_tapbal_grt | 13.6 | last meaningful line 12.5 h ago (56/490 lines) | NO-PROGRESS: no new non-iteration log line for 12.5 h | REPORT-ONLY: lane-own kit (HEAD-CTL-SHIFT decides; |
| epyc13 | dpkit-slw_su_c__cl19bb38ef-2428376 | slw_su_c | hat_gate_before_FF | 10.8 | last meaningful line 0.3 h ago (42/42 lines) | UNSIGNABLE: tt_setup_keep.log latest setup WNS -357.83 ps (< -300, gate TT >= -42); job age  | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc9 | dpkit-kv3_hg_v1p2-2334242 | kv3_hg_v1p2 | tt_setup_repair | 4.1 | repair_Violations best 5353 last 5353 rows 91 | UNSIGNABLE: tt_setup_repair.log latest setup WNS -322.20 ps (< -300, gate TT >= -42); job ag | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc9 | dpkit-coll_core-2559779 | coll_core | 5_1_grt | 9.2 | grt rounds 2 overflow 5:4072 -> 10:3205 | GRT-LABEL: DESIGN-FAIL: overflow 3205 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_pv-985998 | kv3_pv | 5_1_grt | 10.7 | grt rounds 2 overflow 5:45319 -> 10:43744 | GRT-LABEL: DESIGN-FAIL: overflow 43744 at round 10 > 1000 |  |
| epyc10 | dpkit-KIT-2965096 | KIT | pregrt_ff_hold | 8.6 | repair_TNS best 43330.7 last 43330.7 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc10 | dpkit-cbf_q00_s2-4087429 | cbf_q00_s2 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (5867/5867 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q01__cld9ff4c40-3698938 | cbn_q01 | 3_3_place_gp | 0.8 | overflow best 0.4765 last 0.4765 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-cbn_q11__cl5cc92dfe-2482191 | cbn_q11 | 5_2_route | 8.8 | drt_violations best 54646 last 54646 rows 1 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t60-455466 | ot_s81sl_leaf__t60 | 5_2_route | 4.0 | drt_violations best 40428 last 40428 rows 2 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t60-48247 | ot_s81sl_leaf__t60 | 3_1_place_gp_skip_io | 0.2 | overflow best 0.8551 last 0.8551 rows 4 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-sle_su_l1__cl5ea486db-4070528 | sle_su_l1 | 3_3_place_gp | 0.4 | overflow best 0.4692 last 0.4785 rows 14 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | eco-abs-192278 | eco-abs | generate_abstract | 0.1 | last meaningful line 0.0 h ago (52/52 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | eco2-base-1084159 | eco2-base | - | 3.5 |  | NO-DATA: no log found |  |
| epyc10 | eco2-base-3970169 | eco2-base | - | 4.8 |  | NO-DATA: no log found |  |
| epyc10 | eco2-eco1b-1307329 | eco2-eco1b | - | 3.3 |  | NO-DATA: no log found |  |
| epyc10 | ot-rb-2120627-0-digest | ot-rb-2120627-0-digest | - | 1.3 |  | NO-DATA: no log found |  |
| epyc10 | ot-rb-3495509-0-digest | ot-rb-3495509-0-digest | - | 0.6 |  | NO-DATA: no log found |  |
| epyc10 | otc-1842670-19430 | 1842670 | - | 2.7 |  | NO-DATA: no log found |  |
| epyc10 | otc-2721853-12990 | 2721853 | 5_2_route | 8.7 | last meaningful line 0.3 h ago (1299/1300 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | p3ovf-route-v1 | p3ovf-route-v1 | 5_2_route | 4.5 | last meaningful line 0.3 h ago (1305/1306 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc10 | so_223559_ff_77156 | so_223559_ff_77156 | merged_gds_drc | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | so_223559_tt_77156 | so_223559_tt_77156 | merged_gds_drc | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-cbn_q01__cldd6ea846-3926585 | cbn_q01 | 3_3_place_gp | 1.0 | overflow best 0.1288 last 0.1288 rows 40 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-cbn_q11__cl49ae4555-3842991 | cbn_q11 | 3_5_place_dp | 1.2 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepe_mu_LP__t2-162775 | dsdv_slice_lepe_mu_LP__t2 | 5_2_route | 13.2 | drt_violations best 140002 last 140002 rows 1 | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v3e-2491716 | kv3_pv_v3e | 5_1_grt | 10.7 | last meaningful line 0.1 h ago (195/195 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-sle_fw_v2__cl69f5e854-361604 | sle_fw_v2 | 5_2_route | 13.0 | last meaningful line 0.1 h ago (301/302 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc13 | dpkit-sle_fw_v2__cl69f5e854-3678140 | sle_fw_v2 | 5_2_route | 13.8 | last meaningful line 0.0 h ago (279/279 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2970374 | slw_fe_v1 | 5_2_route | 14.3 | last meaningful line 0.1 h ago (158/158 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | eco2-base-3199321 | eco2-base | - | 2.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-1219786-18763 | 1219786 | route | 4.6 | last meaningful line 0.0 h ago (1300/1300 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc13 | otc-2693619-15414 | 2693619 | detail-launch | 2.7 | last meaningful line 0.0 h ago (710/710 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc13 | otc-2963076-6985 | 2963076 | - | 2.4 |  | NO-DATA: no log found |  |
| epyc13 | otc-306220-9559 | 306220 | - | 8.8 |  | NO-DATA: no log found |  |
| epyc13 | otc-377832-28701 | 377832 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-396788-5583 | 396788 | chain-launch | 0.1 | last meaningful line 0.0 h ago (233/233 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-396861-22701 | 396861 | 5_2_route | 0.1 | last meaningful line 0.0 h ago (231/231 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t9-780335 | dsdv_slice_c1x_C__t9 | 3_3_place_gp | 3.5 | last meaningful line 0.1 h ago (61/61 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mu_C__t1-1620068 | dsdv_slice_lepw_mu_C__t1 | 4_1_cts | 4.7 | repair_Viol best 2151 last 2151 rows 567 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | dpkit-kit-2185315 | kit | 4_1_cts | 8.9 | last meaningful line 0.3 h ago (10962/10962 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc7 | dpkit-native5m-487824 | native5m | 5_2_route | 5.1 | drt_violations best 61656 last 61656 rows 1 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_bftile__t1-573202 | ot_s81_bftile__t1 | merged_gds_drc | 1.8 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-ot_s81sl_leaf__t46-3284766 | ot_s81sl_leaf__t46 | 5_2_route | 12.6 | last meaningful line 0.1 h ago (305/306 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t60-2292827 | ot_s81sl_leaf__t60 | 5_1_grt | 4.4 | last meaningful line 0.2 h ago (281/1285 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-2011398 | ot_s81sl_leaf__t75 | 4_1_cts | 4.5 | last meaningful line 0.0 h ago (11139/11139 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc7 | eco2-base-3224369 | eco2-base | - | 2.6 |  | NO-DATA: no log found |  |
| epyc7 | libinteg_rg_sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__8ac29a544ad6_TT | libinteg_rg_sle_hc0 | regen_TT | 0.1 | last meaningful line 0.0 h ago (187/187 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | libinteg_rg_slw_fw_v1__clf51c11d8__clc7ddab13__025ee0b4384e_FF | libinteg_rg_slw_fw_v1 | regen_FF | 0.2 | last meaningful line 0.2 h ago (1018/1018 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-1760977-6372 | 1760977 | 5_2_route | 4.6 | drt_violations best 153760 last 153760 rows 1 | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc7 | otc-761242-20810 | 761242 | - | 3.5 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-KIT-2840920 | KIT | 5_2_route | 3.4 | last meaningful line 0.0 h ago (1154/1154 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | 5_2_route | 55.9 | last meaningful line 0.8 h ago (1315/1316 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-2750889 | col_h9_r2__t1 | 5_1_grt | 3.4 | last meaningful line 0.0 h ago (54/54 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t3-1583744 | dsdv_slice_c1x_C__t3 | 3_5_place_dp | 7.6 | last meaningful line 1.5 h ago (54/54 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | dpkit-r8c9.ctl-324818 | r8c9.ctl | 3_5_place_dp | 4.5 | last meaningful line 0.0 h ago (160/160 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | dpkit-r8c9.opt-424117 | r8c9.opt | 3_5_place_dp | 4.4 | last meaningful line 0.1 h ago (150/150 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-3296602 | slw_hc2 | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (142/142 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl19bb38ef-4053239 | slw_su_c | 3_3_place_gp | 0.6 | overflow best 0.5761 last 0.5761 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-slw_su_c__cl92142dac-157460 | slw_su_c | 4_1_cts | 4.6 | last meaningful line 0.0 h ago (9147/9147 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl92142dac-4051733 | slw_su_c | 3_3_place_gp | 0.6 | overflow best 0.5752 last 0.5752 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t1-3612444 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 4.9 | last meaningful line 2.5 h ago (49/49 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4-3560328 | svc_hi_dsdv_svc_rs__t4 | 3_5_place_dp | 3.1 | last meaningful line 1.3 h ago (68/68 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | eco2-base-3023962 | eco2-base | - | 3.3 |  | NO-DATA: no log found |  |
| epyc8 | libinteg_rg_slw_fe_v1__clfe325744__cldb4efe33__22f433990c26_FF | libinteg_rg_slw_fe_v1 | regen_FF | 0.2 | last meaningful line 0.2 h ago (710/710 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-3073152-19135 | 3073152 | cor_g | 1.1 | last meaningful line 1.0 h ago (155/193 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | otc-3834696-24385 | 3834696 | - | 13.0 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-KIT-2737570 | KIT | 5_1_grt | 0.4 | last meaningful line 0.0 h ago (1280/1281 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-KIT-2950114 | KIT | 5_1_grt | 0.2 | last meaningful line 0.0 h ago (1156/1156 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-KIT-2976598 | KIT | 5_1_grt | 0.2 | last meaningful line 0.0 h ago (1201/1201 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-KIT-3316450 | KIT | 5_1_grt | 8.7 | last meaningful line 0.4 h ago (1280/2304 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-cbf_q00__cl870de686-2917979 | cbf_q00 | 2_1_floorplan | 0.2 | repair_Viol best 6144 last 6144 rows 724 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-1703379 | dsdv_slice_c1x_C__t3 | 3_5_place_dp | 4.6 | last meaningful line 0.1 h ago (54/54 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-early_reset_route-2313001 | early_reset_route | tt_setup_repair | 7.0 | repair_Violations best 20686 last 20731 rows 112 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N-2072199 | hd_lep0N | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (468/468 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N_h-3744004 | hd_lep0N_h | 4_2_tapbal_grt | 6.0 | last meaningful line 4.0 h ago (56/65 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3-1366479 | kv3_pv_v3 | pregrt_ff_hold | 10.3 | repair_TNS best 146661 last 146661 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-1869666 | ot_s81sl_leaf__t74 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (9503/9503 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-726002 | ot_s81sl_leaf__t74 | 5_1_grt | 7.7 | last meaningful line 0.1 h ago (1872/1898 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-reserve_route-1015301 | reserve_route | pregrt_ff_hold | 7.6 | repair_TNS best 8431.58 last 8431.58 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-serdes__t13-2624708 | serdes__t13 | 5_1_grt | 9.1 | last meaningful line 0.0 h ago (1311/1375 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-3697067 | sle_ctl | 4_1_cts | 3.2 | last meaningful line 0.0 h ago (16122/16122 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc9 | dpkit-sle_su_c-1502457 | sle_su_c | 4_1_cts | 4.7 | last meaningful line 0.0 h ago (9633/9633 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc9 | dpkit-sle_su_c-2696931 | sle_su_c | 3_1_place_gp_skip_io | 0.4 | overflow best 0.9183 last 0.9183 rows 11 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-sle_su_l1__cl5ea486db-2708516 | sle_su_l1 | 5_1_grt | 3.8 | last meaningful line 0.0 h ago (1775/1814 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_c__cl19bb38ef-1506383 | slw_su_c | 4_1_cts | 4.7 | last meaningful line 0.1 h ago (9063/9063 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc9 | eco2-base-1566342 | eco2-base | - | 4.6 |  | NO-DATA: no log found |  |
| epyc9 | libinteg_rg_sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59__8a9fdeb8fc8f_FF | libinteg_rg_sle_hc0 | regen_FF | 0.1 | last meaningful line 0.0 h ago (172/172 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-231392-156 | 231392 | - | 2.6 |  | NO-DATA: no log found |  |
| epyc9 | otc-3086811-17719 | 3086811 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-3980473-14262 | 3980473 | - | 3.0 |  | NO-DATA: no log found |  |
| intel2 | dpkit-cbx_q10__cl89936551_h-3632095 | cbx_q10 | 5_1_grt | 2.2 | last meaningful line 0.0 h ago (1710/1710 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | dpkit-cbx_q10__cl94a12200_h-3371114 | cbx_q10 | 5_1_grt | 2.4 | last meaningful line 0.0 h ago (1844/1868 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | dpkit-seqhost__t1-2837282 | seqhost__t1 | 2_1_floorplan | 0.3 | repair_Viol best 2319 last 2319 rows 714 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2039369 | serdes__t1 | 5_2_route | 14.8 | last meaningful line 0.2 h ago (304/305 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| intel2 | dpkit-serdes__t1__clb45db5be-892107 | serdes__t1 | 5_2_route | 4.5 | last meaningful line 0.5 h ago (305/306 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| intel2 | dpkit-sle_su_l1__cl5ea486db-1994713 | sle_su_l1 | 3_3_place_gp | 0.4 | overflow best 0.2009 last 0.2009 rows 41 | YOUNG: stage 0.3 h < 1 h |  |
| intel2 | eco2-base-291400 | eco2-base | signoff | 1.5 | last meaningful line 1.5 h ago (2/2 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel2 | otc-1221495-31269 | 1221495 | - | 8.0 |  | NO-DATA: no log found |  |
| intel2 | otc-1951239-23151 | 1951239 | ss | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-2093343-9648 | 2093343 | 3_5_place_dp | 3.4 | last meaningful line 0.0 h ago (177/177 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | otc-2202396-28893 | 2202396 | - | 3.4 |  | NO-DATA: no log found |  |
| intel2 | otc-3234913-5949 | 3234913 | 4_1_cts | 2.6 | last meaningful line 0.0 h ago (213/213 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-406479-15325 | 406479 | 5_3_fillcell | 0.0 | last meaningful line 0.0 h ago (25/25 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-4128700-317 | 4128700 | 5_1_grt | 0.8 | last meaningful line 0.0 h ago (288/290 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-hd_lep0N_w-969774 | hd_lep0N_w | 4_2_tapbal_grt | 22.5 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc9 | dpkit-KIT-1986106 | KIT | 5_2_route | 4.4 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc10 | dpkit-KIT-2965452 | KIT | pregrt_ff_hold | 8.6 | repair_Violations best 1092 last 1092 rows 15 | before-window best 77168, window best 1092 | PROGRESS: repair_Violations improved 98.6 % in window |  |
| epyc10 | otc-1883357-17027 | 1883357 | flow | 2.5 | repair_Violations best 0 last 0 rows 10 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | otc-1886385-32533 | 1886385 | flow_retry | 2.7 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | otc-209515-10808 | 209515 | 5_1_grt | 8.9 | grt_hold_TNS best 0 last 0 rows 18 | PROGRESS: grt_hold_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | dpkit-ot_s81sl_leaf__t46-2816358 | ot_s81sl_leaf__t46 | 5_2_route | 12.9 | drt_violations best 328226 last 328226 rows 4 | before-window best 414112, window best 328226 | PROGRESS: drt_violations improved 20.7 % in window |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-1077478 | col_h9_r2__t1 | 5_2_route | 14.6 | drt_violations best 128 last 128 rows 6 | before-window best 120491, window best 128 | PROGRESS: drt_violations improved 99.9 % in window |  |
| epyc8 | drcabort-router-3155399 | drcabort-router | route | 8.8 | last meaningful line 0.0 h ago (1520/1520 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-sle_hc0__cl05696ed1-1127803 | sle_hc0 | 5_2_route | 15.1 | drt_violations best 8004 last 8004 rows 3 | before-window best 104253, window best 8004 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel2 | otc-1644977-5741 | 1644977 | 5_2_route | 7.8 | drt_violations best 3808 last 3808 rows 4 | before-window best 149537, window best 3808 | PROGRESS: drt_violations improved 97.5 % in window |  |
| intel2 | otc-2306462-24447 | 2306462 | route | 7.1 | last meaningful line 0.0 h ago (1419/1419 lines) | PROGRESS: log still growing |  |
