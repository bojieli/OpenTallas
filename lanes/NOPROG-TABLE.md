# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-01 07:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 3, 'GRT-LABEL': 15, 'YOUNG': 176, 'NO-DATA': 7, 'PROGRESS': 7}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc2 | dpkit-serdes__t12-3391114 | serdes__t12 | 5_1_grt | 7.5 | last meaningful line 7.0 h ago (263/1300 lines) | NO-PROGRESS: no new non-iteration log line for 7.0 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-1369854 | svc_hi_dsdv_svc_rs__t3_rs | 3_5_place_dp | 8.4 | last meaningful line 7.8 h ago (45/45 lines) | NO-PROGRESS: no new non-iteration log line for 7.8 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-169048 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 7.2 | overflow best 0.3077 last 0.5229 rows 1930 | before-window best 0.3077, window best 0.4852 | NO-PROGRESS: overflow best 0.4852 vs 0.3077 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-cbf_q01-3164917 | cbf_q01 | 5_1_grt | 3.4 | grt rounds 2 overflow 5:1753 -> 10:1526 | GRT-LABEL: DESIGN-FAIL: overflow 1526 at round 10 > 1000 |  |
| epyc13 | dpkit-hd_lep0N-2557604 | hd_lep0N | 5_1_grt | 5.8 | grt rounds 1 overflow 5:38452 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc13 | dpkit-hd_lep0N-701141 | hd_lep0N | 5_1_grt | 7.2 | grt rounds 1 overflow 5:51999 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc2 | dpkit-cbn_q01__cld9ff4c40-978174 | cbn_q01 | 5_1_grt | 6.0 | grt rounds 2 overflow 5:1235 -> 10:1138 | GRT-LABEL: DESIGN-FAIL: overflow 1138 at round 10 > 1000 |  |
| epyc2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2751217 | slw_fe_v1 | 5_1_grt | 8.0 | grt rounds 2 overflow 5:76558 -> 10:46801 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc7 | dpkit-cbf_q00__cl1b5a6458-4009098 | cbf_q00 | 5_1_grt | 7.1 | grt rounds 2 overflow 5:19155 -> 10:1237 | GRT-LABEL: DESIGN-FAIL: overflow 1237 at round 10 > 1000 |  |
| epyc7 | dpkit-cbf_q11-492500 | cbf_q11 | 5_1_grt | 6.8 | grt rounds 2 overflow 5:10912 -> 10:3118 | GRT-LABEL: DESIGN-FAIL: overflow 3118 at round 10 > 1000 |  |
| epyc7 | dpkit-serdes__t12-2022557 | serdes__t12 | 5_1_grt | 3.4 | grt rounds 4 overflow 5:5254 -> 10:3329 -> 15:1738 -> 20:1386 | GRT-LABEL: DESIGN-FAIL: overflow 3329 at round 10 > 1000 |  |
| epyc7 | dpkit-serdes__t13-2563980 | serdes__t13 | 5_1_grt | 3.1 | grt rounds 2 overflow 5:28464 -> 10:23057 | GRT-LABEL: DESIGN-FAIL: overflow 23057 at round 10 > 1000 |  |
| epyc7 | dpkit-serdes__t14-2622961 | serdes__t14 | 5_1_grt | 3.1 | grt rounds 2 overflow 5:13904 -> 10:6479 | GRT-LABEL: DESIGN-FAIL: overflow 6479 at round 10 > 1000 |  |
| epyc7 | dpkit-serdes__t1__clb45db5be-2332171 | serdes__t1 | 5_1_grt | 3.2 | grt rounds 2 overflow 5:12559 -> 10:5891 | GRT-LABEL: DESIGN-FAIL: overflow 5891 at round 10 > 1000 |  |
| epyc7 | dpkit-serdes__t2-2020346 | serdes__t2 | 5_1_grt | 3.4 | grt rounds 4 overflow 5:5165 -> 10:2875 -> 15:2017 -> 20:1879 | GRT-LABEL: DESIGN-FAIL: overflow 2875 at round 10 > 1000 |  |
| epyc9 | dpkit-cbn_q11__cl5cc92dfe-1662867 | cbn_q11 | 5_1_grt | 7.2 | grt rounds 2 overflow 5:3980 -> 10:1418 | GRT-LABEL: DESIGN-FAIL: overflow 1418 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hg_v1p3__r838481cd7-3131396 | kv3_hg_v1p3__r838481cd7 | 5_1_grt | 6.5 | grt rounds 2 overflow 5:71256 -> 10:50100 | GRT-LABEL: DESIGN-FAIL: overflow 50100 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_pv_v8e-3464342 | kv3_pv_v8e | 5_1_grt | 6.3 | grt rounds 2 overflow 5:93348 -> 10:62945 | GRT-LABEL: DESIGN-FAIL: overflow 62945 at round 10 > 1000 |  |
| epyc10 | dpkit-cbf_q01_s2-1831865 | cbf_q01_s2 | hat_gate_before_FF | 4.3 | last meaningful line 0.0 h ago (54/54 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-cbf_q01_s2-916898 | cbf_q01_s2 | 5_1_grt | 2.0 | last meaningful line 0.0 h ago (177/177 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q01__cldd6ea846-749974 | cbn_q01 | 5_1_grt | 5.2 | last meaningful line 0.0 h ago (1975/1979 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q11__cl49ae4555-3097030 | cbn_q11 | hat_gate_before_FF | 3.4 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2700257 | col_h9_r1__t1 | pregrt_ff_hold | 3.7 | repair_TNS best 169314 last 169314 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t16-1244302 | ot_s81sl_leaf__t16 | tt_setup_repair | 1.8 | repair_TNS best 211.303 last 211.303 rows 254 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-405166 | ot_s81sl_leaf__t24 | postcts_gate_TT | 5.4 | last meaningful line -0.0 h ago (7348/7348 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t39-790333 | ot_s81sl_leaf__t39 | tt_setup_repair | 2.1 | repair_Violations best 1535 last 1559 rows 132 | YOUNG: stage 0.7 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t44__clf4ea6d4b-1241315 | ot_s81sl_leaf__t44 | pregrt_ff_hold | 1.8 | repair_TNS best 39972.6 last 39972.6 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t52-1841373 | ot_s81sl_leaf__t52 | 4_1_cts | 1.3 | repair_Viol best 4886 last 4886 rows 550 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-3104691 | sle_hc0 | 4_1_cts | 3.4 | last meaningful line 0.0 h ago (6169/6169 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc10 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-127165 | sle_hc2 | 5_1_grt | 5.6 | last meaningful line 0.1 h ago (1037/1052 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t27-489354 | slice_station__t27 | 5_2_route | 5.4 | drt_violations best 22411 last 22411 rows 1 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t51-353325 | slice_station__t51 | postcts_gate_TT | 5.4 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | drdfull_full5_qc_7b32_drt | drdfull_full5_qc_7b32_drt | drt | 4.2 | last meaningful line 3.8 h ago (1436/1436 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc10 | drdfull_full5_s81_c085_drt | drdfull_full5_s81_c085_drt | drt | 5.4 | last meaningful line 5.0 h ago (1514/1514 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc10 | eco2-base-3581450 | eco2-base | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-2952087-24398 | 2952087 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc10 | otc-3109241-16368 | 3109241 | gen_lint_yosys | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-3402963-21175 | 3402963 | gen_lint_yosys | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-3433513-4784 | 3433513 | gen_lint_yosys | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-3506350-28981 | 3506350 | gen_lint_yosys | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | die-integ-s81v2-kit | die-integ-s81v2-kit | kit | 0.6 | last meaningful line 0.0 h ago (10311/10311 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-cbn_q00__cld7bf7197-1901755 | cbn_q00 | 5_1_grt | 6.3 | repair_TNS best 85545.7 last 85545.7 rows 8 | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-3270137 | col_h10_r1__t1 | pregrt_ff_hold | 5.3 | repair_TNS best 32412.2 last 32412.2 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-2619287 | col_h10_r2__t1 | 5_2_route | 5.8 | last meaningful line 0.1 h ago (1285/1286 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3390276 | col_h10_r2__t1 | 5_2_route | 5.3 | last meaningful line 0.0 h ago (1276/1277 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2691948 | col_h9_r1__t1 | pregrt_ff_hold | 5.7 | repair_TNS best 16016.7 last 16016.7 rows 1 | YOUNG: evidence 2.2 h < 2.5 h |  |
| epyc13 | dpkit-col_h9_r2__t1__cl774acf45__pv11b6518d-2623037 | col_h9_r2__t1 | 5_2_route | 5.7 | last meaningful line 0.1 h ago (1275/1275 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-coll_core-594799 | coll_core | 3_3_place_gp | 0.9 | overflow best 0.0983 last 0.0983 rows 46 | YOUNG: stage 0.5 h < 1 h |  |
| epyc13 | dpkit-kv3_hub_Eo-3863515 | kv3_hub_Eo | 3_4_place_resized | 1.5 | last meaningful line 0.2 h ago (339/339 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hub_Wo-3877505 | kv3_hub_Wo | 3_4_place_resized | 1.5 | last meaningful line 0.0 h ago (47/47 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v3e-1118560 | kv3_pv_v3e | 4_1_cts | 3.5 | last meaningful line 0.0 h ago (12633/12633 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v4ne-1118323 | kv3_pv_v4ne | tt_setup_repair | 3.5 | repair_TNS best 22481.3 last 22481.3 rows 16 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-kv3_pv_v8e-1927664 | kv3_pv_v8e | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (70/70 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pve-1931867 | kv3_pve | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (62/62 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t3-1028574 | ot_s81sl_kv_leaf__t3 | 3_5_place_dp | 0.7 | last meaningful line 0.0 h ago (12/12 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t13-1049635 | ot_s81sl_leaf__t13 | 3_3_place_gp | 0.7 | last meaningful line 0.3 h ago (364/364 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t2-742523 | ot_s81sl_leaf__t2 | 3_3_place_gp | 0.8 | overflow best 0.249 last 0.249 rows 40 | YOUNG: stage 0.5 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t29-1617150 | ot_s81sl_leaf__t29 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (200/200 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t3-734676 | ot_s81sl_leaf__t3 | 3_4_place_resized | 0.8 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t36-835486 | ot_s81sl_leaf__t36 | 3_5_place_dp | 0.8 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t41-612495 | ot_s81sl_leaf__t41 | 3_4_place_resized | 0.9 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t44__clf6cf8492-625573 | ot_s81sl_leaf__t44 | 3_4_place_resized | 0.9 | last meaningful line 0.0 h ago (251/251 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t45-923808 | ot_s81sl_leaf__t45 | 3_3_place_gp | 0.7 | last meaningful line 0.3 h ago (99/99 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t47-1253747 | ot_s81sl_leaf__t47 | 3_3_place_gp | 0.6 | overflow best 0.5728 last 0.5728 rows 6 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t54__cl706d9749-1584047 | ot_s81sl_leaf__t54 | 3_3_place_gp | 0.4 | last meaningful line 0.1 h ago (134/134 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t6-1253532 | ot_s81sl_leaf__t6 | 3_3_place_gp | 0.6 | overflow best 0.6412 last 0.6412 rows 4 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t69-1722192 | ot_s81sl_leaf__t69 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (200/200 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t70-1348058 | ot_s81sl_leaf__t70 | 3_3_place_gp | 0.5 | last meaningful line 0.1 h ago (422/422 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t49-1843105 | slice_station__t49 | 5_2_route | 6.4 | drt_violations best 2204 last 2204 rows 2 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc13 | dpkit-slw_hc2__cla3497502__cldc737267-1842799 | slw_hc2 | 5_1_grt | 6.4 | last meaningful line 0.1 h ago (155/155 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_c__cl19bb38ef-3507913 | slw_su_c | 4_1_cts | 1.7 | last meaningful line 0.1 h ago (8784/8784 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_l1__cla2a78701-985414 | slw_su_l1 | 5_2_route | 3.7 | last meaningful line 0.2 h ago (279/280 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-tt_ctlm-2601549 | tt_ctlm | postcts_gate_TT | 5.8 | last meaningful line 0.0 h ago (1281/1281 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-2220497-9995 | 2220497 | core_sta_cland_w1574_e_s26 | 0.0 |  | NO-DATA: empty log |  |
| epyc13 | so_940044_ff_22184 | so_940044_ff_22184 | merged_gds_drc | 0.7 |  | NO-DATA: empty log |  |
| epyc13 | so_940044_tt_22184 | so_940044_tt_22184 | merged_gds_drc | 0.7 |  | NO-DATA: empty log |  |
| epyc2 | dpkit-coll_core-40999 | coll_core | pregrt_ff_hold | 2.9 | last meaningful line 0.0 h ago (90/90 lines) | YOUNG: evidence 0.1 h < 2.5 h |  |
| epyc2 | dpkit-kv3_hgi_v2__cle0015330-3132492 | kv3_hgi_v2 | synth_odb_v | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v4-1135541 | kv3_pv_v4 | 5_1_grt | 5.8 | last meaningful line 0.1 h ago (167/167 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-1644111 | sle_hc0 | 4_1_cts | 1.4 | last meaningful line 0.0 h ago (5787/5787 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc2 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-2832805 | sle_hc0 | postcts_gate_FF | 7.9 | last meaningful line -0.0 h ago (22563/22563 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc2 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-2837785 | sle_hc0 | 5_2_route | 7.9 | last meaningful line 0.1 h ago (291/292 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t38-903161 | slice_station__t38 | 6_report | 6.1 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t40__clc8fb2c8c-1153396 | slice_station__t40 | abstract_exact | 5.8 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t42__clcf44e680-907383 | slice_station__t42 | abstract_exact | 6.1 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-slw_fw_v3-2843977 | slw_fw_v3 | postcts_gate_TT | 7.9 | last meaningful line 0.0 h ago (1854/1854 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | drdfull_v2_drt_m4m7_drt | drdfull_v2_drt_m4m7_drt | drt | 0.2 | last meaningful line 0.1 h ago (232/232 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q00_s2-2059161 | cbf_q00_s2 | 5_1_grt | 6.0 | last meaningful line 1.2 h ago (269/1278 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q11-1711816 | cbf_q11 | postcts_gate_TT | 3.6 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-cbx_q10__cl89936551-2078274 | cbx_q10 | 5_2_route | 6.0 | drt_violations best 41562 last 41562 rows 1 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v12e-319579 | kv3_pv_v12e | 4_1_cts | 4.6 | last meaningful line 0.2 h ago (13573/13573 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v4e-2393748 | kv3_pv_v4e | 4_1_cts | 3.2 | last meaningful line 0.2 h ago (7770/7770 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v8e-3165056 | kv3_pv_v8e | tt_setup_repair_grt | 7.5 | repair_Violations best 10083 last 10083 rows 15 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t4-2616358 | ot_s81sl_kv_leaf__t4 | 3_3_place_gp | 0.3 | last meaningful line 0.0 h ago (156/156 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t15-2528023 | ot_s81sl_leaf__t15 | 3_3_place_gp | 0.4 | overflow best 0.6245 last 0.6245 rows 22 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t21-2447342 | ot_s81sl_leaf__t21 | 3_3_place_gp | 0.4 | overflow best 0.5272 last 0.5272 rows 28 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-3077994 | ot_s81sl_leaf__t24 | 2_1_floorplan | 0.1 | last meaningful line 0.0 h ago (103/103 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t40__cl86ea32b3__sid5S-3160899 | ot_s81sl_leaf__t40 | 1_2_yosys | 0.0 | last meaningful line -0.0 h ago (248/248 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t51-1873123 | ot_s81sl_leaf__t51 | 3_4_place_resized | 0.8 | last meaningful line 0.0 h ago (219/219 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t60-2411423 | ot_s81sl_leaf__t60 | 3_3_place_gp | 0.5 | overflow best 0.5554 last 0.5554 rows 11 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t7-2668228 | ot_s81sl_leaf__t7 | 3_3_place_gp | 0.3 | last meaningful line 0.0 h ago (68/68 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t73-2747002 | ot_s81sl_leaf__t73 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.8585 last 0.8585 rows 22 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t9-1950009 | ot_s81sl_leaf__t9 | 3_3_place_gp | 0.8 | overflow best 0.2499 last 0.2499 rows 41 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-serdes__t15__cla3d02796-2716175 | serdes__t15 | 5_1_grt | 3.0 | last meaningful line 0.0 h ago (161/161 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t1__clfe1f0815-2810353 | serdes__t1 | 5_1_grt | 3.0 | last meaningful line 0.5 h ago (282/1292 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t4-2810476 | serdes__t4 | 5_1_grt | 3.0 | last meaningful line 0.5 h ago (282/1292 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-sle_hc0__cl05696ed1-1684369 | sle_hc0 | 5_1_grt | 6.2 | last meaningful line 0.2 h ago (155/155 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v1__cl989804f6__cl18eece69-2452614 | sle_st_a_v1 | 5_2_route | 5.8 | drt_violations best 72888 last 72888 rows 1 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-2520160 | sle_st_a_v2 | 5_2_route | 5.7 | drt_violations best 15408 last 15408 rows 2 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-2427434 | sle_st_a_v2 | 5_2_route | 5.8 | drt_violations best 260 last 260 rows 9 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | dpkit-sle_su_l1__cl5ea486db-2050807 | sle_su_l1 | 5_2_route | 6.0 | drt_violations best 29306 last 29306 rows 2 | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t43-1744266 | slice_station__t43 | 5_2_route | 6.2 | last meaningful line 0.2 h ago (291/292 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-1713830 | slw_st_a_v1 | 5_2_route | 6.2 | drt_violations best 73253 last 73253 rows 1 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | dpkit-slw_su_l1__cla2a78701-3872349 | slw_su_l1 | 5_1_grt | 7.2 | last meaningful line 0.0 h ago (2179/2185 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc8 | clkbay_chk_kv_orig | clkbay_chk_kv_orig | kv_orig | 0.4 | last meaningful line 0.3 h ago (126/126 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl89936551_h-2049729 | cbx_q10 | 5_1_grt | 5.7 | repair_TNS best 562454 last 562454 rows 14 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-138317 | col_h10_r0_p1__t1 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (8054/8054 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-iqf__t1-3271514 | iqf__t1 | 5_2_route | 5.2 | last meaningful line 0.1 h ago (280/281 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v4e-2835659 | kv3_pv_v4e | 4_1_cts | 1.5 | last meaningful line 0.0 h ago (7359/7359 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v7-4054946 | kv3_pv_v7 | 3_3_place_gp | 0.9 | overflow best 0.0985 last 0.0985 rows 45 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-seqhost__t1-566811 | seqhost__t1 | 5_1_grt | 4.6 | last meaningful line 0.1 h ago (2897/2922 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t2-77681 | serdes__t2 | 3_1_place_gp_skip_io | 0.8 | overflow best 0.9347 last 0.9347 rows 22 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-sle_st_a_v1__cl67389ecd-3469483 | sle_st_a_v1 | 5_2_route | 7.9 | last meaningful line 0.2 h ago (292/293 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-1391503 | sle_st_a_v1 | postcts_gate_FF | 6.0 | last meaningful line 0.0 h ago (1027/1027 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t25-326372 | slice_station__t25 | 5_2_route | 6.4 | last meaningful line 0.2 h ago (283/284 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl92142dac-749738 | slw_su_c | 3_3_place_gp | 0.5 | last meaningful line 0.0 h ago (238/238 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t1-3353891 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 7.9 | last meaningful line 5.8 h ago (48/48 lines) | YOUNG: evidence 6.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-3814221 | svc_hi_dsdv_svc_rs__t6_rs | 3_5_place_dp | 6.6 | last meaningful line 5.5 h ago (46/46 lines) | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t2-2922428 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 5.3 | overflow best 0.2982 last 0.4841 rows 151 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t3-2717511 | svc_lo_dsdv_svc_rs__t3 | 3_3_place_gp | 5.4 | overflow best 0.295 last 0.4982 rows 132 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t4-1894584 | svc_lo_dsdv_svc_rs__t4 | 3_3_place_gp | 5.7 | overflow best 0.2954 last 0.3193 rows 181 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t5-3037784 | svc_lo_dsdv_svc_rs__t5 | 3_3_place_gp | 5.3 | overflow best 0.2982 last 0.3002 rows 156 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t6-1879688 | svc_lo_dsdv_svc_rs__t6 | 3_3_place_gp | 5.7 | overflow best 0.2998 last 0.4383 rows 184 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2946030 | svc_lo_dsdv_svc_rs_w__t1 | 3_3_place_gp | 5.3 | overflow best 0.2995 last 0.5845 rows 199 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc8 | otc-1487373-2446 | 1487373 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-hd_mesh-3676839 | hd_mesh | 5_2_route | 8.1 | last meaningful line 0.0 h ago (141/141 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1__r88f4bfb40-1441899 | kv3_hg_v1__r88f4bfb40 | 3_5_place_dp | 1.3 | last meaningful line 0.1 h ago (56/56 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p4-1140605 | kv3_hg_v1p4 | 3_5_place_dp | 1.5 | last meaningful line 0.0 h ago (146/146 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v1__cl42bc8b12-2374434 | kv3_hgi_v1 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (4329/4329 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v2__cl2862d491-2558076 | kv3_hgi_v2 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (4136/4136 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v7-1252318 | kv3_hgi_v7 | 3_5_place_dp | 1.4 | last meaningful line 0.1 h ago (132/132 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_C-1659075 | kv3_hub_C | 3_3_place_gp | 7.2 | overflow best 0.0966 last 0.0999 rows 90 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v2-1975976 | kv3_pv_v2 | tt_setup_repair | 4.4 | repair_TNS best 263912 last 263912 rows 369 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3-1630832 | kv3_pv_v3 | tt_setup_repair | 4.7 | repair_TNS best 2825.15 last 2825.15 rows 824 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v6e-76847 | kv3_pv_v6e | tt_setup_repair | 2.1 | repair_Viol best 781 last 781 rows 2 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-native59-1032838 | native59 | 5_1_grt | 5.2 | last meaningful line 0.3 h ago (1933/1939 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-sle_fw_v2__cl69f5e854-361840 | sle_fw_v2 | 5_1_grt | 5.6 | repair_Remaining best 176950 last 176950 rows 263 | YOUNG: stage 1.0 h < 1 h |  |
| epyc9 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-3275677 | sle_hc0 | 5_1_grt | 6.5 | last meaningful line 0.0 h ago (155/155 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-98755 | sle_hc2 | 5_1_grt | 5.8 | last meaningful line 0.0 h ago (1046/1046 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-sle_sc_v1__cl115da35f-3391247 | sle_sc_v1 | postcts_gate_TT | 6.4 | last meaningful line 0.0 h ago (2191/2191 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-sle_st_a_v2__pv4242de79-569615 | sle_st_a_v2 | 5_2_route | 5.5 | drt_violations best 69538 last 69538 rows 1 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | dpkit-slice_station__t37-3303931 | slice_station__t37 | 5_2_route | 6.4 | last meaningful line 0.2 h ago (289/290 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-slice_station__t50__cl39451317-2145825 | slice_station__t50 | 5_2_route | 7.0 | drt_violations best 23885 last 23885 rows 1 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc9 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2543606 | slw_fe_v1 | pregrt_ff_hold | 6.8 | repair_Violations best 48 last 48 rows 114 | YOUNG: evidence 1.2 h < 2.5 h |  |
| epyc9 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-345438 | slw_fw_v1 | 5_1_grt | 5.6 | last meaningful line 0.6 h ago (306/1962 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-slw_hc2__cla3497502__cl16607c7a-1343313 | slw_hc2 | 3_3_place_gp | 1.3 | overflow best 0.2799 last 0.7767 rows 288 | YOUNG: stage 0.8 h < 1 h |  |
| epyc9 | dpkit-slw_hc3__clccfc3e6b__pvcca9ff41-1682827 | slw_hc3 | 5_2_route | 7.2 | drt_violations best 63636 last 63636 rows 1 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v2__cl9f076a5c-647246 | slw_st_a_v2 | postcts_gate_FF | 5.4 | last meaningful line 0.2 h ago (39934/39934 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-124233 | slw_st_b_v1 | postcts_gate_TT | 7.8 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-2623449 | slw_st_b_v1 | 5_1_grt | 6.7 | last meaningful line 0.2 h ago (1299/2071 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_l1__cla2a78701-4108710 | slw_su_l1 | 5_2_route | 7.9 | drt_violations best 38 last 50 rows 43 | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_l1__clcc9d0155-2238445 | slw_su_l1 | 5_2_route | 4.2 | last meaningful line 0.1 h ago (277/278 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | pvrelaycensus-kv3_pv_v5-2927456 | pvrelaycensus-kv3_pv_v5 | - | 0.0 |  | NO-DATA: no log found |  |
| intel1 | dpkit-cbx_q10__cl94a12200_h-2849461 | cbx_q10 | 5_1_grt | 3.4 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv-3650440 | kv3_pv | 5_1_grt | 5.6 | last meaningful line 1.0 h ago (272/1280 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| intel1 | dpkit-kv3_pve-1374605 | kv3_pve | 5_1_grt | 7.0 | last meaningful line 0.5 h ago (274/1279 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel1 | dpkit-ot_s81sl_leaf__t32-789783 | ot_s81sl_leaf__t32 | 5_1_grt | 4.9 | last meaningful line 0.0 h ago (169/169 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-sle_fw_v1__cl9d029624-1144535 | sle_fw_v1 | 4_1_cts | 4.7 | last meaningful line 0.0 h ago (5920/5920 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| intel1 | dpkit-sle_hc0__cl05696ed1-1959611 | sle_hc0 | 5_1_grt | 7.9 | last meaningful line 0.1 h ago (2071/2093 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-2008799 | sle_hc2 | 5_1_grt | 7.9 | last meaningful line 0.1 h ago (1038/1044 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel1 | dpkit-sle_st_a_v1__cl67389ecd-2483051 | sle_st_a_v1 | postcts_gate_FF | 6.4 | last meaningful line 0.1 h ago (1096/1096 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel1 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-1519278 | sle_st_a_v1 | 5_2_route | 8.0 | last meaningful line 0.2 h ago (290/291 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| intel1 | dpkit-sle_stm_v1__cl27746664-2057341 | sle_stm_v1 | postcts_gate_TT | 7.9 | last meaningful line 0.1 h ago (43/43 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-sle_stm_v1__cl27746664-2485754 | sle_stm_v1 | hat_gate_before_TT | 6.4 | last meaningful line 0.1 h ago (43/43 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-sle_su_c-4004536 | sle_su_c | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (111/111 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t22-2264347 | slice_station__t22 | 5_2_route | 6.5 | drt_violations best 22181 last 22181 rows 1 | YOUNG: evidence 3.3 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t24__cl66b71008-3773638 | slice_station__t24 | 5_2_route | 5.6 | drt_violations best 1294 last 1294 rows 2 | YOUNG: evidence 3.5 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t29__cl2e5c855a-2272947 | slice_station__t29 | 5_2_route | 6.5 | drt_violations best 16956 last 16956 rows 1 | YOUNG: evidence 3.9 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t52-3789341 | slice_station__t52 | hat_gate_after_FF | 5.6 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t6__cl0755c26e-1693116 | slice_station__t6 | 5_2_route | 6.8 | drt_violations best 1619 last 1619 rows 2 | YOUNG: evidence 4.5 h < 7.5 h |  |
| intel1 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3340269 | slw_fe_v1 | 4_1_cts | 3.1 | last meaningful line 0.2 h ago (8586/8586 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| intel1 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-3893617 | slw_st_a_v1 | postcts_gate_TT | 5.5 | last meaningful line 0.1 h ago (1027/1027 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel1 | dpkit-slw_st_a_v2__clf4365a62-3365325 | slw_st_a_v2 | postcts_gate_FF | 5.8 | last meaningful line -0.0 h ago (11052/11052 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | drt | 5.5 | last meaningful line 4.6 h ago (1421/1421 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| intel1 | kvtls-cts-kv3_pve.place-3834703 | kvtls-cts-kv3_pve.place | 4_1_cts | 2.9 | last meaningful line 0.5 h ago (6868/6868 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| intel2 | dpkit-cbn_q01__clab6e67f2-3327436 | cbn_q01 | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (8772/8772 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | dpkit-cbn_q01__clab6e67f2-3446169 | cbn_q01 | pregrt_ff_hold | 4.7 | repair_TNS best 136788 last 136788 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| intel2 | dpkit-kv3_hgi-597982 | kv3_hgi | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (486/486 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_hgi_v1__cl141fc26e-685746 | kv3_hgi_v1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (3542/3542 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_hgi_v5-320188 | kv3_hgi_v5 | 4_1_cts | 0.3 | last meaningful line 0.1 h ago (5797/5797 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-kv3_hgi_v8-693418 | kv3_hgi_v8 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (171/171 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v2n-4105874 | kv3_pv_v2n | tt_setup_repair | 5.3 | repair_TNS best 34856.9 last 34856.9 rows 239 | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v6ne-2580796 | kv3_pv_v6ne | pregrt_ff_hold | 4.1 | repair_TNS best 54630.1 last 54630.1 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| intel2 | dpkit-kv3_pv_v8-3662875 | kv3_pv_v8 | pregrt_ff_hold | 3.4 | repair_Violations best 75 last 89 rows 22 | YOUNG: stage 0.6 h < 1 h |  |
| intel2 | dpkit-sle_ctl__cla4f6f12f-2102334 | sle_ctl | 3_4_place_resized | 1.8 | last meaningful line 0.1 h ago (441/441 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-sle_fw_v1__clf58b4dfb-2042900 | sle_fw_v1 | tt_setup_repair | 5.0 | repair_TNS best 42999.9 last 42999.9 rows 45 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-345626 | sle_st_b_v1 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (81/81 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-slw_st_a_v1__clb036e152-2991832 | slw_st_a_v1 | 5_2_route | 5.5 | last meaningful line 0.0 h ago (268/268 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-2240295 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_5_place_dp | 6.9 | last meaningful line 4.5 h ago (49/49 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-2633201 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_5_place_dp | 4.1 | last meaningful line 2.3 h ago (46/46 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-2254033 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 6.9 | last meaningful line 4.3 h ago (49/49 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v2ne-2539065 | kv3_pv_v2ne | tt_setup_repair | 3.7 | repair_TNS best 0 last 0 rows 383 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc10 | dpkit-serdes__t13-212724 | serdes__t13 | 4_1_cts | 5.5 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-374123 | slw_fe_v2 | 5_1_grt | 5.4 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc7 | dpkit-cbf_q11-684063 | cbf_q11 | 5_2_route | 8.5 | drt_violations best 1298 last 9868 rows 18 | before-window best 101204, window best 1298 | PROGRESS: drt_violations improved 98.7 % in window |  |
| epyc7 | dpkit-serdes__t3-3302972 | serdes__t3 | pregrt_ff_hold | 2.6 | repair_Violations best 0 last 0 rows 11 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-2528883 | col_h9_r0_p4__t1 | 4_2_tapbal_grt | 1.6 | repair_Violations best 0 last 0 rows 8 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-slw_hc3__clccfc3e6b__pvcca9ff41-75864 | slw_hc3 | 5_2_route | 7.9 | drt_violations best 0 last 0 rows 7 | PROGRESS: drt_violations reached 0 |  |
