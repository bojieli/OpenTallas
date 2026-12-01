# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-01 08:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 6, 'GRT-LABEL': 22, 'YOUNG': 182, 'NO-DATA': 16, 'EXCLUDED': 1, 'PROGRESS': 6}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | drdfull_full5_s81_c085_drt | drdfull_full5_s81_c085_drt | drt | 6.4 | last meaningful line 6.0 h ago (1514/1514 lines) | NO-PROGRESS: no new non-iteration log line for 6.0 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| epyc2 | dpkit-serdes__t12-3391114 | serdes__t12 | 5_1_grt | 8.5 | last meaningful line 8.0 h ago (263/1303 lines) | NO-PROGRESS: no new non-iteration log line for 8.0 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t1-3353891 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 8.9 | last meaningful line 6.8 h ago (48/48 lines) | NO-PROGRESS: no new non-iteration log line for 6.8 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-1369854 | svc_hi_dsdv_svc_rs__t3_rs | 3_5_place_dp | 9.4 | last meaningful line 8.8 h ago (45/45 lines) | NO-PROGRESS: no new non-iteration log line for 8.8 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-3814221 | svc_hi_dsdv_svc_rs__t6_rs | 3_5_place_dp | 7.6 | last meaningful line 6.5 h ago (46/46 lines) | NO-PROGRESS: no new non-iteration log line for 6.5 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-169048 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 8.2 | overflow best 0.3077 last 0.5124 rows 2188 | before-window best 0.3077, window best 0.4794 | NO-PROGRESS: overflow best 0.4794 vs 0.3077 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-cbf_q01-3164917 | cbf_q01 | 5_1_grt | 4.4 | grt rounds 2 overflow 5:1619 -> 10:1451 | GRT-LABEL: DESIGN-FAIL: overflow 1451 at round 10 > 1000 |  |
| epyc10 | dpkit-cbf_q01_s2-1831865 | cbf_q01_s2 | 5_1_grt | 5.3 | grt rounds 2 overflow 5:1837 -> 10:1466 | GRT-LABEL: DESIGN-FAIL: overflow 1466 at round 10 > 1000 |  |
| epyc10 | dpkit-cbf_q01_s2-916898 | cbf_q01_s2 | 5_1_grt | 3.0 | grt rounds 2 overflow 5:35027 -> 10:2171 | GRT-LABEL: DESIGN-FAIL: overflow 2171 at round 10 > 1000 |  |
| epyc10 | dpkit-cbn_q11__cl49ae4555-3097030 | cbn_q11 | 5_1_grt | 4.4 | grt rounds 2 overflow 5:11382 -> 10:9532 | GRT-LABEL: DESIGN-FAIL: overflow 9532 at round 10 > 1000 |  |
| epyc13 | dpkit-hd_lep0N-2557604 | hd_lep0N | 5_1_grt | 6.8 | grt rounds 2 overflow 5:38452 -> 10:32383 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc13 | dpkit-hd_lep0N-701141 | hd_lep0N | 5_1_grt | 8.2 | grt rounds 2 overflow 5:51999 -> 10:48734 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc2 | dpkit-cbn_q01__cld9ff4c40-978174 | cbn_q01 | 5_1_grt | 7.0 | grt rounds 2 overflow 5:1235 -> 10:1138 | GRT-LABEL: DESIGN-FAIL: overflow 1138 at round 10 > 1000 |  |
| epyc7 | dpkit-cbf_q00__cl1b5a6458-4009098 | cbf_q00 | 5_1_grt | 8.1 | grt rounds 2 overflow 5:19155 -> 10:1237 | GRT-LABEL: DESIGN-FAIL: overflow 1237 at round 10 > 1000 |  |
| epyc7 | dpkit-cbf_q00_s2-2059161 | cbf_q00_s2 | 5_1_grt | 7.0 | grt rounds 2 overflow 5:92429 -> 10:38922 | GRT-LABEL: DESIGN-FAIL: overflow 38922 at round 10 > 1000 |  |
| epyc7 | dpkit-cbf_q11-492500 | cbf_q11 | 5_1_grt | 7.8 | grt rounds 2 overflow 5:10912 -> 10:3118 | GRT-LABEL: DESIGN-FAIL: overflow 3118 at round 10 > 1000 |  |
| epyc7 | dpkit-serdes__t13-2563980 | serdes__t13 | 5_1_grt | 4.1 | grt rounds 3 overflow 5:28464 -> 10:23057 -> 15:18392 | GRT-LABEL: DESIGN-FAIL: overflow 23057 at round 10 > 1000 |  |
| epyc7 | dpkit-serdes__t14-2622961 | serdes__t14 | 5_1_grt | 4.1 | grt rounds 3 overflow 5:13904 -> 10:6479 -> 15:3356 | GRT-LABEL: DESIGN-FAIL: overflow 6479 at round 10 > 1000 |  |
| epyc7 | dpkit-serdes__t15__cla3d02796-2716175 | serdes__t15 | 5_1_grt | 4.0 | grt rounds 2 overflow 5:29931 -> 10:8269 | GRT-LABEL: DESIGN-FAIL: overflow 8269 at round 10 > 1000 |  |
| epyc7 | dpkit-serdes__t1__clb45db5be-2332171 | serdes__t1 | 5_1_grt | 4.2 | grt rounds 3 overflow 5:12559 -> 10:5891 -> 15:2703 | GRT-LABEL: DESIGN-FAIL: overflow 5891 at round 10 > 1000 |  |
| epyc7 | dpkit-serdes__t1__clfe1f0815-2810353 | serdes__t1 | 5_1_grt | 4.0 | grt rounds 3 overflow 5:7560 -> 10:3731 -> 15:1719 | GRT-LABEL: DESIGN-FAIL: overflow 3731 at round 10 > 1000 |  |
| epyc7 | dpkit-serdes__t2-2020346 | serdes__t2 | 5_1_grt | 4.4 | grt rounds 5 overflow 5:5165 -> 10:2875 -> 15:2017 -> 20:1879 -> 25:676 | GRT-LABEL: DESIGN-FAIL: overflow 2875 at round 10 > 1000 |  |
| epyc7 | dpkit-serdes__t3-3302972 | serdes__t3 | 5_1_grt | 3.6 | grt rounds 2 overflow 5:3119 -> 10:1481 | GRT-LABEL: DESIGN-FAIL: overflow 1481 at round 10 > 1000 |  |
| epyc7 | dpkit-serdes__t4-2810476 | serdes__t4 | 5_1_grt | 4.0 | grt rounds 3 overflow 5:23660 -> 10:9011 -> 15:5992 | GRT-LABEL: DESIGN-FAIL: overflow 9011 at round 10 > 1000 |  |
| epyc9 | dpkit-cbn_q11__cl5cc92dfe-1662867 | cbn_q11 | 5_1_grt | 8.2 | grt rounds 2 overflow 5:3980 -> 10:1418 | GRT-LABEL: DESIGN-FAIL: overflow 1418 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hg_v1p3__r838481cd7-3131396 | kv3_hg_v1p3__r838481cd7 | 5_1_grt | 7.5 | grt rounds 2 overflow 5:71256 -> 10:50100 | GRT-LABEL: DESIGN-FAIL: overflow 50100 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_pv_v8e-3464342 | kv3_pv_v8e | 5_1_grt | 7.3 | grt rounds 2 overflow 5:93348 -> 10:62945 | GRT-LABEL: DESIGN-FAIL: overflow 62945 at round 10 > 1000 |  |
| intel1 | dpkit-kv3_pv-3650440 | kv3_pv | 5_1_grt | 6.6 | grt rounds 2 overflow 5:63613 -> 10:54774 | GRT-LABEL: DESIGN-FAIL: overflow 54774 at round 10 > 1000 |  |
| epyc10 | dpkit-cbn_q01__cldd6ea846-749974 | cbn_q01 | postcts_gate_FF | 6.2 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2700257 | col_h9_r1__t1 | pregrt_ff_hold | 4.7 | repair_TNS best 169314 last 169314 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| epyc10 | dpkit-dsdv_slice_iq_C__t1-292413 | dsdv_slice_iq_C__t1 | synth_odb_v | 0.3 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_kv512_C__t1-288203 | dsdv_slice_kv512_C__t1 | 2_1_floorplan | 0.3 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v2ne-2539065 | kv3_pv_v2ne | pregrt_ff_hold | 4.7 | repair_TNS best 3346.21 last 3346.21 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t16-1244302 | ot_s81sl_leaf__t16 | pregrt_ff_hold | 2.8 | repair_TNS best 791486 last 791486 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-405166 | ot_s81sl_leaf__t24 | 5_2_route | 6.4 | last meaningful line 0.0 h ago (154/154 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t39-790333 | ot_s81sl_leaf__t39 | pregrt_ff_hold | 3.1 | repair_TNS best 673986 last 673986 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t44__clf4ea6d4b-1241315 | ot_s81sl_leaf__t44 | 5_1_grt | 2.8 | last meaningful line 0.0 h ago (150/150 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t52-1841373 | ot_s81sl_leaf__t52 | 4_1_cts | 2.3 | last meaningful line 0.0 h ago (8473/8473 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc10 | dpkit-serdes__t13-212724 | serdes__t13 | 5_1_grt | 6.5 | last meaningful line 0.0 h ago (185/185 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-3104691 | sle_hc0 | tt_setup_measure | 4.4 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-127165 | sle_hc2 | hat_gate_before_FF | 6.6 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t27-489354 | slice_station__t27 | 5_2_route | 6.4 | drt_violations best 22411 last 22411 rows 1 | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t51-353325 | slice_station__t51 | postcts_gate_FF | 6.4 | last meaningful line 0.0 h ago (1408/1408 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-374123 | slw_fe_v2 | 5_1_grt | 6.4 | repair_Remaining best 246349 last 246349 rows 278 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | drdfull_full5_qc_7b32_drt | drdfull_full5_qc_7b32_drt | drt | 5.2 | last meaningful line 4.8 h ago (1436/1436 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc10 | eco2-base-3581450 | eco2-base | - | 1.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-18547-1105 | 18547 | gen_lint_yosys | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | otc-304107-11778 | 304107 | gen_lint_yosys | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-3402963-21175 | 3402963 | gen_lint_yosys | 1.2 | last meaningful line 1.2 h ago (1/1 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | otc-3433513-4784 | 3433513 | gen_lint_yosys | 1.2 | last meaningful line 1.2 h ago (1/1 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | otc-3506350-28981 | 3506350 | gen_lint_yosys | 1.1 | last meaningful line 1.1 h ago (1/1 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | otc-3630474-25458 | 3630474 | gen_lint_yosys | 1.0 | last meaningful line 1.0 h ago (1/1 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | otc-4099761-10530 | 4099761 | gen_lint_yosys | 0.6 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | otc-4099786-25027 | 4099786 | gen_lint_yosys | 0.6 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | otc-4143617-32212 | 4143617 | gen_lint_yosys | 0.6 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | otc-4153157-28161 | 4153157 | gen_lint_yosys | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | otc-568639-22756 | 568639 | gen_lint_yosys | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-cbn_q00__cld7bf7197-1901755 | cbn_q00 | 5_1_grt | 7.3 | repair_TNS best 71977.8 last 71977.8 rows 4 | YOUNG: evidence 6.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-3270137 | col_h10_r1__t1 | pregrt_ff_hold | 6.3 | repair_TNS best 32412.2 last 32412.2 rows 1 | YOUNG: evidence 1.4 h < 2.5 h |  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-2619287 | col_h10_r2__t1 | 5_2_route | 6.8 | drt_violations best 60418 last 60418 rows 1 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3390276 | col_h10_r2__t1 | 5_2_route | 6.3 | last meaningful line 0.2 h ago (1290/1291 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r2__t1__cl774acf45__pv11b6518d-2623037 | col_h9_r2__t1 | 5_2_route | 6.7 | last meaningful line 0.2 h ago (1290/1291 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | dpkit-coll_core-3320511 | coll_core | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (126/126 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v3e-1118560 | kv3_pv_v3e | tt_setup_repair | 4.5 | repair_TNS best 2475.16 last 2475.16 rows 223 | YOUNG: stage 0.7 h < 1 h |  |
| epyc13 | dpkit-kv3_pv_v4ne-1118323 | kv3_pv_v4ne | tt_setup_repair | 4.5 | repair_TNS best 1319 last 1319 rows 328 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v8e-3397029 | kv3_pv_v8e | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (5713/5713 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pve-3397490 | kv3_pve | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (119/119 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t12-3476014 | ot_s81sl_leaf__t12 | 3_1_place_gp_skip_io | 0.2 | overflow best 0.9862 last 0.9862 rows 2 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t14-2974485 | ot_s81sl_leaf__t14 | 3_3_place_gp | 0.5 | last meaningful line 0.2 h ago (146/146 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t22-3304307 | ot_s81sl_leaf__t22 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (187/187 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t29-1617150 | ot_s81sl_leaf__t29 | tt_setup_repair | 1.3 | last meaningful line 0.0 h ago (305/305 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t3-3224614 | ot_s81sl_leaf__t3 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (171/171 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t37-3718290 | ot_s81sl_leaf__t37 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (131/131 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t4-3329794 | ot_s81sl_leaf__t4 | 3_3_place_gp | 0.2 | last meaningful line 0.0 h ago (266/266 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t40__cl86ea32b3-3193180 | ot_s81sl_leaf__t40 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (335/335 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t40__clf8bbdae1-3233446 | ot_s81sl_leaf__t40 | 3_3_place_gp | 0.3 | last meaningful line 0.1 h ago (245/245 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t42-3003862 | ot_s81sl_leaf__t42 | tt_setup_repair | 0.5 | repair_TNS best 6579.76 last 6579.76 rows 22 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t69-1722192 | ot_s81sl_leaf__t69 | pregrt_ff_hold | 1.3 | last meaningful line 0.0 h ago (110/110 lines) | YOUNG: evidence 0.3 h < 2.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t71-3308200 | ot_s81sl_leaf__t71 | 3_3_place_gp | 0.3 | last meaningful line 0.0 h ago (314/314 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t8-3120468 | ot_s81sl_leaf__t8 | 3_3_place_gp | 0.4 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t49-1843105 | slice_station__t49 | abstract_exact | 7.4 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-slw_hc2__cla3497502__cldc737267-1842799 | slw_hc2 | 5_1_grt | 7.4 | last meaningful line 0.8 h ago (277/1286 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_c__cl19bb38ef-3507913 | slw_su_c | 4_1_cts | 2.7 | last meaningful line 0.2 h ago (8886/8886 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_l1__cla2a78701-985414 | slw_su_l1 | 5_2_route | 4.7 | drt_violations best 134995 last 134995 rows 1 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | dproto-s81-v2-grt-off-TT | dproto-s81-v2-grt-off-TT | combo_TT | 0.0 | last meaningful line 0.0 h ago (390/390 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dproto-s81-v2-grt-st-FF | dproto-s81-v2-grt-st-FF | combo_FF | 0.0 | last meaningful line 0.0 h ago (390/390 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dproto-s81-v2-grt-st-TT | dproto-s81-v2-grt-st-TT | combo_TT | 0.0 | last meaningful line 0.0 h ago (390/390 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-coll_core-40999 | coll_core | 5_1_grt | 3.9 | last meaningful line 0.2 h ago (277/1282 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hgi_v2__cle0015330-3132492 | kv3_hgi_v2 | 5_1_grt | 1.0 | last meaningful line 0.4 h ago (300/1308 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hgi_v6-3609559 | kv3_hgi_v6 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (6115/6115 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v4-1135541 | kv3_pv_v4 | 5_1_grt | 6.8 | last meaningful line 1.0 h ago (277/1287 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc2 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-1644111 | sle_hc0 | 4_1_cts | 2.4 | last meaningful line 0.0 h ago (5962/5962 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc2 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-2832805 | sle_hc0 | 5_2_route | 8.9 | last meaningful line 0.1 h ago (294/295 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc2 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-2837785 | sle_hc0 | 5_2_route | 8.9 | drt_violations best 99285 last 99285 rows 1 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2751217 | slw_fe_v1 | tt_setup_repair_grt | 9.0 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-slw_fw_v3-2843977 | slw_fw_v3 | postcts_gate_FF | 8.9 | last meaningful line 0.1 h ago (97584/97584 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc2 | drdfull_v2_drt_m4m7_drt | drdfull_v2_drt_m4m7_drt | drt | 1.2 | last meaningful line 0.8 h ago (239/239 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc2 | otc-4020929-861 | 4020929 | signoff | 0.1 | last meaningful line 0.1 h ago (3/3 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | otc-4082180-3020 | 4082180 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc2 | otc-4082184-2603 | 4082184 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc2 | otc-4082186-30820 | 4082186 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc2 | otc-4082187-10045 | 4082187 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc2 | otc-4082189-24924 | 4082189 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc2 | otc-4082190-18697 | 4082190 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc2 | otc-4082193-12245 | 4082193 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc2 | otc-4082194-4006 | 4082194 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc2 | otc-4082195-16002 | 4082195 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc2 | s81serdes_padt_serdes__t14 | s81serdes_padt_serdes__t14 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-cbf_q11-1711816 | cbf_q11 | 5_2_route | 4.6 | last meaningful line 0.1 h ago (275/276 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-cbx_q10__cl89936551-2078274 | cbx_q10 | abstract_exact | 7.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v12e-319579 | kv3_pv_v12e | 4_1_cts | 5.6 | last meaningful line 0.0 h ago (14446/14446 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v4e-2393748 | kv3_pv_v4e | tt_setup_repair | 4.2 | repair_TNS best 2707.33 last 2707.33 rows 172 | YOUNG: stage 0.6 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v8e-3165056 | kv3_pv_v8e | tt_setup_repair_grt | 8.5 | repair_Violations best 113 last 139 rows 151 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t11-3803014 | ot_s81sl_leaf__t11 | 3_3_place_gp | 0.6 | overflow best 0.3043 last 0.3043 rows 36 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t15-3903766 | ot_s81sl_leaf__t15 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (5448/5448 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t38-72197 | ot_s81sl_leaf__t38 | 3_3_place_gp | 0.3 | last meaningful line 0.0 h ago (481/481 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t40__cl86ea32b3__sid5S-90375 | ot_s81sl_leaf__t40 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (272/272 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t51-98199 | ot_s81sl_leaf__t51 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (198/198 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t60-3879091 | ot_s81sl_leaf__t60 | 4_1_cts | 0.5 | repair_Viol best 2488 last 2488 rows 381 | YOUNG: stage 0.5 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t66-3727652 | ot_s81sl_leaf__t66 | 3_3_place_gp | 0.6 | overflow best 0.3109 last 0.3109 rows 40 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t9-3907355 | ot_s81sl_leaf__t9 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (276/276 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t12-2022557 | serdes__t12 | 5_1_grt | 4.4 | last meaningful line 2.5 h ago (280/1307 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc7 | dpkit-sle_hc0__cl05696ed1-1684369 | sle_hc0 | postcts_gate_TT | 7.2 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v1__cl989804f6__cl18eece69-2452614 | sle_st_a_v1 | 5_2_route | 6.8 | drt_violations best 8943 last 8943 rows 3 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-2520160 | sle_st_a_v2 | 5_2_route | 6.7 | drt_violations best 2053 last 2053 rows 9 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc7 | dpkit-sle_su_l1__cl5ea486db-2050807 | sle_su_l1 | 5_2_route | 7.0 | drt_violations best 5264 last 5264 rows 10 | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t43-1744266 | slice_station__t43 | 5_2_route | 7.2 | drt_violations best 54141 last 54141 rows 1 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-1713830 | slw_st_a_v1 | 5_2_route | 7.2 | drt_violations best 88 last 88 rows 8 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | so_418281_ff_57530 | so_418281_ff_57530 | signoff | 0.1 |  | NO-DATA: empty log |  |
| epyc7 | so_418281_tt_57530 | so_418281_tt_57530 | signoff | 0.1 |  | NO-DATA: empty log |  |
| epyc8 | dpkit-cbx_q10__cl89936551_h-2049729 | cbx_q10 | 5_1_grt | 6.7 | repair_TNS best 533010 last 533010 rows 1 | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-138317 | col_h10_r0_p1__t1 | 4_2_tapbal_grt | 1.7 | last meaningful line 0.0 h ago (72/73 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-2528883 | col_h9_r0_p4__t1 | tt_setup_repair | 2.6 | repair_TNS best 235.914 last 235.914 rows 27 | YOUNG: stage 0.9 h < 1 h |  |
| epyc8 | dpkit-iqf__t1-3271514 | iqf__t1 | 5_2_route | 6.2 | drt_violations best 34236 last 34236 rows 1 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1__r889141819-2501322 | kv3_hg_v1__r889141819 | 3_1_place_gp_skip_io | 0.7 | overflow best 0.1533 last 0.1533 rows 39 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-kv3_hg_v1__r8dffc461a-2369270 | kv3_hg_v1__r8dffc461a | 3_3_place_gp | 0.7 | last meaningful line 0.0 h ago (440/440 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p2-2284081 | kv3_hg_v1p2 | 3_3_place_gp | 0.7 | overflow best 0.6029 last 0.6029 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-kv3_hg_v1p3__r81da466fe-2395121 | kv3_hg_v1p3__r81da466fe | 3_3_place_gp | 0.7 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p3__r838481cd7-2498425 | kv3_hg_v1p3__r838481cd7 | 3_1_place_gp_skip_io | 0.7 | overflow best 0.2025 last 0.2025 rows 37 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-kv3_hg_v1p5-2379805 | kv3_hg_v1p5 | 3_2_place_iop | 0.7 | last meaningful line -0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p6-2313045 | kv3_hg_v1p6 | 3_3_place_gp | 0.7 | overflow best 0.6201 last 0.6201 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-kv3_hub_Eo-3754834 | kv3_hub_Eo | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (441/441 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hub_Wo-3772579 | kv3_hub_Wo | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (447/447 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v4e-2835659 | kv3_pv_v4e | 4_1_cts | 2.5 | last meaningful line 0.2 h ago (7702/7702 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc8 | dpkit-seqhost__t1-566811 | seqhost__t1 | 5_1_grt | 5.6 | last meaningful line 0.1 h ago (163/163 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_a_v1__cl67389ecd-3469483 | sle_st_a_v1 | 5_2_route | 8.9 | drt_violations best 74061 last 74061 rows 1 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-1391503 | sle_st_a_v1 | postcts_gate_FF | 7.0 | last meaningful line 0.3 h ago (42773/42773 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t25-326372 | slice_station__t25 | 5_2_route | 7.4 | last meaningful line 0.2 h ago (295/296 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl92142dac-749738 | slw_su_c | 3_5_place_dp | 1.5 | last meaningful line 0.0 h ago (134/134 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t2-2922428 | svc_lo_dsdv_svc_rs__t2 | 3_4_place_resized | 6.3 | last meaningful line 0.2 h ago (953/953 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t3-2717511 | svc_lo_dsdv_svc_rs__t3 | 3_3_place_gp | 6.4 | overflow best 0.295 last 0.3116 rows 182 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t4-1894584 | svc_lo_dsdv_svc_rs__t4 | 3_3_place_gp | 6.7 | overflow best 0.2954 last 0.4351 rows 234 | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t5-3037784 | svc_lo_dsdv_svc_rs__t5 | 3_3_place_gp | 6.3 | overflow best 0.203 last 0.2786 rows 220 | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t6-1879688 | svc_lo_dsdv_svc_rs__t6 | 3_3_place_gp | 6.7 | overflow best 0.2987 last 0.4458 rows 241 | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2946030 | svc_lo_dsdv_svc_rs_w__t1 | 3_3_place_gp | 6.3 | overflow best 0.2978 last 0.3473 rows 267 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc8 | eco2-base-3524999 | eco2-base | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-hd_mesh-3676839 | hd_mesh | 5_2_route | 9.1 | last meaningful line 0.1 h ago (286/287 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1__r88f4bfb40-3736150 | kv3_hg_v1__r88f4bfb40 | 4_1_cts | 0.3 | repair_Viol best 185 last 185 rows 95 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-kv3_hg_v1p5-3875639 | kv3_hg_v1p5 | 2_1_floorplan | 0.2 | last meaningful line 0.0 h ago (594/594 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p6-3940909 | kv3_hg_v1p6 | 2_1_floorplan | 0.1 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v1__cl42bc8b12-2374434 | kv3_hgi_v1 | 5_1_grt | 1.5 | last meaningful line 0.5 h ago (301/1307 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v2__cl2862d491-2558076 | kv3_hgi_v2 | 5_1_grt | 1.3 | last meaningful line 0.4 h ago (300/1308 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v3-3786661 | kv3_hgi_v3 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (6255/6255 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v4-3782081 | kv3_hgi_v4 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (162/162 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v7-3674681 | kv3_hgi_v7 | 4_1_cts | 0.3 | last meaningful line 0.1 h ago (6167/6167 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_C-1659075 | kv3_hub_C | 3_4_place_resized | 8.2 | last meaningful line 0.3 h ago (481/481 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v2-1975976 | kv3_pv_v2 | tt_setup_repair | 5.4 | repair_TNS best 135951 last 135951 rows 631 | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3-1630832 | kv3_pv_v3 | pregrt_ff_hold | 5.7 | repair_TNS best 38350.7 last 38350.7 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v6e-76847 | kv3_pv_v6e | pregrt_ff_hold | 3.1 | repair_TNS best 27455.5 last 27455.5 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-native59-1032838 | native59 | 5_1_grt | 6.2 | last meaningful line 0.0 h ago (155/155 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-3920551 | sle_ctl | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (91/91 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-sle_fw_v2__cl69f5e854-361840 | sle_fw_v2 | 5_1_grt | 6.6 | repair_TNS best 193103 last 193103 rows 2 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc9 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-3275677 | sle_hc0 | 5_1_grt | 7.5 | last meaningful line 0.1 h ago (2075/2109 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-98755 | sle_hc2 | postcts_gate_TT | 6.8 | last meaningful line 0.0 h ago (830/830 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-sle_sc_v1__cl115da35f-3391247 | sle_sc_v1 | postcts_gate_FF | 7.4 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-sle_st_a_v2__pv4242de79-569615 | sle_st_a_v2 | 5_2_route | 6.5 | drt_violations best 1988 last 1988 rows 7 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc9 | dpkit-slice_station__t37-3303931 | slice_station__t37 | 5_2_route | 7.4 | drt_violations best 31320 last 31320 rows 1 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc9 | dpkit-slice_station__t50__cl39451317-2145825 | slice_station__t50 | 6_report | 8.0 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2543606 | slw_fe_v1 | 5_1_grt | 7.8 | last meaningful line 0.2 h ago (306/1313 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-345438 | slw_fw_v1 | 5_1_grt | 6.6 | last meaningful line 0.1 h ago (2058/2092 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc9 | dpkit-slw_hc2__cla3497502__cl16607c7a-4053792 | slw_hc2 | synth_odb_v | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_hc3__clccfc3e6b__pvcca9ff41-1682827 | slw_hc3 | 5_3_fillcell | 8.2 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v2__cl9f076a5c-647246 | slw_st_a_v2 | 5_2_route | 6.4 | last meaningful line 0.1 h ago (284/285 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-124233 | slw_st_b_v1 | postcts_gate_TT | 8.8 | last meaningful line 0.0 h ago (92167/92167 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-2623449 | slw_st_b_v1 | hold_after_tt | 7.7 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_l1__clcc9d0155-2238445 | slw_su_l1 | 5_2_route | 5.2 | drt_violations best 132412 last 132412 rows 1 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | so_3975094_ff_45188 | so_3975094_ff_45188 | signoff | 0.1 |  | NO-DATA: empty log |  |
| epyc9 | so_3975094_tt_45188 | so_3975094_tt_45188 | signoff | 0.1 |  | NO-DATA: empty log |  |
| intel1 | dpkit-cbx_q10__cl94a12200_h-2849461 | cbx_q10 | hat_gate_after_TT | 4.4 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-kv3_pve-1374605 | kv3_pve | 5_1_grt | 8.0 | last meaningful line 1.5 h ago (274/1283 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel1 | dpkit-ot_s81sl_leaf__t32-789783 | ot_s81sl_leaf__t32 | 5_1_grt | 5.9 | last meaningful line 0.8 h ago (283/1292 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel1 | dpkit-sle_fw_v1__cl9d029624-1144535 | sle_fw_v1 | 4_1_cts | 5.7 | last meaningful line 0.3 h ago (5951/5951 lines) | YOUNG: evidence 5.6 h < 7.5 h |  |
| intel1 | dpkit-sle_hc0__cl05696ed1-1959611 | sle_hc0 | 5_1_grt | 8.9 | last meaningful line 0.0 h ago (151/151 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-2008799 | sle_hc2 | 5_1_grt | 8.9 | last meaningful line 0.0 h ago (150/150 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-sle_st_a_v1__cl67389ecd-2483051 | sle_st_a_v1 | 5_2_route | 7.4 | last meaningful line 0.3 h ago (278/279 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel1 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-1519278 | sle_st_a_v1 | 5_2_route | 9.0 | drt_violations best 72181 last 72181 rows 1 | YOUNG: evidence 3.2 h < 7.5 h |  |
| intel1 | dpkit-sle_stm_v1__cl27746664-2057341 | sle_stm_v1 | postcts_gate_TT | 8.9 | last meaningful line 0.1 h ago (1722/1722 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel1 | dpkit-sle_stm_v1__cl27746664-2485754 | sle_stm_v1 | 5_1_grt | 7.4 | last meaningful line 0.0 h ago (191/191 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel1 | dpkit-sle_su_c-4004536 | sle_su_c | 4_1_cts | 1.4 | last meaningful line 0.1 h ago (9122/9122 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t22-2264347 | slice_station__t22 | 5_2_route | 7.5 | drt_violations best 22181 last 22181 rows 1 | YOUNG: evidence 4.3 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t24__cl66b71008-3773638 | slice_station__t24 | abstract_exact | 6.6 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t29__cl2e5c855a-2272947 | slice_station__t29 | 6_report | 7.5 | last meaningful line 0.0 h ago (21/21 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t52-3789341 | slice_station__t52 | postcts_gate_FF | 6.6 | last meaningful line 0.0 h ago (1378/1378 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t6__cl0755c26e-1693116 | slice_station__t6 | abstract_exact | 7.8 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3340269 | slw_fe_v1 | 4_1_cts | 4.1 | last meaningful line 0.3 h ago (9011/9011 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| intel1 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-3893617 | slw_st_a_v1 | postcts_gate_FF | 6.5 | last meaningful line -0.0 h ago (38815/38815 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel1 | dpkit-slw_st_a_v2__clf4365a62-3365325 | slw_st_a_v2 | 5_2_route | 6.8 | last meaningful line 0.2 h ago (273/274 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel1 | kvtls-cts-kv3_pve.place-3834703 | kvtls-cts-kv3_pve.place | 4_1_cts | 3.9 | last meaningful line 1.5 h ago (6868/6868 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| intel2 | dpkit-cbn_q01__clab6e67f2-3327436 | cbn_q01 | tt_setup_repair | 2.1 | repair_TNS best 431700 last 431700 rows 218 | YOUNG: stage 0.4 h < 1 h |  |
| intel2 | dpkit-cbn_q01__clab6e67f2-3446169 | cbn_q01 | 5_1_grt | 5.7 | last meaningful line 0.1 h ago (159/159 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg-1264677 | kv3_hg | 3_4_place_resized | 1.0 | last meaningful line 0.0 h ago (248/248 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_hgi_v1__cl141fc26e-685746 | kv3_hgi_v1 | pregrt_ff_hold | 1.1 | last meaningful line 0.0 h ago (120/120 lines) | YOUNG: evidence 0.1 h < 2.5 h |  |
| intel2 | dpkit-kv3_hgi_v5-320188 | kv3_hgi_v5 | 4_1_cts | 1.3 | last meaningful line 0.0 h ago (6569/6569 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | dpkit-kv3_hgi_v8-693418 | kv3_hgi_v8 | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (6402/6402 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v2n-4105874 | kv3_pv_v2n | tt_setup_repair | 6.3 | repair_TNS best 1712.41 last 1712.41 rows 513 | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v4n-1218067 | kv3_pv_v4n | 3_1_place_gp_skip_io | 0.3 | last meaningful line 0.0 h ago (21/21 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v6n-853343 | kv3_pv_v6n | 2_3_floorplan_tapcell | 0.3 | last meaningful line -0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v6ne-2580796 | kv3_pv_v6ne | 5_1_grt | 5.1 | last meaningful line 0.0 h ago (160/160 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v8-3662875 | kv3_pv_v8 | 5_1_grt | 4.4 | last meaningful line 0.1 h ago (286/288 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | dpkit-serdes__t14-1602798 | serdes__t14 | 3_1_place_gp_skip_io | 0.9 | overflow best 0.9382 last 0.9397 rows 21 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-sle_fw_v1__clf58b4dfb-2042900 | sle_fw_v1 | 5_1_grt | 6.0 | last meaningful line 0.2 h ago (158/158 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-345626 | sle_st_b_v1 | 4_1_cts | 1.3 | last meaningful line 0.1 h ago (9473/9473 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | dpkit-slw_st_a_v1__clb036e152-2991832 | slw_st_a_v1 | 5_2_route | 6.5 | last meaningful line 0.2 h ago (279/280 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-2240295 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_5_place_dp | 7.9 | last meaningful line 5.5 h ago (49/49 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-2633201 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_5_place_dp | 5.1 | last meaningful line 3.3 h ago (46/46 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-2254033 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 7.9 | last meaningful line 5.3 h ago (49/49 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl4ea58a5c__r8afe1e027-3699885 | kv3_pc_v1 | 1_2_yosys | 0.1 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2691948 | col_h9_r1__t1 | pregrt_ff_hold | 6.7 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc2 | dpkit-serdes__t12-3361968 | serdes__t12 | 4_1_cts | 0.8 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-cbf_q11-684063 | cbf_q11 | 5_2_route | 9.5 | drt_violations best 1298 last 3633 rows 19 | before-window best 24096, window best 1298 | PROGRESS: drt_violations improved 94.6 % in window |  |
| epyc7 | dpkit-slw_su_l1__cla2a78701-3872349 | slw_su_l1 | 5_1_grt | 8.2 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-slw_su_l1__cla2a78701-4108710 | slw_su_l1 | 5_2_route | 8.9 | drt_violations best 38 last 47 rows 49 | before-window best 140273, window best 38 | PROGRESS: drt_violations improved 100.0 % in window |  |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | drt | 6.5 | last meaningful line 5.6 h ago (1421/1421 lines) | PROGRESS: log still growing |  |
