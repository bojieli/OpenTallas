# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-01 06:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'UNSIGNABLE': 1, 'GRT-LABEL': 15, 'YOUNG': 180, 'NO-DATA': 8, 'PROGRESS': 9}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-1369854 | svc_hi_dsdv_svc_rs__t3_rs | 3_5_place_dp | 7.4 | last meaningful line 6.8 h ago (45/45 lines) | NO-PROGRESS: no new non-iteration log line for 6.8 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-kv3_pv_v6ne-2580796 | kv3_pv_v6ne | tt_setup_repair | 3.1 | repair_Viol best 1429 last 1429 rows 9 | UNSIGNABLE: tt_setup_repair.log latest setup WNS -340.38 ps (< -300, gate TT >= -42); job ag | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc10 | dpkit-cbf_q01-3164917 | cbf_q01 | 5_1_grt | 2.4 | grt rounds 2 overflow 5:1753 -> 10:1526 | GRT-LABEL: DESIGN-FAIL: overflow 1526 at round 10 > 1000 |  |
| epyc10 | dpkit-cbf_q01_s2-1831865 | cbf_q01_s2 | 5_1_grt | 3.3 | grt rounds 2 overflow 5:30239 -> 10:1927 | GRT-LABEL: DESIGN-FAIL: overflow 1927 at round 10 > 1000 |  |
| epyc10 | dpkit-cbn_q01__cldd6ea846-749974 | cbn_q01 | 5_1_grt | 4.2 | grt rounds 2 overflow 5:24862 -> 10:1900 | GRT-LABEL: DESIGN-FAIL: overflow 1900 at round 10 > 1000 |  |
| epyc10 | dpkit-cbn_q11__cl49ae4555-3097030 | cbn_q11 | 5_1_grt | 2.4 | grt rounds 2 overflow 5:13635 -> 10:9974 | GRT-LABEL: DESIGN-FAIL: overflow 9974 at round 10 > 1000 |  |
| epyc10 | dpkit-ot_s81sl_leaf__t6-144744 | ot_s81sl_leaf__t6 | 5_1_grt | 4.5 | grt rounds 2 overflow 5:54818 -> 10:33126 | GRT-LABEL: DESIGN-FAIL: overflow 33126 at round 10 > 1000 |  |
| epyc13 | dpkit-hd_lep0N-2557604 | hd_lep0N | 5_1_grt | 4.8 | grt rounds 0 overflow  | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc13 | dpkit-hd_lep0N-701141 | hd_lep0N | 5_1_grt | 6.2 | grt rounds 1 overflow 5:51999 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc7 | dpkit-cbf_q00__cl1b5a6458-4009098 | cbf_q00 | 5_1_grt | 6.1 | grt rounds 2 overflow 5:19155 -> 10:1237 | GRT-LABEL: DESIGN-FAIL: overflow 1237 at round 10 > 1000 |  |
| epyc7 | dpkit-cbf_q11-1711816 | cbf_q11 | 5_1_grt | 2.6 | grt rounds 2 overflow 5:11918 -> 10:4046 | GRT-LABEL: DESIGN-FAIL: overflow 4046 at round 10 > 1000 |  |
| epyc7 | dpkit-cbf_q11-492500 | cbf_q11 | 5_1_grt | 5.8 | grt rounds 2 overflow 5:10912 -> 10:3118 | GRT-LABEL: DESIGN-FAIL: overflow 3118 at round 10 > 1000 |  |
| epyc7 | dpkit-kv3_pv_v8e-3165056 | kv3_pv_v8e | 5_1_grt | 6.5 | grt rounds 2 overflow 5:93348 -> 10:62945 | GRT-LABEL: DESIGN-FAIL: overflow 62945 at round 10 > 1000 |  |
| epyc7 | dpkit-serdes__t12-2022557 | serdes__t12 | 5_1_grt | 2.4 | grt rounds 2 overflow 5:5254 -> 10:3329 | GRT-LABEL: DESIGN-FAIL: overflow 3329 at round 10 > 1000 |  |
| epyc7 | dpkit-serdes__t2-2020346 | serdes__t2 | 5_1_grt | 2.4 | grt rounds 2 overflow 5:5165 -> 10:2875 | GRT-LABEL: DESIGN-FAIL: overflow 2875 at round 10 > 1000 |  |
| epyc9 | dpkit-cbn_q11__cl5cc92dfe-1662867 | cbn_q11 | 5_1_grt | 6.2 | grt rounds 2 overflow 5:3980 -> 10:1418 | GRT-LABEL: DESIGN-FAIL: overflow 1418 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_pv_v8e-3464342 | kv3_pv_v8e | 5_1_grt | 5.4 | grt rounds 2 overflow 5:93348 -> 10:62945 | GRT-LABEL: DESIGN-FAIL: overflow 62945 at round 10 > 1000 |  |
| epyc10 | dpkit-cbf_q01_s2-916898 | cbf_q01_s2 | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (5820/5820 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2700257 | col_h9_r1__t1 | tt_setup_repair | 2.7 | repair_TNS best 23945.9 last 23945.9 rows 532 | YOUNG: stage 0.8 h < 1 h |  |
| epyc10 | dpkit-kv3_pv_v2ne-2539065 | kv3_pv_v2ne | tt_setup_repair | 2.7 | repair_TNS best 2893.85 last 2893.85 rows 47 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t16-1244302 | ot_s81sl_leaf__t16 | 4_1_cts | 0.8 | last meaningful line -0.0 h ago (6520/6520 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-405166 | ot_s81sl_leaf__t24 | 5_1_grt | 4.4 | last meaningful line 0.1 h ago (171/171 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t39-790333 | ot_s81sl_leaf__t39 | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (7942/7942 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t44__clf4ea6d4b-1241315 | ot_s81sl_leaf__t44 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (7313/7313 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t52-1841373 | ot_s81sl_leaf__t52 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (162/162 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-serdes__t12-1534807 | serdes__t12 | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-3104691 | sle_hc0 | 4_1_cts | 2.4 | last meaningful line 0.1 h ago (6106/6106 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc10 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-127165 | sle_hc2 | 5_1_grt | 4.6 | last meaningful line 0.0 h ago (149/149 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-467473 | sle_st_b_v1 | 3_5_place_dp | 1.3 | last meaningful line 0.0 h ago (132/132 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t26-486468 | slice_station__t26 | abstract_exact | 4.4 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t27-489354 | slice_station__t27 | 5_2_route | 4.4 | last meaningful line 0.2 h ago (276/277 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t51-353325 | slice_station__t51 | 5_1_grt | 4.4 | last meaningful line 0.2 h ago (263/1267 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-374123 | slw_fe_v2 | 5_1_grt | 4.4 | last meaningful line 0.0 h ago (145/145 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_c__cl19bb38ef-803837 | slw_su_c | 3_3_place_gp | 1.1 | overflow best 0.0997 last 0.0997 rows 48 | YOUNG: stage 0.8 h < 1 h |  |
| epyc10 | drdfull_full5_qc_7b32_drt | drdfull_full5_qc_7b32_drt | drt | 3.2 | last meaningful line 2.8 h ago (1436/1436 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc10 | drdfull_full5_s81_c085_drt | drdfull_full5_s81_c085_drt | drt | 4.4 | last meaningful line 4.0 h ago (1514/1514 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc10 | otc-1732228-23701 | 1732228 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc13 | die-integ-s81clk-B2 | die-integ-s81clk-B2 | kit | 0.8 | last meaningful line 0.0 h ago (11563/11563 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-cbn_q00__cld7bf7197-1901755 | cbn_q00 | 5_1_grt | 5.3 | repair_TNS best 101396 last 101396 rows 13 | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-2619287 | col_h10_r2__t1 | postcts_gate_TT | 4.8 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3390276 | col_h10_r2__t1 | 5_1_grt | 4.3 | last meaningful line 0.1 h ago (1281/2288 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2691948 | col_h9_r1__t1 | pregrt_ff_hold | 4.7 | repair_TNS best 16016.7 last 16016.7 rows 1 | YOUNG: evidence 1.2 h < 2.5 h |  |
| epyc13 | dpkit-kv3_hub_Eo-3863515 | kv3_hub_Eo | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.0 h ago (68/68 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hub_Wo-2502324 | kv3_hub_Wo | 3_4_place_resized | 1.5 | last meaningful line 0.0 h ago (356/356 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hub_Wo-3877505 | kv3_hub_Wo | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.0 h ago (52/52 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v3e-1118560 | kv3_pv_v3e | 4_1_cts | 2.5 | last meaningful line 0.2 h ago (11546/11546 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v4ne-1118323 | kv3_pv_v4ne | 4_1_cts | 2.5 | last meaningful line 0.1 h ago (8233/8233 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t17-104970 | ot_s81sl_leaf__t17 | 3_1_place_gp_skip_io | 0.2 | overflow best 0.8069 last 0.8069 rows 20 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t22-433543 | ot_s81sl_leaf__t22 | 1_1_yosys_canonicalize | 0.0 | last meaningful line 0.0 h ago (307/307 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t29-4065389 | ot_s81sl_leaf__t29 | 3_3_place_gp | 0.4 | overflow best 0.7162 last 0.7162 rows 17 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t53__clb66fa5cb-18770 | ot_s81sl_leaf__t53 | 3_3_place_gp | 0.3 | last meaningful line 0.0 h ago (200/200 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t56-3970204 | ot_s81sl_leaf__t56 | 3_3_place_gp | 0.4 | last meaningful line 0.1 h ago (252/252 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t72-26939 | ot_s81sl_leaf__t72 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.9055 last 0.929 rows 16 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | dpkit-slice_station__t49-1843105 | slice_station__t49 | 5_2_route | 5.4 | drt_violations best 20751 last 20751 rows 1 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t50__cld84c9e24-1791195 | slice_station__t50 | abstract_exact | 5.4 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-slw_hc2__cla3497502__cldc737267-1842799 | slw_hc2 | pregrt_ff_hold | 5.4 | repair_Violations best 86764 last 86764 rows 16 | YOUNG: stage 0.6 h < 1 h |  |
| epyc13 | dpkit-slw_su_c__cl19bb38ef-3507913 | slw_su_c | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (8276/8276 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_l1__cla2a78701-985414 | slw_su_l1 | postcts_gate_TT | 2.7 | last meaningful line -0.0 h ago (31303/31303 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-tt_ctlm-2601549 | tt_ctlm | 5_1_grt | 4.8 | last meaningful line 0.0 h ago (154/154 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | eco-abs-170795 | eco-abs | generate_abstract | 0.2 | last meaningful line 0.1 h ago (45/45 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-423610-12496 | 423610 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc2 | dpkit-cbn_q01__cld9ff4c40-978174 | cbn_q01 | 5_1_grt | 5.0 | last meaningful line 0.0 h ago (189/189 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-coll_core-40999 | coll_core | 4_1_cts | 1.9 | last meaningful line 0.1 h ago (11929/11929 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hg_v1p3__r8c662a835-1489901 | kv3_hg_v1p3__r8c662a835 | 3_3_place_gp | 0.5 | last meaningful line 0.0 h ago (348/348 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v4-1135541 | kv3_pv_v4 | pregrt_ff_hold | 4.8 | repair_TNS best 90861 last 90861 rows 1 | YOUNG: evidence 1.2 h < 2.5 h |  |
| epyc2 | dpkit-serdes__t1__clfe1f0815-1160376 | serdes__t1 | 5_1_grt | 4.8 | last meaningful line 0.0 h ago (202/202 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-1644111 | sle_hc0 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (90/90 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-2832805 | sle_hc0 | postcts_gate_TT | 6.9 | last meaningful line 0.0 h ago (416/416 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-2837785 | sle_hc0 | postcts_gate_FF | 6.9 | last meaningful line 0.1 h ago (398/398 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t38-903161 | slice_station__t38 | 5_2_route | 5.1 | drt_violations best 26999 last 26999 rows 1 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t40__clc8fb2c8c-1153396 | slice_station__t40 | 5_2_route | 4.8 | drt_violations best 16757 last 16757 rows 1 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t42__clcf44e680-907383 | slice_station__t42 | 5_2_route | 5.1 | drt_violations best 18221 last 18221 rows 1 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t6__cl54a9ceeb-909708 | slice_station__t6 | abstract_exact | 5.0 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2751217 | slw_fe_v1 | 5_1_grt | 7.0 | last meaningful line 0.3 h ago (306/1313 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc2 | dpkit-slw_fw_v3-2843977 | slw_fw_v3 | 5_1_grt | 6.9 | last meaningful line 0.5 h ago (306/1892 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc2 | drd_veh10_B_drt | drd_veh10_B_drt | drt | 0.3 | last meaningful line 0.0 h ago (520/520 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | drd_veh9_B_both_drt | drd_veh9_B_both_drt | drt | 0.6 | last meaningful line 0.0 h ago (635/635 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc2 | drd_veh9_B_v89_drt | drd_veh9_B_v89_drt | drt | 0.6 | last meaningful line 0.0 h ago (641/641 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc2 | drd_veh9_Bshift_v89_drt | drd_veh9_Bshift_v89_drt | drt | 0.6 | last meaningful line 0.1 h ago (592/592 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc2 | drdfull_DIE-INTEG-1201_drt_head_abut_ndr_drt | drdfull_DIE-INTEG-1201_drt_head_abut_ndr_drt | drt | 1.5 | last meaningful line 1.3 h ago (239/239 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc2 | so_2037256_ff_8052 | so_2037256_ff_8052 | merged_gds_drc | 0.1 |  | NO-DATA: empty log |  |
| epyc2 | so_2037256_tt_8052 | so_2037256_tt_8052 | merged_gds_drc | 0.1 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-cbf_q00_s2-2059161 | cbf_q00_s2 | 5_1_grt | 5.0 | last meaningful line 0.2 h ago (269/1273 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-cbn_q01__cld9ff4c40-3144592 | cbn_q01 | 5_2_route | 6.5 | last meaningful line 0.3 h ago (295/296 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | dpkit-cbx_q10__cl89936551-2078274 | cbx_q10 | 5_2_route | 5.0 | drt_violations best 41562 last 41562 rows 1 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Wi-1192556 | kv3_hub_Wi | 3_5_place_dp | 5.5 | last meaningful line 0.0 h ago (153/153 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v12e-319579 | kv3_pv_v12e | 4_1_cts | 3.6 | last meaningful line 0.3 h ago (13541/13541 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v4e-2393748 | kv3_pv_v4e | 4_1_cts | 2.2 | last meaningful line 0.1 h ago (7421/7421 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t46-1153361 | ot_s81sl_leaf__t46 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.4093 last 0.4093 rows 33 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-serdes__t13-2563980 | serdes__t13 | pregrt_ff_hold | 2.1 | repair_TNS best 10292.5 last 10292.5 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-serdes__t14-2622961 | serdes__t14 | 5_1_grt | 2.1 | last meaningful line 0.1 h ago (167/167 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t15__cla3d02796-2716175 | serdes__t15 | tt_setup_repair | 2.0 | last meaningful line 0.0 h ago (72/72 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t1__clb45db5be-2332171 | serdes__t1 | 5_1_grt | 2.2 | last meaningful line 0.0 h ago (169/169 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t1__clfe1f0815-2810353 | serdes__t1 | pregrt_ff_hold | 2.0 | last meaningful line 0.0 h ago (89/89 lines) | YOUNG: evidence 0.1 h < 2.5 h |  |
| epyc7 | dpkit-serdes__t4-2810476 | serdes__t4 | pregrt_ff_hold | 2.0 | repair_TNS best 1700.08 last 1700.08 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-sle_hc0__cl05696ed1-1684369 | sle_hc0 | 5_1_grt | 5.2 | last meaningful line 0.0 h ago (2071/2077 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v1__cl989804f6__cl18eece69-2452614 | sle_st_a_v1 | 5_2_route | 4.8 | last meaningful line 0.0 h ago (277/278 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-2520160 | sle_st_a_v2 | 5_2_route | 4.7 | drt_violations best 74638 last 74638 rows 1 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-2427434 | sle_st_a_v2 | 5_2_route | 4.8 | drt_violations best 45473 last 45473 rows 1 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | dpkit-sle_su_l1__cl5ea486db-2050807 | sle_su_l1 | 5_2_route | 5.0 | drt_violations best 106676 last 106676 rows 1 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t43-1744266 | slice_station__t43 | 5_2_route | 5.2 | last meaningful line 0.3 h ago (281/282 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-1713830 | slw_st_a_v1 | 5_2_route | 5.2 | last meaningful line 0.2 h ago (279/280 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-slw_su_l1__cla2a78701-3872349 | slw_su_l1 | 5_1_grt | 6.2 | grt_hold_TNS best 2.6 last 2.6 rows 14 | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc7 | kvtls-cts-kv3_hg.place-2682732 | kvtls-cts-kv3_hg.place | 4_1_cts | 2.0 | last meaningful line 0.7 h ago (7244/7244 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | absobs-S81.iqf__t1-3695511 | absobs-S81.iqf__t1 | S81.slice_station__t26 | 0.0 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q00__cl622f65d2-2311330 | cbn_q00 | 3_5_place_dp | 0.7 | last meaningful line 0.0 h ago (60/60 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl89936551_h-2049729 | cbx_q10 | 5_1_grt | 4.7 | repair_TNS best 597151 last 597151 rows 19 | YOUNG: stage 0.7 h < 1 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-1819206 | col_h10_r0_p1__t1 | 3_4_place_resized | 0.9 | last meaningful line 0.0 h ago (325/325 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-2528883 | col_h9_r0_p4__t1 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (6088/6088 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-iqf__t1-3271514 | iqf__t1 | postcts_gate_FF | 4.2 | last meaningful line -0.0 h ago (18130/18130 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-iqf__t1-341044 | iqf__t1 | postcts_gate_TT | 3.7 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v4e-2835659 | kv3_pv_v4e | 4_1_cts | 0.5 | last meaningful line 0.2 h ago (6819/6819 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-seqhost__t1-566811 | seqhost__t1 | 5_1_grt | 3.6 | last meaningful line 0.0 h ago (158/158 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t16-611851 | serdes__t16 | 5_1_grt | 3.6 | last meaningful line 0.2 h ago (283/1290 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_a_v1__cl67389ecd-3469483 | sle_st_a_v1 | postcts_gate_FF | 6.9 | last meaningful line 0.5 h ago (42743/42743 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-1391503 | sle_st_a_v1 | postcts_gate_TT | 5.0 | last meaningful line 0.1 h ago (1042/1042 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t25-326372 | slice_station__t25 | postcts_gate_FF | 5.4 | last meaningful line 0.0 h ago (419/419 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t1-3353891 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 6.9 | last meaningful line 4.8 h ago (48/48 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-3814221 | svc_hi_dsdv_svc_rs__t6_rs | 3_5_place_dp | 5.6 | last meaningful line 4.5 h ago (46/46 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t2-2922428 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 4.3 | overflow best 0.2982 last 0.4264 rows 91 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t3-2717511 | svc_lo_dsdv_svc_rs__t3 | 3_3_place_gp | 4.4 | overflow best 0.3161 last 0.5278 rows 68 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t4-1894584 | svc_lo_dsdv_svc_rs__t4 | 3_3_place_gp | 4.7 | overflow best 0.2954 last 0.314 rows 116 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t5-3037784 | svc_lo_dsdv_svc_rs__t5 | 3_3_place_gp | 4.3 | overflow best 0.2982 last 0.55 rows 96 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t6-1879688 | svc_lo_dsdv_svc_rs__t6 | 3_3_place_gp | 4.7 | overflow best 0.2998 last 0.3931 rows 115 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2946030 | svc_lo_dsdv_svc_rs_w__t1 | 3_3_place_gp | 4.3 | overflow best 0.2995 last 0.5659 rows 110 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | otc-3305234-22781 | 3305234 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | otc-3389046-6360 | 3389046 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | otc-3389579-30706 | 3389579 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | absobs-S81.slice_station__t30__clcedefe91-1797015 | absobs-S81.slice_station__t30 | S81.slice_station__t31 | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | absobs-S81.slice_station__t31-1799012 | absobs-S81.slice_station__t31 | S81.slice_station__t31 | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | ap-render-cb2e9cd3b72e-1825212 | ap-render-cb2e9cd3b72e | dump | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-hd_mesh-3676839 | hd_mesh | postcts_gate_TT | 7.1 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1__r88f4bfb40-1441899 | kv3_hg_v1__r88f4bfb40 | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (538/538 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p3__r838481cd7-3131396 | kv3_hg_v1p3__r838481cd7 | 5_1_grt | 5.5 | last meaningful line 1.8 h ago (318/1327 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p4-1140605 | kv3_hg_v1p4 | 3_1_place_gp_skip_io | 0.5 | overflow best 0.7071 last 0.7455 rows 21 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-kv3_hgi_v1__cl141fc26e-1202735 | kv3_hgi_v1 | 3_3_place_gp | 0.4 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v1__cl42bc8b12-1081402 | kv3_hgi_v1 | 3_3_place_gp | 0.5 | overflow best 0.2431 last 0.2431 rows 35 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-kv3_hgi_v2__cl2862d491-1158398 | kv3_hgi_v2 | 3_3_place_gp | 0.4 | overflow best 0.1991 last 0.1991 rows 4 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-kv3_hgi_v3-1337365 | kv3_hgi_v3 | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (494/494 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v4-1231020 | kv3_hgi_v4 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.672 last 0.672 rows 11 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-kv3_hgi_v5-531260 | kv3_hgi_v5 | 3_4_place_resized | 0.9 | last meaningful line 0.1 h ago (238/238 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v6-1272487 | kv3_hgi_v6 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.9385 last 0.9385 rows 2 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | dpkit-kv3_hgi_v7-1252318 | kv3_hgi_v7 | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.0 h ago (500/500 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v8-739891 | kv3_hgi_v8 | 3_3_place_gp | 0.8 | overflow best 0.1952 last 0.1952 rows 30 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-kv3_hub_C-1659075 | kv3_hub_C | 3_3_place_gp | 6.2 | overflow best 0.0966 last 0.0999 rows 90 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v2-1975976 | kv3_pv_v2 | tt_setup_repair | 3.4 | repair_TNS best 383752 last 383752 rows 177 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3-1630832 | kv3_pv_v3 | tt_setup_repair | 3.7 | repair_TNS best 4342.45 last 4342.45 rows 406 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v6e-76847 | kv3_pv_v6e | 4_1_cts | 1.1 | last meaningful line 0.1 h ago (6616/6616 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-native59-1032838 | native59 | 5_1_grt | 4.2 | last meaningful line 0.1 h ago (155/155 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-3275677 | sle_hc0 | 5_1_grt | 5.5 | last meaningful line 0.0 h ago (2077/2083 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-98755 | sle_hc2 | hat_gate_before_TT | 4.8 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-sle_sc_v1__cl115da35f-3391247 | sle_sc_v1 | 5_1_grt | 5.4 | last meaningful line 0.1 h ago (2251/2286 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | dpkit-sle_st_a_v2__pv4242de79-569615 | sle_st_a_v2 | 5_2_route | 4.5 | last meaningful line 0.2 h ago (290/291 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-slice_station__t37-3303931 | slice_station__t37 | 5_2_route | 5.4 | last meaningful line 0.1 h ago (280/280 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-slice_station__t50__cl39451317-2145825 | slice_station__t50 | 5_2_route | 6.0 | drt_violations best 23885 last 23885 rows 1 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc9 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2543606 | slw_fe_v1 | pregrt_ff_hold | 5.8 | repair_TNS best 38064.3 last 38064.3 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-345438 | slw_fw_v1 | 5_1_grt | 4.6 | last meaningful line 0.0 h ago (157/157 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-slw_hc2__cla3497502__cl16607c7a-1343313 | slw_hc2 | 3_1_place_gp_skip_io | 0.3 | last meaningful line -0.0 h ago (75/75 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_hc3__clccfc3e6b__pvcca9ff41-1682827 | slw_hc3 | 5_2_route | 6.2 | last meaningful line 0.1 h ago (292/293 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-slw_hc3__clccfc3e6b__pvcca9ff41-75864 | slw_hc3 | 5_2_route | 6.9 | drt_violations best 63636 last 63636 rows 1 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v2__cl9f076a5c-647246 | slw_st_a_v2 | postcts_gate_FF | 4.4 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-124233 | slw_st_b_v1 | 5_1_grt | 6.8 | last meaningful line 0.3 h ago (2150/2193 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-2623449 | slw_st_b_v1 | hat_gate_before_FF | 5.7 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_l1__cla2a78701-4108710 | slw_su_l1 | 5_2_route | 6.9 | drt_violations best 131 last 131 rows 17 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_l1__clcc9d0155-2238445 | slw_su_l1 | postcts_gate_TT | 3.2 | last meaningful line -0.0 h ago (22122/22122 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-cbx_q10__cl94a12200_h-2849461 | cbx_q10 | 5_1_grt | 2.4 | repair_Remaining best 154197 last 154197 rows 40 | YOUNG: stage 0.7 h < 1 h |  |
| intel1 | dpkit-kv3_pv-3650440 | kv3_pv | 5_1_grt | 4.6 | last meaningful line 0.0 h ago (272/273 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel1 | dpkit-kv3_pve-1374605 | kv3_pve | 5_1_grt | 6.0 | last meaningful line 0.1 h ago (162/162 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel1 | dpkit-ot_s81sl_leaf__t32-789783 | ot_s81sl_leaf__t32 | pregrt_ff_hold | 3.9 | repair_TNS best 797676 last 797676 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| intel1 | dpkit-serdes__t15__cla2127225-3657377 | serdes__t15 | 5_1_grt | 4.6 | last meaningful line 0.7 h ago (283/1293 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel1 | dpkit-sle_fw_v1__cl9d029624-1144535 | sle_fw_v1 | 4_1_cts | 3.7 | last meaningful line 0.2 h ago (5807/5807 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| intel1 | dpkit-sle_hc0__cl05696ed1-1959611 | sle_hc0 | 5_1_grt | 6.9 | last meaningful line 0.5 h ago (154/154 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-2008799 | sle_hc2 | 5_1_grt | 6.9 | last meaningful line 0.3 h ago (156/156 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel1 | dpkit-sle_st_a_v1__cl67389ecd-2483051 | sle_st_a_v1 | postcts_gate_TT | 5.4 | last meaningful line 0.1 h ago (1104/1104 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel1 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-1519278 | sle_st_a_v1 | 5_2_route | 7.0 | last meaningful line 0.3 h ago (280/281 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel1 | dpkit-sle_stm_v1__cl27746664-2057341 | sle_stm_v1 | 5_1_grt | 6.9 | last meaningful line 0.1 h ago (1976/1989 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel1 | dpkit-sle_su_c-3202339 | sle_su_c | 3_5_place_dp | 2.2 | last meaningful line 0.0 h ago (81/81 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t22-2264347 | slice_station__t22 | 5_2_route | 5.5 | last meaningful line 0.2 h ago (277/278 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t24__cl66b71008-3773638 | slice_station__t24 | 5_2_route | 4.6 | drt_violations best 8907 last 8907 rows 1 | YOUNG: evidence 2.5 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t29__cl2e5c855a-2272947 | slice_station__t29 | 5_2_route | 5.5 | drt_violations best 16956 last 16956 rows 1 | YOUNG: evidence 2.9 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t52-3789341 | slice_station__t52 | 5_1_grt | 4.6 | last meaningful line 0.0 h ago (145/145 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t6__cl0755c26e-1693116 | slice_station__t6 | 5_2_route | 5.8 | drt_violations best 15051 last 15051 rows 1 | YOUNG: evidence 3.6 h < 7.5 h |  |
| intel1 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3340269 | slw_fe_v1 | 4_1_cts | 2.1 | last meaningful line 0.0 h ago (129/129 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel1 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-3893617 | slw_st_a_v1 | hat_gate_after_TT | 4.5 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-slw_st_a_v2__clf4365a62-3365325 | slw_st_a_v2 | postcts_gate_TT | 4.8 | last meaningful line 0.1 h ago (904/904 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | drt | 4.5 | last meaningful line 3.6 h ago (1421/1421 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| intel1 | eco2-base-3328384 | eco2-base | - | 1.2 |  | NO-DATA: no log found |  |
| intel1 | kvtls-cts-kv3_pve.place-3834703 | kvtls-cts-kv3_pve.place | 4_1_cts | 1.9 | last meaningful line 0.0 h ago (6626/6626 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel1 | kvtls-pc-new-2525418 | kvtls-pc-new | 3_5_place_dp | 2.7 | last meaningful line 0.1 h ago (150/150 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| intel2 | clkbay_proof_kv3_hroot_run2 | clkbay_proof_kv3_hroot_run2 | kv3_hroot_odb | 1.5 | last meaningful line 1.5 h ago (1/1 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel2 | dpkit-cbn_q01__clab6e67f2-3327436 | cbn_q01 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (78/78 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-cbn_q01__clab6e67f2-3446169 | cbn_q01 | tt_setup_repair | 3.7 | repair_TNS best 7733.67 last 7733.67 rows 96 | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v3-2074640 | kv3_hg_v3 | 3_3_place_gp | 0.9 | overflow best 0.2359 last 0.2359 rows 34 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-kv3_pv_v2n-4105874 | kv3_pv_v2n | tt_setup_repair | 4.3 | repair_TNS best 156828 last 156828 rows 17 | YOUNG: stage 0.3 h < 1 h |  |
| intel2 | dpkit-kv3_pv_v8-3662875 | kv3_pv_v8 | tt_setup_repair | 2.4 | repair_Viol best 671 last 671 rows 17 | YOUNG: stage 0.4 h < 1 h |  |
| intel2 | dpkit-serdes__t15__cla3d02796-1035513 | serdes__t15 | 5_1_grt | 3.4 | last meaningful line 0.0 h ago (168/168 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-sle_ctl__cla4f6f12f-2102334 | sle_ctl | 3_1_place_gp_skip_io | 0.8 | overflow best 0.8 last 0.8159 rows 19 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-sle_fw_v1__clf58b4dfb-2042900 | sle_fw_v1 | 4_1_cts | 4.0 | last meaningful line 0.2 h ago (9328/9328 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t28-2816230 | slice_station__t28 | 6_report | 4.5 | last meaningful line 0.0 h ago (150/150 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-slw_st_a_v1__clb036e152-2991832 | slw_st_a_v1 | postcts_gate_TT | 4.5 | last meaningful line 0.1 h ago (1044/1044 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-169048 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 6.2 | overflow best 0.3077 last 0.5095 rows 1571 | YOUNG: evidence 5.8 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-2240295 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_5_place_dp | 5.9 | last meaningful line 3.5 h ago (49/49 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-2633201 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_5_place_dp | 3.1 | last meaningful line 1.3 h ago (46/46 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t5-3090379 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 6.5 | last meaningful line 5.3 h ago (46/46 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-2254033 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 5.9 | last meaningful line 3.3 h ago (49/49 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc10 | dpkit-serdes__t13-212724 | serdes__t13 | 4_1_cts | 4.5 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-3270137 | col_h10_r1__t1 | 4_2_tapbal_grt | 4.3 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-col_h9_r2__t1__cl774acf45__pv11b6518d-2623037 | col_h9_r2__t1 | 5_1_grt | 4.7 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc2 | dpkit-serdes__t12-3391114 | serdes__t12 | 5_1_grt | 6.5 | last meaningful line 6.0 h ago (263/1297 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-cbf_q11-684063 | cbf_q11 | 5_2_route | 7.5 | drt_violations best 1695 last 1695 rows 16 | before-window best 101204, window best 1695 | PROGRESS: drt_violations improved 98.3 % in window |  |
| epyc7 | dpkit-serdes__t3-3302972 | serdes__t3 | 4_1_cts | 1.6 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-sle_fw_v2__cl69f5e854-361840 | sle_fw_v2 | pregrt_ff_hold | 4.6 | repair_Violations best 0 last 0 rows 17 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-serdes__t14-227016 | serdes__t14 | 5_1_grt | 4.2 | grt_overflow best 0 last 713 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| intel1 | dpkit-sle_stm_v1__cl27746664-2485754 | sle_stm_v1 | 5_1_grt | 5.4 | repair_TNS best 0 last 0 rows 16 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
