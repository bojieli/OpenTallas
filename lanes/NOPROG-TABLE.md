# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-01 07:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 5, 'GRT-LABEL': 21, 'YOUNG': 181, 'NO-DATA': 20, 'PROGRESS': 3}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc2 | dpkit-serdes__t12-3391114 | serdes__t12 | 5_1_grt | 8.0 | last meaningful line 7.5 h ago (263/1301 lines) | NO-PROGRESS: no new non-iteration log line for 7.5 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t1-3353891 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 8.4 | last meaningful line 6.3 h ago (48/48 lines) | NO-PROGRESS: no new non-iteration log line for 6.3 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-1369854 | svc_hi_dsdv_svc_rs__t3_rs | 3_5_place_dp | 8.9 | last meaningful line 8.3 h ago (45/45 lines) | NO-PROGRESS: no new non-iteration log line for 8.3 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-3814221 | svc_hi_dsdv_svc_rs__t6_rs | 3_5_place_dp | 7.1 | last meaningful line 6.0 h ago (46/46 lines) | NO-PROGRESS: no new non-iteration log line for 6.0 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-169048 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 7.7 | overflow best 0.3077 last 0.5131 rows 2054 | before-window best 0.3077, window best 0.4852 | NO-PROGRESS: overflow best 0.4852 vs 0.3077 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-cbf_q01-3164917 | cbf_q01 | 5_1_grt | 3.9 | grt rounds 2 overflow 5:1619 -> 10:1451 | GRT-LABEL: DESIGN-FAIL: overflow 1451 at round 10 > 1000 |  |
| epyc10 | dpkit-cbf_q01_s2-1831865 | cbf_q01_s2 | 5_1_grt | 4.8 | grt rounds 2 overflow 5:30239 -> 10:1927 | GRT-LABEL: DESIGN-FAIL: overflow 1927 at round 10 > 1000 |  |
| epyc10 | dpkit-cbf_q01_s2-916898 | cbf_q01_s2 | 5_1_grt | 2.5 | grt rounds 2 overflow 5:35027 -> 10:2171 | GRT-LABEL: DESIGN-FAIL: overflow 2171 at round 10 > 1000 |  |
| epyc10 | dpkit-cbn_q11__cl49ae4555-3097030 | cbn_q11 | 5_1_grt | 3.9 | grt rounds 2 overflow 5:13635 -> 10:9974 | GRT-LABEL: DESIGN-FAIL: overflow 9974 at round 10 > 1000 |  |
| epyc13 | dpkit-hd_lep0N-2557604 | hd_lep0N | 5_1_grt | 6.3 | grt rounds 1 overflow 5:38452 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc13 | dpkit-hd_lep0N-701141 | hd_lep0N | 5_1_grt | 7.7 | grt rounds 2 overflow 5:51999 -> 10:48734 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc2 | dpkit-cbn_q01__cld9ff4c40-978174 | cbn_q01 | 5_1_grt | 6.5 | grt rounds 2 overflow 5:1235 -> 10:1138 | GRT-LABEL: DESIGN-FAIL: overflow 1138 at round 10 > 1000 |  |
| epyc2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2751217 | slw_fe_v1 | 5_1_grt | 8.5 | grt rounds 2 overflow 5:76558 -> 10:46801 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc7 | dpkit-cbf_q00__cl1b5a6458-4009098 | cbf_q00 | 5_1_grt | 7.6 | grt rounds 2 overflow 5:19155 -> 10:1237 | GRT-LABEL: DESIGN-FAIL: overflow 1237 at round 10 > 1000 |  |
| epyc7 | dpkit-cbf_q00_s2-2059161 | cbf_q00_s2 | 5_1_grt | 6.5 | grt rounds 2 overflow 5:92429 -> 10:38922 | GRT-LABEL: DESIGN-FAIL: overflow 38922 at round 10 > 1000 |  |
| epyc7 | dpkit-cbf_q11-492500 | cbf_q11 | 5_1_grt | 7.3 | grt rounds 2 overflow 5:10912 -> 10:3118 | GRT-LABEL: DESIGN-FAIL: overflow 3118 at round 10 > 1000 |  |
| epyc7 | dpkit-serdes__t12-2022557 | serdes__t12 | 5_1_grt | 3.9 | grt rounds 4 overflow 5:5254 -> 10:3329 -> 15:1738 -> 20:1386 | GRT-LABEL: DESIGN-FAIL: overflow 3329 at round 10 > 1000 |  |
| epyc7 | dpkit-serdes__t13-2563980 | serdes__t13 | 5_1_grt | 3.6 | grt rounds 3 overflow 5:28464 -> 10:23057 -> 15:18392 | GRT-LABEL: DESIGN-FAIL: overflow 23057 at round 10 > 1000 |  |
| epyc7 | dpkit-serdes__t14-2622961 | serdes__t14 | 5_1_grt | 3.6 | grt rounds 3 overflow 5:13904 -> 10:6479 -> 15:3356 | GRT-LABEL: DESIGN-FAIL: overflow 6479 at round 10 > 1000 |  |
| epyc7 | dpkit-serdes__t1__clb45db5be-2332171 | serdes__t1 | 5_1_grt | 3.7 | grt rounds 3 overflow 5:12559 -> 10:5891 -> 15:2703 | GRT-LABEL: DESIGN-FAIL: overflow 5891 at round 10 > 1000 |  |
| epyc7 | dpkit-serdes__t1__clfe1f0815-2810353 | serdes__t1 | 5_1_grt | 3.5 | grt rounds 2 overflow 5:7560 -> 10:3731 | GRT-LABEL: DESIGN-FAIL: overflow 3731 at round 10 > 1000 |  |
| epyc7 | dpkit-serdes__t2-2020346 | serdes__t2 | 5_1_grt | 3.9 | grt rounds 5 overflow 5:5165 -> 10:2875 -> 15:2017 -> 20:1879 -> 25:676 | GRT-LABEL: DESIGN-FAIL: overflow 2875 at round 10 > 1000 |  |
| epyc7 | dpkit-serdes__t4-2810476 | serdes__t4 | 5_1_grt | 3.5 | grt rounds 2 overflow 5:23660 -> 10:9011 | GRT-LABEL: DESIGN-FAIL: overflow 9011 at round 10 > 1000 |  |
| epyc9 | dpkit-cbn_q11__cl5cc92dfe-1662867 | cbn_q11 | 5_1_grt | 7.7 | grt rounds 2 overflow 5:3980 -> 10:1418 | GRT-LABEL: DESIGN-FAIL: overflow 1418 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hg_v1p3__r838481cd7-3131396 | kv3_hg_v1p3__r838481cd7 | 5_1_grt | 7.0 | grt rounds 2 overflow 5:71256 -> 10:50100 | GRT-LABEL: DESIGN-FAIL: overflow 50100 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_pv_v8e-3464342 | kv3_pv_v8e | 5_1_grt | 6.8 | grt rounds 2 overflow 5:93348 -> 10:62945 | GRT-LABEL: DESIGN-FAIL: overflow 62945 at round 10 > 1000 |  |
| epyc10 | dpkit-cbn_q01__cldd6ea846-749974 | cbn_q01 | 5_1_grt | 5.7 | last meaningful line 0.1 h ago (1985/2029 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2700257 | col_h9_r1__t1 | pregrt_ff_hold | 4.2 | repair_TNS best 169314 last 169314 rows 1 | YOUNG: stage 1.0 h < 1 h |  |
| epyc10 | dpkit-kv3_pv_v2ne-2539065 | kv3_pv_v2ne | tt_setup_repair | 4.2 | repair_Viol best 2036 last 2036 rows 5 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t16-1244302 | ot_s81sl_leaf__t16 | pregrt_ff_hold | 2.3 | repair_TNS best 791486 last 791486 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-405166 | ot_s81sl_leaf__t24 | postcts_gate_FF | 5.9 | last meaningful line 0.0 h ago (419/419 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t39-790333 | ot_s81sl_leaf__t39 | pregrt_ff_hold | 2.6 | repair_TNS best 673986 last 673986 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t44__clf4ea6d4b-1241315 | ot_s81sl_leaf__t44 | pregrt_ff_hold | 2.3 | repair_TNS best 728045 last 728045 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t52-1841373 | ot_s81sl_leaf__t52 | 4_1_cts | 1.8 | last meaningful line 0.0 h ago (8330/8330 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | dpkit-serdes__t13-212724 | serdes__t13 | 5_1_grt | 6.0 | last meaningful line 0.0 h ago (152/152 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-3104691 | sle_hc0 | 4_1_cts | 3.9 | last meaningful line 0.0 h ago (6375/6375 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc10 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-127165 | sle_hc2 | tt_setup_repair_grt | 6.1 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t27-489354 | slice_station__t27 | 5_2_route | 5.9 | drt_violations best 22411 last 22411 rows 1 | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t51-353325 | slice_station__t51 | postcts_gate_TT | 5.9 | last meaningful line -0.0 h ago (11524/11524 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-374123 | slw_fe_v2 | 5_1_grt | 5.9 | last meaningful line 0.5 h ago (265/1275 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | drdfull_full5_qc_7b32_drt | drdfull_full5_qc_7b32_drt | drt | 4.7 | last meaningful line 4.3 h ago (1436/1436 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc10 | drdfull_full5_s81_c085_drt | drdfull_full5_s81_c085_drt | drt | 5.9 | last meaningful line 5.5 h ago (1514/1514 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc10 | eco2-base-3581450 | eco2-base | - | 0.5 |  | NO-DATA: no log found |  |
| epyc10 | otc-18547-1105 | 18547 | gen_lint_yosys | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-3109241-16368 | 3109241 | gen_lint_yosys | 0.9 | last meaningful line 0.9 h ago (1/1 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | otc-3402963-21175 | 3402963 | gen_lint_yosys | 0.7 | last meaningful line 0.7 h ago (1/1 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | otc-3433513-4784 | 3433513 | gen_lint_yosys | 0.7 | last meaningful line 0.7 h ago (1/1 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | otc-3506350-28981 | 3506350 | gen_lint_yosys | 0.6 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | otc-3630474-25458 | 3630474 | gen_lint_yosys | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | otc-4099761-10530 | 4099761 | gen_lint_yosys | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-4099786-25027 | 4099786 | gen_lint_yosys | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-4143617-32212 | 4143617 | gen_lint_yosys | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-4153157-28161 | 4153157 | gen_lint_yosys | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | ap-ageom-kw-coll-core-dump-2944254 | coll-core-dump | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | ap-ageom-kw-ot-s81sl-leaf--t3-dump-2929109 | ot-s81sl-leaf--t3-dump | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | die-integ-s81v2-kit | die-integ-s81v2-kit | gate2 | 1.1 | last meaningful line 0.0 h ago (15/15 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-cbn_q00__cld7bf7197-1901755 | cbn_q00 | 5_1_grt | 6.8 | repair_TNS best 79159 last 79159 rows 5 | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-3270137 | col_h10_r1__t1 | pregrt_ff_hold | 5.8 | repair_TNS best 32412.2 last 32412.2 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-2619287 | col_h10_r2__t1 | 5_2_route | 6.3 | last meaningful line 0.2 h ago (1291/1292 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3390276 | col_h10_r2__t1 | 5_2_route | 5.8 | last meaningful line 0.1 h ago (1282/1283 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r2__t1__cl774acf45__pv11b6518d-2623037 | col_h9_r2__t1 | 5_2_route | 6.2 | last meaningful line 0.1 h ago (1282/1283 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hub_Eo-3863515 | kv3_hub_Eo | 3_5_place_dp | 2.0 | last meaningful line 0.0 h ago (139/139 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hub_Wo-3877505 | kv3_hub_Wo | 3_5_place_dp | 2.0 | last meaningful line 0.1 h ago (134/134 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v3e-1118560 | kv3_pv_v3e | tt_setup_repair | 4.0 | repair_TNS best 11947.1 last 11947.1 rows 27 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-kv3_pv_v4ne-1118323 | kv3_pv_v4ne | tt_setup_repair | 4.0 | repair_TNS best 3557.16 last 3557.16 rows 156 | YOUNG: stage 0.7 h < 1 h |  |
| epyc13 | dpkit-kv3_pv_v8e-1927664 | kv3_pv_v8e | 3_3_place_gp | 0.7 | overflow best 0.0995 last 0.0995 rows 46 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-kv3_pve-1931867 | kv3_pve | 3_3_place_gp | 0.7 | overflow best 0.1073 last 0.1073 rows 44 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t13-1049635 | ot_s81sl_leaf__t13 | 3_5_place_dp | 1.2 | last meaningful line 0.0 h ago (147/147 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t29-1617150 | ot_s81sl_leaf__t29 | 4_1_cts | 0.8 | last meaningful line -0.0 h ago (7222/7223 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t47-1253747 | ot_s81sl_leaf__t47 | 3_5_place_dp | 1.1 | last meaningful line 0.0 h ago (142/142 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t6-1253532 | ot_s81sl_leaf__t6 | 3_5_place_dp | 1.1 | last meaningful line 0.0 h ago (132/132 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t69-1722192 | ot_s81sl_leaf__t69 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (5512/5512 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t70-1348058 | ot_s81sl_leaf__t70 | 3_5_place_dp | 1.0 | last meaningful line 0.0 h ago (99/99 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t49-1843105 | slice_station__t49 | 6_report | 6.9 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slw_hc2__cla3497502__cldc737267-1842799 | slw_hc2 | 5_1_grt | 6.9 | last meaningful line 0.3 h ago (277/1282 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_c__cl19bb38ef-3507913 | slw_su_c | 4_1_cts | 2.2 | last meaningful line 0.0 h ago (8870/8870 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_l1__cla2a78701-985414 | slw_su_l1 | 5_2_route | 4.2 | last meaningful line 0.2 h ago (287/288 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | dpkit-tt_ctlm-2601549 | tt_ctlm | postcts_gate_FF | 6.3 | last meaningful line 0.0 h ago (43777/43777 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | eco2-base-2351203 | eco2-base | - | 0.4 |  | NO-DATA: no log found |  |
| epyc13 | otc-2220497-9995 | 2220497 | shorts | 0.5 |  | NO-DATA: empty log |  |
| epyc2 | dpkit-coll_core-40999 | coll_core | 5_1_grt | 3.4 | last meaningful line 0.0 h ago (156/156 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hgi_v2__cle0015330-3132492 | kv3_hgi_v2 | 5_1_grt | 0.5 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hgi_v6-3609559 | kv3_hgi_v6 | synth_odb_v | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v4-1135541 | kv3_pv_v4 | 5_1_grt | 6.3 | last meaningful line 0.5 h ago (277/1283 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc2 | dpkit-serdes__t12-3361968 | serdes__t12 | 4_1_cts | 0.3 | repair_Viol best 885 last 885 rows 325 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-1644111 | sle_hc0 | 4_1_cts | 1.9 | last meaningful line 0.0 h ago (5911/5911 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc2 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-2832805 | sle_hc0 | 5_2_route | 8.4 | last meaningful line 0.0 h ago (283/283 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-2837785 | sle_hc0 | 5_2_route | 8.4 | last meaningful line 0.1 h ago (301/302 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t38-903161 | slice_station__t38 | abstract_exact | 6.6 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-slw_fw_v3-2843977 | slw_fw_v3 | postcts_gate_FF | 8.4 | last meaningful line 0.0 h ago (945/945 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | drdfull_v2_drt_m4m7_drt | drdfull_v2_drt_m4m7_drt | drt | 0.7 | last meaningful line 0.3 h ago (239/239 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc2 | otc-3519717-26335 | 3519717 | signoff | 0.1 | last meaningful line 0.1 h ago (3/3 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q11-1711816 | cbf_q11 | postcts_gate_FF | 4.1 | last meaningful line 0.0 h ago (744/744 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-cbx_q10__cl89936551-2078274 | cbx_q10 | 5_2_route | 6.5 | drt_violations best 2867 last 2867 rows 3 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v12e-319579 | kv3_pv_v12e | 4_1_cts | 5.1 | last meaningful line 0.2 h ago (13593/13593 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v4e-2393748 | kv3_pv_v4e | tt_setup_repair | 3.7 | repair_Viol best 1084 last 1084 rows 37 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v8e-3165056 | kv3_pv_v8e | tt_setup_repair_grt | 8.0 | repair_Violations best 113 last 139 rows 151 | YOUNG: stage 0.7 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t11-3803014 | ot_s81sl_leaf__t11 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (1066/1066 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t15-3903766 | ot_s81sl_leaf__t15 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (76/76 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-3077994 | ot_s81sl_leaf__t24 | 3_3_place_gp | 0.6 | overflow best 0.2939 last 0.2939 rows 38 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t30-3813499 | ot_s81sl_leaf__t30 | 2_4_floorplan_pdn | 0.1 | last meaningful line -0.0 h ago (1443/1443 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t40__cl86ea32b3__sid5S-3160899 | ot_s81sl_leaf__t40 | 3_5_place_dp | 0.5 | last meaningful line 0.0 h ago (132/132 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t60-3879091 | ot_s81sl_leaf__t60 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (85/85 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t66-3727652 | ot_s81sl_leaf__t66 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (1509/1509 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t7-2668228 | ot_s81sl_leaf__t7 | 3_3_place_gp | 0.8 | last meaningful line 0.3 h ago (298/298 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t73-2747002 | ot_s81sl_leaf__t73 | 3_3_place_gp | 0.8 | overflow best 0.2476 last 0.2476 rows 41 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t9-3907355 | ot_s81sl_leaf__t9 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (25/25 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t15__cla3d02796-2716175 | serdes__t15 | 5_1_grt | 3.5 | last meaningful line 0.0 h ago (284/286 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t3-3302972 | serdes__t3 | 5_1_grt | 3.1 | last meaningful line 0.0 h ago (204/204 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v1__cl989804f6__cl18eece69-2452614 | sle_st_a_v1 | 5_2_route | 6.3 | drt_violations best 72888 last 72888 rows 1 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-2520160 | sle_st_a_v2 | 5_2_route | 6.2 | drt_violations best 3110 last 3110 rows 5 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-2427434 | sle_st_a_v2 | generate_abstract | 6.3 | last meaningful line 0.1 h ago (68/68 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-sle_su_l1__cl5ea486db-2050807 | sle_su_l1 | 5_2_route | 6.5 | drt_violations best 8037 last 8037 rows 5 | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t43-1744266 | slice_station__t43 | 5_2_route | 6.7 | last meaningful line 0.2 h ago (297/298 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-1713830 | slw_st_a_v1 | 5_2_route | 6.7 | drt_violations best 73253 last 73253 rows 1 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc7 | dpkit-slw_su_l1__cla2a78701-3872349 | slw_su_l1 | 5_1_grt | 7.7 | last meaningful line 0.0 h ago (271/273 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | clkbay_chk_kv_bays | clkbay_chk_kv_bays | kv_bays | 0.4 | last meaningful line 0.3 h ago (126/126 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl89936551_h-2049729 | cbx_q10 | 5_1_grt | 6.2 | repair_TNS best 546048 last 546048 rows 20 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-138317 | col_h10_r0_p1__t1 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (8332/8332 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-2528883 | col_h9_r0_p4__t1 | tt_setup_repair | 2.1 | repair_TNS best 26839.4 last 26839.4 rows 161 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-iqf__t1-3271514 | iqf__t1 | 5_2_route | 5.7 | last meaningful line 0.2 h ago (286/287 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1__r889141819-2501322 | kv3_hg_v1__r889141819 | 2_1_floorplan | 0.2 | last meaningful line 0.0 h ago (594/594 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1__r8dffc461a-2369270 | kv3_hg_v1__r8dffc461a | 2_1_floorplan | 0.2 | last meaningful line 0.0 h ago (604/604 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p2-2284081 | kv3_hg_v1p2 | 2_3_floorplan_tapcell | 0.2 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p3__r81da466fe-2395121 | kv3_hg_v1p3__r81da466fe | 2_1_floorplan | 0.2 | last meaningful line 0.0 h ago (594/594 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p3__r838481cd7-2498425 | kv3_hg_v1p3__r838481cd7 | 2_1_floorplan | 0.2 | repair_Viol best 430 last 430 rows 399 | YOUNG: stage 0.0 h < 1 h |  |
| epyc8 | dpkit-kv3_hg_v1p5-2379805 | kv3_hg_v1p5 | 2_1_floorplan | 0.2 | last meaningful line 0.0 h ago (594/594 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p6-2313045 | kv3_hg_v1p6 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v4e-2835659 | kv3_pv_v4e | 4_1_cts | 2.0 | last meaningful line 0.0 h ago (7384/7384 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v7-4054946 | kv3_pv_v7 | 3_5_place_dp | 1.4 | last meaningful line 0.0 h ago (155/155 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-seqhost__t1-566811 | seqhost__t1 | hat_gate_before_TT | 5.1 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t2-77681 | serdes__t2 | 3_3_place_gp | 1.3 | overflow best 0.3248 last 0.3248 rows 99 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-sle_st_a_v1__cl67389ecd-3469483 | sle_st_a_v1 | 5_2_route | 8.4 | drt_violations best 74061 last 74061 rows 1 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-1391503 | sle_st_a_v1 | postcts_gate_FF | 6.5 | last meaningful line -0.0 h ago (39231/39231 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t25-326372 | slice_station__t25 | 5_2_route | 6.9 | last meaningful line 0.1 h ago (291/292 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl92142dac-749738 | slw_su_c | 3_3_place_gp | 1.0 | overflow best 0.098 last 0.098 rows 48 | YOUNG: stage 0.7 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t2-2922428 | svc_lo_dsdv_svc_rs__t2 | 3_4_place_resized | 5.8 | repair_Remaining best 752796 last 752796 rows 118 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t3-2717511 | svc_lo_dsdv_svc_rs__t3 | 3_3_place_gp | 5.9 | overflow best 0.295 last 0.3339 rows 159 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t4-1894584 | svc_lo_dsdv_svc_rs__t4 | 3_3_place_gp | 6.2 | overflow best 0.2954 last 0.5679 rows 207 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t5-3037784 | svc_lo_dsdv_svc_rs__t5 | 3_3_place_gp | 5.8 | overflow best 0.2794 last 0.2794 rows 191 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t6-1879688 | svc_lo_dsdv_svc_rs__t6 | 3_3_place_gp | 6.2 | overflow best 0.2987 last 0.6122 rows 213 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2946030 | svc_lo_dsdv_svc_rs_w__t1 | 3_3_place_gp | 5.8 | overflow best 0.2995 last 0.5767 rows 235 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc8 | otc-2261598-14242 | 2261598 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | otc-2265123-10724 | 2265123 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-hd_mesh-3676839 | hd_mesh | 5_2_route | 8.6 | last meaningful line 0.1 h ago (274/275 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v1__cl42bc8b12-2374434 | kv3_hgi_v1 | 5_1_grt | 1.0 | grt_overflow best 7 last 7 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-kv3_hgi_v2__cl2862d491-2558076 | kv3_hgi_v2 | 5_1_grt | 0.8 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_C-1659075 | kv3_hub_C | 3_3_place_gp | 7.7 | overflow best 0.0966 last 0.0999 rows 90 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v2-1975976 | kv3_pv_v2 | tt_setup_repair | 4.9 | repair_TNS best 204674 last 204674 rows 482 | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3-1630832 | kv3_pv_v3 | tt_setup_repair | 5.2 | repair_Violations best 1066 last 1066 rows 14 | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v6e-76847 | kv3_pv_v6e | tt_setup_repair | 2.6 | repair_Viol best 713 last 713 rows 47 | YOUNG: stage 0.6 h < 1 h |  |
| epyc9 | dpkit-native59-1032838 | native59 | tt_setup_repair_grt | 5.7 | repair_Viol best 673 last 673 rows 17 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-sle_fw_v2__cl69f5e854-361840 | sle_fw_v2 | 5_1_grt | 6.1 | repair_TNS best 200307 last 200307 rows 5 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-3275677 | sle_hc0 | 5_1_grt | 7.0 | last meaningful line 0.1 h ago (1295/1982 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-98755 | sle_hc2 | postcts_gate_TT | 6.3 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-sle_sc_v1__cl115da35f-3391247 | sle_sc_v1 | postcts_gate_TT | 6.9 | last meaningful line 0.0 h ago (73655/73655 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-sle_st_a_v2__pv4242de79-569615 | sle_st_a_v2 | 5_2_route | 6.0 | drt_violations best 10523 last 10523 rows 3 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc9 | dpkit-slice_station__t37-3303931 | slice_station__t37 | 5_2_route | 6.9 | last meaningful line 0.2 h ago (295/296 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | dpkit-slice_station__t50__cl39451317-2145825 | slice_station__t50 | 5_2_route | 7.5 | drt_violations best 3544 last 3544 rows 2 | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc9 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2543606 | slw_fe_v1 | 5_1_grt | 7.3 | last meaningful line 0.2 h ago (183/183 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-345438 | slw_fw_v1 | 5_1_grt | 6.1 | last meaningful line 1.1 h ago (306/1996 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | dpkit-slw_hc2__cla3497502__cl16607c7a-1343313 | slw_hc2 | 3_5_place_dp | 1.8 | last meaningful line 0.0 h ago (154/154 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-slw_hc3__clccfc3e6b__pvcca9ff41-1682827 | slw_hc3 | 5_2_route | 7.7 | drt_violations best 4926 last 4926 rows 2 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc9 | dpkit-slw_hc3__clccfc3e6b__pvcca9ff41-75864 | slw_hc3 | 6_report | 8.4 | last meaningful line 0.0 h ago (161/161 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v2__cl9f076a5c-647246 | slw_st_a_v2 | 5_2_route | 5.9 | last meaningful line 0.0 h ago (273/273 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-124233 | slw_st_b_v1 | postcts_gate_TT | 8.3 | last meaningful line 0.0 h ago (1281/1281 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-2623449 | slw_st_b_v1 | 5_1_grt | 7.2 | last meaningful line 0.3 h ago (2150/2167 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_l1__cla2a78701-4108710 | slw_su_l1 | 5_2_route | 8.4 | drt_violations best 38 last 41 rows 46 | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_l1__clcc9d0155-2238445 | slw_su_l1 | 5_2_route | 4.7 | last meaningful line 0.1 h ago (285/286 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | eco2-base-3109695 | eco2-base | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | otc-3494128-29315 | 3494128 | gen_lint_yosys | 0.0 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-cbx_q10__cl94a12200_h-2849461 | cbx_q10 | 5_1_grt | 3.9 | last meaningful line 0.0 h ago (1703/1712 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv-3650440 | kv3_pv | 5_1_grt | 6.1 | last meaningful line 1.5 h ago (272/1282 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel1 | dpkit-kv3_pve-1374605 | kv3_pve | 5_1_grt | 7.5 | last meaningful line 1.0 h ago (274/1282 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel1 | dpkit-ot_s81sl_leaf__t32-789783 | ot_s81sl_leaf__t32 | 5_1_grt | 5.4 | last meaningful line 0.2 h ago (283/1288 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel1 | dpkit-sle_fw_v1__cl9d029624-1144535 | sle_fw_v1 | 4_1_cts | 5.2 | last meaningful line 0.2 h ago (5948/5948 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| intel1 | dpkit-sle_hc0__cl05696ed1-1959611 | sle_hc0 | hat_gate_before_TT | 8.4 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-2008799 | sle_hc2 | tt_setup_measure_grt | 8.4 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-sle_st_a_v1__cl67389ecd-2483051 | sle_st_a_v1 | 5_2_route | 6.9 | last meaningful line 0.0 h ago (156/156 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-1519278 | sle_st_a_v1 | 5_2_route | 8.5 | drt_violations best 72181 last 72181 rows 1 | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel1 | dpkit-sle_stm_v1__cl27746664-2057341 | sle_stm_v1 | postcts_gate_TT | 8.4 | last meaningful line 0.1 h ago (814/814 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-sle_stm_v1__cl27746664-2485754 | sle_stm_v1 | 5_1_grt | 6.9 | last meaningful line 0.1 h ago (160/160 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-sle_su_c-4004536 | sle_su_c | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (8673/8673 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t22-2264347 | slice_station__t22 | 5_2_route | 7.0 | drt_violations best 22181 last 22181 rows 1 | YOUNG: evidence 3.8 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t24__cl66b71008-3773638 | slice_station__t24 | 6_report | 6.1 | last meaningful line 0.1 h ago (151/151 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t29__cl2e5c855a-2272947 | slice_station__t29 | 5_2_route | 7.0 | drt_violations best 16956 last 16956 rows 1 | YOUNG: evidence 4.4 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t52-3789341 | slice_station__t52 | postcts_gate_TT | 6.1 | last meaningful line 0.0 h ago (1376/1376 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t6__cl0755c26e-1693116 | slice_station__t6 | 6_report | 7.3 | last meaningful line 0.1 h ago (151/151 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3340269 | slw_fe_v1 | 4_1_cts | 3.6 | last meaningful line 0.3 h ago (8984/8984 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| intel1 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-3893617 | slw_st_a_v1 | postcts_gate_FF | 6.0 | last meaningful line 0.2 h ago (536/536 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-slw_st_a_v2__clf4365a62-3365325 | slw_st_a_v2 | 5_2_route | 6.3 | last meaningful line 0.1 h ago (268/268 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | drt | 6.0 | last meaningful line 5.1 h ago (1421/1421 lines) | YOUNG: evidence 6.0 h < 7.5 h |  |
| intel1 | kvtls-cts-kv3_pve.place-3834703 | kvtls-cts-kv3_pve.place | 4_1_cts | 3.4 | last meaningful line 1.0 h ago (6868/6868 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| intel1 | otc-1011795-11017 | 1011795 | - | 0.4 |  | NO-DATA: no log found |  |
| intel1 | otc-1011797-16583 | 1011797 | - | 0.4 |  | NO-DATA: no log found |  |
| intel1 | otc-1011798-28341 | 1011798 | - | 0.4 |  | NO-DATA: no log found |  |
| intel1 | otc-1011801-20300 | 1011801 | - | 0.4 |  | NO-DATA: no log found |  |
| intel1 | otc-1011803-8378 | 1011803 | - | 0.4 |  | NO-DATA: no log found |  |
| intel1 | otc-1011809-25773 | 1011809 | - | 0.4 |  | NO-DATA: no log found |  |
| intel1 | otc-1011812-4597 | 1011812 | - | 0.4 |  | NO-DATA: no log found |  |
| intel1 | otc-1011817-1241 | 1011817 | - | 0.4 |  | NO-DATA: no log found |  |
| intel1 | otc-1011818-32658 | 1011818 | - | 0.4 |  | NO-DATA: no log found |  |
| intel1 | otc-1409345-31701 | 1409345 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | dpkit-cbn_q01__clab6e67f2-3327436 | cbn_q01 | 4_1_cts | 1.6 | last meaningful line 0.0 h ago (9396/9397 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel2 | dpkit-cbn_q01__clab6e67f2-3446169 | cbn_q01 | pregrt_ff_hold | 5.2 | repair_TNS best 351.965 last 351.965 rows 1 | YOUNG: evidence 1.3 h < 2.5 h |  |
| intel2 | dpkit-kv3_hg-1264677 | kv3_hg | 3_1_place_gp_skip_io | 0.5 | overflow best 0.2683 last 0.2683 rows 34 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-kv3_hgi-597982 | kv3_hgi | 3_3_place_gp | 0.7 | overflow best 0.2091 last 0.2091 rows 43 | YOUNG: stage 0.3 h < 1 h |  |
| intel2 | dpkit-kv3_hgi_v1__cl141fc26e-685746 | kv3_hgi_v1 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (4348/4348 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | dpkit-kv3_hgi_v5-320188 | kv3_hgi_v5 | 4_1_cts | 0.8 | last meaningful line 0.1 h ago (6163/6163 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | dpkit-kv3_hgi_v8-693418 | kv3_hgi_v8 | 4_1_cts | 0.6 | last meaningful line 0.1 h ago (6272/6272 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc__cl254f2e73__r872e39b5a-2787957 | kv3_pc | 2_1_floorplan | 0.3 | repair_Viol best 7561 last 7561 rows 96 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-kv3_pc__cl5a95b461__r85c02c25c-2837068 | kv3_pc | 2_1_floorplan | 0.3 | repair_Viol best 7562 last 7562 rows 54 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-kv3_pc_v3-2554739 | kv3_pc_v3 | 2_1_floorplan | 0.3 | repair_Viol best 8515 last 8515 rows 3 | YOUNG: stage 0.0 h < 1 h |  |
| intel2 | dpkit-kv3_pv_v12-3302965 | kv3_pv_v12 | 2_1_floorplan | 0.2 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v2n-4105874 | kv3_pv_v2n | tt_setup_repair | 5.8 | repair_TNS best 8999.96 last 8999.96 rows 378 | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v6ne-2580796 | kv3_pv_v6ne | pregrt_ff_hold | 4.6 | repair_TNS best 54630.1 last 54630.1 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| intel2 | dpkit-kv3_pv_v8-3662875 | kv3_pv_v8 | 5_1_grt | 3.9 | last meaningful line 0.1 h ago (163/163 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | dpkit-kv3_sys_c-2456154 | kv3_sys_c | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (27/27 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-serdes__t14-1602798 | serdes__t14 | 1_2_yosys | 0.4 | last meaningful line 0.1 h ago (486/486 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-sle_fw_v1__clf58b4dfb-2042900 | sle_fw_v1 | pregrt_ff_hold | 5.5 | repair_TNS best 117.05 last 117.05 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| intel2 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-345626 | sle_st_b_v1 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (105/105 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | dpkit-slw_st_a_v1__clb036e152-2991832 | slw_st_a_v1 | 5_2_route | 6.0 | last meaningful line 0.2 h ago (273/274 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-2240295 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_5_place_dp | 7.4 | last meaningful line 5.0 h ago (49/49 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-2633201 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_5_place_dp | 4.6 | last meaningful line 2.8 h ago (46/46 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-2254033 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 7.4 | last meaningful line 4.8 h ago (49/49 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| intel2 | pvrelayrp-kv3_pv_v4n-3465012 | pvrelayrp-kv3_pv_v4n | - | 0.2 |  | NO-DATA: no log found |  |
| intel2 | pvrelayrp-kv3_pv_v5n-3463081 | pvrelayrp-kv3_pv_v5n | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2691948 | col_h9_r1__t1 | pregrt_ff_hold | 6.2 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | dpkit-cbf_q11-684063 | cbf_q11 | 5_2_route | 9.0 | drt_violations best 1298 last 9868 rows 18 | before-window best 101204, window best 1298 | PROGRESS: drt_violations improved 98.7 % in window |  |
| epyc7 | dpkit-sle_hc0__cl05696ed1-1684369 | sle_hc0 | 5_1_grt | 6.7 | repair_TNS best 0 last 0 rows 14 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
