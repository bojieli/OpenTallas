# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-01 11:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 6, 'GRT-LABEL': 26, 'YOUNG': 195, 'NO-DATA': 7, 'EXCLUDED': 2, 'KEEP': 1, 'PROGRESS': 17}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2700257 | col_h9_r1__t1 | pregrt_ff_hold | 8.2 | repair_TNS best 2081.55 last 2081.55 rows 1 | before-window best 2081.55, window best 2081.55 | NO-PROGRESS: repair_TNS best 2081.55 vs 2081.55 before window: < 2 % in 2 h | REPORT-ONLY: lane-own kit (S81-COLROUTE-CONG decid |
| epyc10 | drdfull_full5_qc_7b32_drt | drdfull_full5_qc_7b32_drt | drt | 8.7 | last meaningful line 8.3 h ago (1436/1436 lines) | NO-PROGRESS: no new non-iteration log line for 8.3 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| epyc13 | dpkit-cbn_q00__cld7bf7197-1901755 | cbn_q00 | 5_1_grt | 10.8 | repair_TNS best 36568.9 last 36568.9 rows 1 | before-window best 36568.9, window best 36568.9 | NO-PROGRESS: repair_TNS best 36568.9 vs 36568.9 before window: < 2 % in 6 h | CANCELLED |
| epyc2 | dpkit-serdes__t12-3391114 | serdes__t12 | 5_1_grt | 12.0 | repair_Viol best 761 last 761 rows 29 | before-window best 761, window best 761 | NO-PROGRESS: repair_Viol best 761 vs 761 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| epyc8 | dpkit-cbx_q10__cl89936551_h-2049729 | cbx_q10 | 5_1_grt | 10.2 | repair_TNS best 401169 last 401169 rows 8 | before-window best 408640, window best 401169 | NO-PROGRESS: repair_TNS best 401169 vs 408640 before window: < 2 % in 6 h | REPORTED (cancel next pass) |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | drt | 10.0 | last meaningful line 9.1 h ago (1421/1421 lines) | NO-PROGRESS: no new non-iteration log line for 9.1 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| epyc10 | dpkit-ot_s81sl_leaf__t44__clf4ea6d4b-1241315 | ot_s81sl_leaf__t44 | 5_1_grt | 6.3 | grt rounds 2 overflow 5:35145 -> 10:18071 | GRT-LABEL: DESIGN-FAIL: overflow 18071 at round 10 > 1000 |  |
| epyc13 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-3270137 | col_h10_r1__t1 | 5_1_grt | 9.8 | grt rounds 3 overflow 5:24473 -> 10:17586 -> 15:15675 | GRT-LABEL: DESIGN-FAIL: overflow 17586 at round 10 > 1000 |  |
| epyc13 | dpkit-hd_lep0N-701141 | hd_lep0N | 5_1_grt | 11.7 | grt rounds 1 overflow 5:50228 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc13 | dpkit-ot_s81sl_leaf__t42-3003862 | ot_s81sl_leaf__t42 | 5_1_grt | 4.0 | grt rounds 2 overflow 5:25920 -> 10:16522 | GRT-LABEL: DESIGN-FAIL: overflow 16522 at round 10 > 1000 |  |
| epyc2 | dpkit-cbn_q01__cld9ff4c40-978174 | cbn_q01 | 5_1_grt | 10.5 | grt rounds 2 overflow 5:1235 -> 10:1138 | GRT-LABEL: DESIGN-FAIL: overflow 1138 at round 10 > 1000 |  |
| epyc2 | dpkit-coll_core-40999 | coll_core | 5_1_grt | 7.4 | grt rounds 2 overflow 5:21932 -> 10:6593 | GRT-LABEL: DESIGN-FAIL: overflow 6593 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hgi_v6-3609559 | kv3_hgi_v6 | 5_1_grt | 4.0 | grt rounds 2 overflow 5:47474 -> 10:35975 | GRT-LABEL: DESIGN-FAIL: overflow 35975 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_pv_v4-1135541 | kv3_pv_v4 | 5_1_grt | 10.3 | grt rounds 2 overflow 5:40405 -> 10:39218 | GRT-LABEL: DESIGN-FAIL: overflow 39218 at round 10 > 1000 |  |
| epyc7 | dpkit-cbf_q00__cl1b5a6458-4009098 | cbf_q00 | 5_1_grt | 11.6 | grt rounds 2 overflow 5:19155 -> 10:1237 | GRT-LABEL: DESIGN-FAIL: overflow 1237 at round 10 > 1000 |  |
| epyc7 | dpkit-cbf_q00_s2-2059161 | cbf_q00_s2 | 5_1_grt | 10.5 | grt rounds 2 overflow 5:92429 -> 10:38922 | GRT-LABEL: DESIGN-FAIL: overflow 38922 at round 10 > 1000 |  |
| epyc7 | dpkit-cbf_q11-492500 | cbf_q11 | 5_1_grt | 11.3 | grt rounds 2 overflow 5:10912 -> 10:3118 | GRT-LABEL: DESIGN-FAIL: overflow 3118 at round 10 > 1000 |  |
| epyc7 | dpkit-serdes__t13-2563980 | serdes__t13 | 5_1_grt | 7.6 | grt rounds 6 overflow 5:28464 -> 10:23057 -> 15:18392 -> 20:15455 -> 25:12814 -> 30:6989 | GRT-LABEL: DESIGN-FAIL: overflow 23057 at round 10 > 1000 |  |
| epyc7 | dpkit-serdes__t14-2622961 | serdes__t14 | 5_1_grt | 7.6 | grt rounds 6 overflow 5:13904 -> 10:6479 -> 15:3356 -> 20:2552 -> 25:1784 -> 30:912 | GRT-LABEL: DESIGN-FAIL: overflow 6479 at round 10 > 1000 |  |
| epyc7 | dpkit-serdes__t4-2810476 | serdes__t4 | 5_1_grt | 7.5 | grt rounds 6 overflow 5:23660 -> 10:9011 -> 15:5992 -> 20:4497 -> 25:2651 -> 30:704 | GRT-LABEL: DESIGN-FAIL: overflow 9011 at round 10 > 1000 |  |
| epyc9 | dpkit-cbn_q11__cl5cc92dfe-1662867 | cbn_q11 | 5_1_grt | 11.7 | grt rounds 2 overflow 5:3980 -> 10:1418 | GRT-LABEL: DESIGN-FAIL: overflow 1418 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hg_v1p3__r838481cd7-3131396 | kv3_hg_v1p3__r838481cd7 | 5_1_grt | 11.0 | grt rounds 2 overflow 5:71256 -> 10:50100 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-kv3_hgi-4183315 | kv3_hgi | 5_1_grt | 3.4 | grt rounds 2 overflow 5:21543 -> 10:15781 | GRT-LABEL: DESIGN-FAIL: overflow 15781 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v2__cl2862d491-2558076 | kv3_hgi_v2 | 5_1_grt | 4.8 | grt rounds 2 overflow 5:20748 -> 10:14643 | GRT-LABEL: DESIGN-FAIL: overflow 14643 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v4-3782081 | kv3_hgi_v4 | 5_1_grt | 3.7 | grt rounds 2 overflow 5:27273 -> 10:17536 | GRT-LABEL: DESIGN-FAIL: overflow 17536 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v7-3674681 | kv3_hgi_v7 | 5_1_grt | 3.8 | grt rounds 1 overflow 5:47073 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-kv3_pv_v6e-76847 | kv3_pv_v6e | 5_1_grt | 6.6 | grt rounds 2 overflow 5:58887 -> 10:45596 | GRT-LABEL: DESIGN-FAIL: overflow 45596 at round 10 > 1000 |  |
| intel1 | dpkit-kv3_pv-3650440 | kv3_pv | 5_1_grt | 10.1 | grt rounds 2 overflow 5:63613 -> 10:54774 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| intel1 | dpkit-kv3_pve-1374605 | kv3_pve | 5_1_grt | 11.5 | grt rounds 2 overflow 5:85411 -> 10:50441 | GRT-LABEL: DESIGN-FAIL: overflow 50441 at round 10 > 1000 |  |
| intel2 | dpkit-cbn_q01__clab6e67f2-3446169 | cbn_q01 | 5_1_grt | 9.2 | grt rounds 2 overflow 5:1867 -> 10:1744 | GRT-LABEL: DESIGN-FAIL: overflow 1744 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_pv_v6ne-2580796 | kv3_pv_v6ne | 5_1_grt | 8.6 | grt rounds 2 overflow 5:77102 -> 10:41145 | GRT-LABEL: DESIGN-FAIL: overflow 41145 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_pv_v8-3662875 | kv3_pv_v8 | 5_1_grt | 7.9 | grt rounds 2 overflow 5:55716 -> 10:38318 | GRT-LABEL: DESIGN-FAIL: overflow 38318 at round 10 > 1000 |  |
| epyc10 | dpkit-cbf_q01-3164917 | cbf_q01 | 5_2_route | 7.9 | last meaningful line 0.2 h ago (287/288 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | dpkit-cbf_q01_s2-1831865 | cbf_q01_s2 | 5_2_route | 8.8 | last meaningful line 0.2 h ago (287/288 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | dpkit-cbf_q01_s2-916898 | cbf_q01_s2 | 5_2_route | 6.5 | last meaningful line 0.0 h ago (148/148 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q01__cldd6ea846-749974 | cbn_q01 | 5_2_route | 9.7 | last meaningful line 0.1 h ago (289/290 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q11__cl49ae4555-3097030 | cbn_q11 | 5_2_route | 7.9 | last meaningful line 0.2 h ago (292/293 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t1-2082364 | dsdv_slice_c1x_C__t1 | 1_1_yosys_canonicalize | 2.4 | last meaningful line 1.0 h ago (130/130 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t10-1713821 | dsdv_slice_c1x_C__t10 | 1_2_yosys | 2.7 | last meaningful line 0.0 h ago (418/418 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t3-2483184 | dsdv_slice_c1x_C__t3 | 1_1_yosys_canonicalize | 2.2 | last meaningful line 1.0 h ago (134/134 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t4-2960211 | dsdv_slice_c1x_C__t4 | 1_1_yosys_canonicalize | 1.8 | last meaningful line 0.5 h ago (127/127 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t5-2484344 | dsdv_slice_c1x_C__t5 | 1_1_yosys_canonicalize | 2.2 | last meaningful line 1.0 h ago (132/132 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t7-2252237 | dsdv_slice_c1x_C__t7 | 1_1_yosys_canonicalize | 2.3 | last meaningful line 1.0 h ago (132/132 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t8-2963856 | dsdv_slice_c1x_C__t8 | 1_1_yosys_canonicalize | 1.8 | last meaningful line 0.5 h ago (130/130 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t9-2252328 | dsdv_slice_c1x_C__t9 | 1_1_yosys_canonicalize | 2.3 | last meaningful line 1.0 h ago (132/132 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c3x_C__t1-918321 | dsdv_slice_c3x_C__t1 | 3_1_place_gp_skip_io | 3.3 | overflow best 0.2147 last 0.2165 rows 43 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_kv512_C__t1-288203 | dsdv_slice_kv512_C__t1 | 3_5_place_dp | 3.8 | last meaningful line 1.5 h ago (46/46 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-1712908 | dsdv_slice_lepe_nh_mus_C__t1 | synth_odb_v | 2.7 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mu_C__t1-1824105 | dsdv_slice_lepw_mu_C__t1 | 2_1_floorplan | 2.6 | last meaningful line 0.0 h ago (29/29 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mus_C__t1-1464717 | dsdv_slice_lepw_mus_C__t1 | 1_2_yosys | 2.8 | last meaningful line 0.0 h ago (418/418 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v2ne-2539065 | kv3_pv_v2ne | 5_1_grt | 8.2 | last meaningful line 1.5 h ago (280/1289 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t16-1244302 | ot_s81sl_leaf__t16 | 5_1_grt | 6.3 | last meaningful line 0.2 h ago (283/1293 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-1200144 | ot_s81sl_leaf__t24 | 3_3_place_gp | 0.6 | overflow best 0.2486 last 0.2486 rows 41 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-405166 | ot_s81sl_leaf__t24 | 5_2_route | 9.9 | drt_violations best 126848 last 126848 rows 1 | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t52-1841373 | ot_s81sl_leaf__t52 | 5_1_grt | 5.8 | last meaningful line 1.3 h ago (283/1293 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-3104691 | sle_hc0 | 5_1_grt | 7.9 | last meaningful line 0.0 h ago (2045/2049 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-127165 | sle_hc2 | postcts_gate_FF | 10.1 | last meaningful line 0.0 h ago (413/413 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t51-353325 | slice_station__t51 | 5_2_route | 9.9 | last meaningful line 0.5 h ago (294/295 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc13 | dpkit-cbf_q01-2184719 | cbf_q01 | 5_2_route | 1.8 | last meaningful line 0.2 h ago (283/284 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3390276 | col_h10_r2__t1 | 5_2_route | 9.8 | drt_violations best 28 last 28 rows 16 | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2691948 | col_h9_r1__t1 | 5_1_grt | 10.2 | last meaningful line 2.7 h ago (1282/2319 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r2__t1__cl774acf45__pv11b6518d-501177 | col_h9_r2__t1 | hat_gate_before_TT | 0.2 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-coll_core-3320511 | coll_core | 5_1_grt | 3.7 | last meaningful line 0.0 h ago (166/166 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-coll_core-3405214 | coll_core | 4_1_cts | 1.0 | last meaningful line 0.1 h ago (11791/11791 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v3e-1118560 | kv3_pv_v3e | pregrt_ff_hold | 8.0 | repair_TNS best 3745.86 last 3745.86 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc13 | dpkit-kv3_pv_v4ne-1118323 | kv3_pv_v4ne | 5_1_grt | 8.0 | last meaningful line 0.3 h ago (284/286 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v5-3688609 | kv3_pv_v5 | 3_3_place_gp | 0.8 | overflow best 0.0983 last 0.0983 rows 44 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-kv3_pve-3344636 | kv3_pve | 4_1_cts | 1.1 | last meaningful line 0.1 h ago (5831/5831 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t1-2927514 | ot_s81sl_leaf__t1 | 3_5_place_dp | 1.3 | last meaningful line 0.0 h ago (86/86 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t12-2219523 | ot_s81sl_leaf__t12 | 4_1_cts | 1.8 | last meaningful line 0.0 h ago (10217/10217 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t13-3894753 | ot_s81sl_leaf__t13 | 5_1_grt | 3.4 | last meaningful line 0.5 h ago (281/1288 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t17-2237731 | ot_s81sl_leaf__t17 | pregrt_ff_hold | 1.8 | repair_TNS best 635176 last 635176 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t2-1868698 | ot_s81sl_leaf__t2 | tt_setup_repair | 2.1 | repair_Viol best 51 last 51 rows 48 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t22-3304307 | ot_s81sl_leaf__t22 | 5_1_grt | 3.8 | last meaningful line 0.3 h ago (282/1287 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t26-3516501 | ot_s81sl_leaf__t26 | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (7695/7695 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t3-3224614 | ot_s81sl_leaf__t3 | pregrt_ff_hold | 3.8 | repair_TNS best 1.07881e+06 last 1.07881e+06 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t41-2402158 | ot_s81sl_leaf__t41 | pregrt_ff_hold | 1.7 | repair_TNS best 709424 last 709424 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t44__clf6cf8492-3949043 | ot_s81sl_leaf__t44 | 5_1_grt | 3.4 | last meaningful line 0.1 h ago (170/170 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t47-3911188 | ot_s81sl_leaf__t47 | 5_1_grt | 3.4 | last meaningful line 0.0 h ago (161/161 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t50-2956027 | ot_s81sl_leaf__t50 | tt_setup_measure | 1.3 | last meaningful line -0.0 h ago (24/24 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t54__cl706d9749-2317378 | ot_s81sl_leaf__t54 | 5_1_grt | 1.7 | last meaningful line 0.0 h ago (162/162 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t56-2871617 | ot_s81sl_leaf__t56 | 4_1_cts | 1.4 | last meaningful line 0.0 h ago (9661/9661 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t65-3277649 | ot_s81sl_leaf__t65 | 4_1_cts | 1.1 | repair_Viol best 2519 last 2519 rows 191 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t71-2860207 | ot_s81sl_leaf__t71 | tt_setup_repair | 1.4 | repair_TNS best 22953.5 last 22953.5 rows 13 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t75-3367801 | ot_s81sl_leaf__t75 | 3_5_place_dp | 1.1 | last meaningful line 0.0 h ago (88/88 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t8-3178309 | ot_s81sl_leaf__t8 | 3_5_place_dp | 1.2 | last meaningful line 0.0 h ago (103/103 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-3903224 | slw_hc3 | 3_5_place_dp | 0.7 | last meaningful line 0.0 h ago (85/85 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_l1__cla2a78701-985414 | slw_su_l1 | 5_2_route | 8.2 | drt_violations best 1 last 1 rows 49 | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc13 | drdfull_drt_s81_v2_drt | drdfull_drt_s81_v2_drt | drt | 3.2 | last meaningful line 3.0 h ago (2508/2508 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hgi_v2__cle0015330-3132492 | kv3_hgi_v2 | 5_2_route | 4.5 | last meaningful line 0.0 h ago (33/33 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-1644111 | sle_hc0 | postcts_gate_TT | 5.9 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-1570651 | sle_st_a_v2 | 5_1_grt | 1.8 | last meaningful line 0.1 h ago (1324/1899 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2751217 | slw_fe_v1 | tt_setup_repair_grt | 12.5 | repair_Violations best 6 last 24 rows 86 | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc2 | dpkit-slw_fw_v3-2843977 | slw_fw_v3 | 5_2_route | 12.4 | drt_violations best 98979 last 98979 rows 1 | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc2 | so_2945822_ff_97028 | so_2945822_ff_97028 | signoff | 0.5 |  | NO-DATA: empty log |  |
| epyc2 | so_2945822_tt_97028 | so_2945822_tt_97028 | signoff | 0.5 |  | NO-DATA: empty log |  |
| epyc2 | tiles_tiles_head_T2_t18_12 | tiles_tiles_head_T2_t18_12 | drt | 0.1 | last meaningful line 0.0 h ago (368/368 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_head_T2_t18_17 | tiles_tiles_head_T2_t18_17 | drt | 0.1 | last meaningful line 0.0 h ago (267/267 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_head_T2_t19_19 | tiles_tiles_head_T2_t19_19 | drt | 0.1 | last meaningful line 0.0 h ago (250/250 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_head_T2_t1_24 | tiles_tiles_head_T2_t1_24 | drt | 0.0 | last meaningful line 0.0 h ago (204/204 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | tiles_tiles_head_T2_t20_16 | tiles_tiles_head_T2_t20_16 | drt | 0.0 | last meaningful line 0.0 h ago (196/196 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | tiles_tiles_head_T2_t25_10 | tiles_tiles_head_T2_t25_10 | drt | 0.1 | last meaningful line 0.0 h ago (264/264 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_head_T2_t25_7 | tiles_tiles_head_T2_t25_7 | drt | 0.1 | last meaningful line 0.0 h ago (261/261 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_head_T2_t4_24 | tiles_tiles_head_T2_t4_24 | drt | 0.0 | last meaningful line 0.0 h ago (190/190 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | tiles_tiles_head_T2_t5_14 | tiles_tiles_head_T2_t5_14 | drt | 0.1 | last meaningful line 0.0 h ago (263/263 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_head_T2_t6_21 | tiles_tiles_head_T2_t6_21 | drt | 0.0 | last meaningful line 0.0 h ago (204/204 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | tiles_tiles_head_T2_t8_10 | tiles_tiles_head_T2_t8_10 | drt | 0.1 | last meaningful line 0.0 h ago (252/252 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v4e-2393748 | kv3_pv_v4e | 5_1_grt | 7.7 | last meaningful line 0.3 h ago (283/1288 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v8e-3165056 | kv3_pv_v8e | tt_setup_repair_grt | 12.0 | repair_Violations best 113 last 139 rows 151 | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t21-3470808 | ot_s81sl_leaf__t21 | 5_1_grt | 1.6 | last meaningful line 0.0 h ago (162/162 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-1287332 | ot_s81sl_leaf__t24 | 5_1_grt | 3.0 | last meaningful line 0.0 h ago (166/166 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t38-1286694 | ot_s81sl_leaf__t38 | tt_setup_repair_grt | 3.0 | repair_Remaining best 140958 last 140958 rows 174 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t40__cl86ea32b3__sid5S-90375 | ot_s81sl_leaf__t40 | 5_2_route | 3.8 | last meaningful line 0.0 h ago (150/150 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t66-1104465 | ot_s81sl_leaf__t66 | 5_1_grt | 3.1 | last meaningful line 0.2 h ago (285/1289 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t73-1106000 | ot_s81sl_leaf__t73 | 5_1_grt | 3.1 | last meaningful line 0.0 h ago (280/281 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t9-3468845 | ot_s81sl_leaf__t9 | tt_setup_repair | 1.6 | repair_Remaining best 56813 last 56813 rows 229 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-serdes__t15__cla3d02796-910600 | serdes__t15 | tt_setup_measure | 0.3 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t1__clb45db5be-2332171 | serdes__t1 | 5_1_grt | 7.7 | last meaningful line 5.2 h ago (280/1313 lines) | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t1__clfe1f0815-2810353 | serdes__t1 | 5_1_grt | 7.5 | last meaningful line 5.0 h ago (282/1318 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t3-3302972 | serdes__t3 | 5_1_grt | 7.1 | last meaningful line 4.0 h ago (284/1329 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc7 | dpkit-sle_hc0__cl05696ed1-1684369 | sle_hc0 | 5_2_route | 10.7 | drt_violations best 17747 last 17747 rows 2 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | dpkit-slw_su_l1__cla2a78701-3872349 | slw_su_l1 | 5_2_route | 11.7 | drt_violations best 37 last 43 rows 28 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | tiles_tiles_head_T2_t19_7 | tiles_tiles_head_T2_t19_7 | drt | 0.1 | last meaningful line 0.0 h ago (311/311 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_tiles_head_T2_t5_22 | tiles_tiles_head_T2_t5_22 | drt | 0.1 | last meaningful line 0.0 h ago (266/266 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_tiles_head_T2_t6_24 | tiles_tiles_head_T2_t6_24 | drt | 0.0 | last meaningful line 0.0 h ago (198/198 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | tiles_tiles_head_T2_t7_14 | tiles_tiles_head_T2_t7_14 | drt | 0.1 | last meaningful line 0.0 h ago (262/262 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | ap-render-a0b869c568ce-3187415 | ap-render-a0b869c568ce | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-138317 | col_h10_r0_p1__t1 | pregrt_ff_hold | 5.2 | repair_TNS best 92321.5 last 92321.5 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv1a6ec9c2-2360602 | col_h10_r1__t1 | 3_3_place_gp | 0.4 | overflow best 0.3716 last 0.3869 rows 27 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-3752328 | col_h10_r1__t1 | 4_2_tapbal_grt | 1.5 | last meaningful line 0.8 h ago (70/96 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv86f5e3b9-2171604 | col_h10_r1__t1 | 3_5_place_dp | 0.4 | last meaningful line 0.0 h ago (76/76 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv16277ca6-2858697 | col_h10_r2__t1 | 3_3_place_gp | 0.2 | last meaningful line 0.0 h ago (183/183 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | tt_setup_repair | 1.5 | repair_TNS best 118487 last 118487 rows 68 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11dcdcd2-2870430 | col_h9_r1__t1 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (128/128 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8aaf8508-2893581 | col_h9_r1__t1 | 2_3_floorplan_tapcell | 0.1 | last meaningful line 0.0 h ago (53/53 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_LP__t2-1061111 | dsdv_slice_lepw_mus_LP__t2 | 3_4_place_resized | 0.9 | last meaningful line 0.0 h ago (306/306 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1__r889141819-2391842 | kv3_hg_v1__r889141819 | 4_1_cts | 2.2 | last meaningful line 0.1 h ago (8035/8035 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1__r8dffc461a-2072083 | kv3_hg_v1__r8dffc461a | tt_setup_repair | 2.3 | repair_Violations best 7468 last 7468 rows 64 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-kv3_hg_v1p3__r81da466fe-2379230 | kv3_hg_v1p3__r81da466fe | tt_setup_repair | 2.2 | repair_Viol best 1012 last 1012 rows 70 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-kv3_hg_v1p3__r838481cd7-2675988 | kv3_hg_v1p3__r838481cd7 | tt_setup_repair | 2.1 | last meaningful line 0.0 h ago (93/93 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p5-2398632 | kv3_hg_v1p5 | tt_setup_repair | 2.2 | last meaningful line 0.0 h ago (436/436 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p6-2401073 | kv3_hg_v1p6 | tt_setup_repair | 2.2 | repair_TNS best 133781 last 133781 rows 5 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-kv3_hub_Eo-1873031 | kv3_hub_Eo | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (9783/9783 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hub_Wo-1725772 | kv3_hub_Wo | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (226/226 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v12e-2502632 | kv3_pv_v12e | 2_1_floorplan | 0.3 | last meaningful line 0.1 h ago (254/254 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v4e-2835659 | kv3_pv_v4e | pregrt_ff_hold | 6.0 | repair_TNS best 35306.8 last 35306.8 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t32-1132858 | ot_s81sl_leaf__t32 | 3_5_place_dp | 0.9 | last meaningful line 0.0 h ago (142/142 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-seqhost__t1-566811 | seqhost__t1 | 5_2_route | 9.1 | last meaningful line 0.2 h ago (281/282 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t13-1729507 | serdes__t13 | 3_1_place_gp_skip_io | 0.6 | overflow best 0.9978 last 0.9978 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc8 | dpkit-sle_st_a_v1__cl67389ecd-3469483 | sle_st_a_v1 | 5_2_route | 12.4 | drt_violations best 1 last 1 rows 48 | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-1391503 | sle_st_a_v1 | 5_2_route | 10.5 | drt_violations best 51 last 51 rows 14 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t25-326372 | slice_station__t25 | abstract_exact | 10.9 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2091321 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_3_place_gp | 2.3 | overflow best 0.3336 last 0.3336 rows 40 | YOUNG: stage 0.8 h < 1 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t3-2048145 | svc_hi_dsdv_svc_rs__t3 | 3_5_place_dp | 2.3 | last meaningful line 0.0 h ago (49/49 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2904017 | svc_lo_dsdv_svc_rs_w__t1 | 3_3_place_gp | 2.0 | overflow best 0.8434 last 0.8441 rows 9 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | eco2-base-2392827 | eco2-base | signoff | 0.3 | last meaningful line 0.3 h ago (3/3 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | tiles_tiles_head_T2_t18_16 | tiles_tiles_head_T2_t18_16 | drt | 0.0 | last meaningful line 0.0 h ago (192/192 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2475521 | col_h9_r0_p2__t1 | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (7545/7545 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg-820898 | kv3_hg | 5_1_grt | 2.7 | last meaningful line 0.0 h ago (168/168 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1__r88f4bfb40-3736150 | kv3_hg_v1__r88f4bfb40 | pregrt_ff_hold | 3.8 | repair_Violations best 3051 last 3051 rows 108 | YOUNG: stage 0.7 h < 1 h |  |
| epyc9 | dpkit-kv3_hg_v1p3__r838481cd7-2835277 | kv3_hg_v1p3__r838481cd7 | 3_3_place_gp | 0.9 | overflow best 0.2221 last 0.2221 rows 34 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-kv3_hgi_v1__cl42bc8b12-3096420 | kv3_hgi_v1 | 3_4_place_resized | 0.7 | last meaningful line 0.0 h ago (49/49 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v3-3786661 | kv3_hgi_v3 | 5_1_grt | 3.7 | last meaningful line 1.0 h ago (304/1312 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_C-1659075 | kv3_hub_C | 3_5_place_dp | 11.7 | last meaningful line 0.5 h ago (59/59 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v12-3127959 | kv3_pv_v12 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (235/235 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v2-1975976 | kv3_pv_v2 | pregrt_ff_hold | 8.9 | repair_TNS best 125913 last 125913 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc9 | dpkit-kv3_pv_v8e-3464342 | kv3_pv_v8e | tt_setup_repair_grt | 10.8 | repair_Violations best 113 last 139 rows 151 | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc9 | dpkit-native59-1032838 | native59 | postcts_gate_FF | 9.7 | last meaningful line 0.3 h ago (4911/4911 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-3920551 | sle_ctl | 4_1_cts | 3.6 | last meaningful line 0.5 h ago (16208/16208 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc9 | dpkit-sle_fw_v2__cl69f5e854-361840 | sle_fw_v2 | 5_1_grt | 10.1 | repair_TNS best 157922 last 157922 rows 6 | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc9 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-3275677 | sle_hc0 | 5_2_route | 11.0 | last meaningful line 0.1 h ago (291/292 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-98755 | sle_hc2 | 5_2_route | 10.3 | drt_violations best 84901 last 84901 rows 1 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | dpkit-sle_sc_v1__cl115da35f-3391247 | sle_sc_v1 | 5_2_route | 10.9 | drt_violations best 107990 last 107990 rows 1 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc9 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2543606 | slw_fe_v1 | tt_setup_repair_grt | 11.3 | repair_Violations best 6 last 24 rows 86 | YOUNG: stage 0.8 h < 1 h |  |
| epyc9 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-345438 | slw_fw_v1 | postcts_gate_TT | 10.1 | last meaningful line 0.0 h ago (1859/1859 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-slw_hc2__cla3497502__cl16607c7a-4053792 | slw_hc2 | 4_1_cts | 3.5 | last meaningful line 0.1 h ago (5454/5454 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v2__cl9f076a5c-647246 | slw_st_a_v2 | abstract_exact | 9.9 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-124233 | slw_st_b_v1 | 5_2_route | 12.3 | drt_violations best 92408 last 92408 rows 1 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-2623449 | slw_st_b_v1 | 5_2_route | 11.2 | last meaningful line 0.2 h ago (143/143 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_l1__clcc9d0155-2238445 | slw_su_l1 | 5_2_route | 8.7 | drt_violations best 3 last 3 rows 42 | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc9 | eco2-base-2901236 | eco2-base | - | 0.9 |  | NO-DATA: no log found |  |
| epyc9 | so_3620564_ff_27279 | so_3620564_ff_27279 | signoff | 0.3 |  | NO-DATA: empty log |  |
| epyc9 | so_3620564_tt_27279 | so_3620564_tt_27279 | signoff | 0.3 |  | NO-DATA: empty log |  |
| epyc9 | tiles_tiles_head_T2_t10_7 | tiles_tiles_head_T2_t10_7 | drt | 0.0 | last meaningful line 0.0 h ago (192/192 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | tiles_tiles_head_T2_t7_7 | tiles_tiles_head_T2_t7_7 | drt | 0.1 | last meaningful line 0.0 h ago (206/206 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-cbx_q10__cl94a12200_h-2849461 | cbx_q10 | 5_2_route | 7.9 | drt_violations best 32465 last 32465 rows 1 | YOUNG: evidence 2.4 h < 7.5 h |  |
| intel1 | dpkit-kv3_hg_v3-2711397 | kv3_hg_v3 | 3_3_place_gp | 1.0 | overflow best 0.6194 last 0.6272 rows 13 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-sle_fw_v1__cl9d029624-1144535 | sle_fw_v1 | 5_1_grt | 9.2 | last meaningful line 0.0 h ago (203/203 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel1 | dpkit-sle_hc0__cl05696ed1-1959611 | sle_hc0 | postcts_gate_FF | 12.4 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-2008799 | sle_hc2 | postcts_gate_FF | 12.4 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-sle_st_a_v1__cl67389ecd-2483051 | sle_st_a_v1 | 5_2_route | 10.9 | drt_violations best 15206 last 15206 rows 2 | YOUNG: evidence 4.3 h < 7.5 h |  |
| intel1 | dpkit-sle_stm_v1__cl27746664-2057341 | sle_stm_v1 | 5_2_route | 12.4 | last meaningful line 0.2 h ago (289/290 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel1 | dpkit-sle_stm_v1__cl27746664-2485754 | sle_stm_v1 | postcts_gate_FF | 10.9 | last meaningful line 0.0 h ago (1528/1528 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t52-3789341 | slice_station__t52 | 5_2_route | 10.1 | drt_violations best 27506 last 27506 rows 1 | YOUNG: evidence 3.4 h < 7.5 h |  |
| intel1 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-3893617 | slw_st_a_v1 | 5_2_route | 10.0 | drt_violations best 72383 last 72383 rows 1 | YOUNG: evidence 3.4 h < 7.5 h |  |
| intel1 | otc-2563662-18009 | 2563662 | - | 0.2 |  | NO-DATA: no log found |  |
| intel2 | dpkit-cbn_q01__clab6e67f2-3327436 | cbn_q01 | pregrt_ff_hold | 5.6 | repair_TNS best 610.435 last 610.435 rows 1 | YOUNG: evidence 1.6 h < 2.5 h |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-4024834 | col_h10_r1__t1 | 3_4_place_resized | 0.5 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvcd889288-3935878 | col_h10_r2__t1 | 3_5_place_dp | 0.5 | repair_Violations best 95 last 148 rows 29 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-73377 | col_h10_r2__t1 | 3_4_place_resized | 0.4 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv047ea3b3-113115 | col_h9_r1__t1 | 3_3_place_gp | 0.4 | overflow best 0.455 last 0.455 rows 16 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bab1162-3969399 | col_h9_r1__t1 | 3_5_place_dp | 0.5 | repair_Violations best 16858 last 16858 rows 7 | YOUNG: stage 0.0 h < 1 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv152ea348-4180581 | col_h9_r1__t1 | 3_3_place_gp | 0.4 | overflow best 0.3503 last 0.3503 rows 31 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-3906748 | col_h9_r1__t1 | 3_5_place_dp | 0.5 | repair_Violations best 830 last 830 rows 15 | YOUNG: stage 0.0 h < 1 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8ea75ee5-406507 | col_h9_r1__t1 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (124/124 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_lepe_mu_LP__t2-4130762 | dsdv_slice_lepe_mu_LP__t2 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.5142 last 0.5142 rows 29 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-dsdv_slice_lepe_nh_mus_LP__t1-4145724 | dsdv_slice_lepe_nh_mus_LP__t1 | 3_3_place_gp | 0.4 | overflow best 0.6367 last 0.6367 rows 18 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-kv3_hgi_v8-693418 | kv3_hgi_v8 | 5_1_grt | 4.6 | last meaningful line 2.0 h ago (313/1322 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel2 | dpkit-kv3_hub_Wi-279109 | kv3_hub_Wi | 3_3_place_gp | 2.5 | last meaningful line 0.2 h ago (526/526 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl23f6a148-993800 | kv3_pc_v1 | 3_5_place_dp | 3.1 | last meaningful line 0.8 h ago (66/66 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v3-1026565 | kv3_pc_v3 | 3_5_place_dp | 3.1 | last meaningful line 0.0 h ago (141/141 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v2n-4105874 | kv3_pv_v2n | pregrt_ff_hold | 9.8 | repair_TNS best 144996 last 144996 rows 1 | YOUNG: evidence 1.7 h < 2.5 h |  |
| intel2 | dpkit-kv3_pv_v4n-136608 | kv3_pv_v4n | 3_1_place_gp_skip_io | 0.3 | overflow best 0.8556 last 0.8556 rows 7 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-kv3_pv_v6n-1662989 | kv3_pv_v6n | 4_1_cts | 1.5 | repair_Viol best 3102 last 3102 rows 898 | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v7-3406547 | kv3_pv_v7 | tt_setup_repair | 2.7 | last meaningful line 0.0 h ago (78/78 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_sys_c-1658254 | kv3_sys_c | 4_1_cts | 1.5 | last meaningful line 0.0 h ago (6016/6016 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_kv_leaf__t5-3461735 | ot_s81sl_kv_leaf__t5 | 3_5_place_dp | 0.7 | last meaningful line 0.0 h ago (127/127 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t6-547706 | ot_s81sl_leaf__t6 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (1137/1137 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-serdes__t16-3953498 | serdes__t16 | synth_odb_v | 0.5 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-serdes__t2-767412 | serdes__t2 | 5_1_grt | 3.1 | last meaningful line 0.5 h ago (291/1301 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | dpkit-sle_fw_v1__clf58b4dfb-2042900 | sle_fw_v1 | 5_1_grt | 9.5 | last meaningful line 0.5 h ago (297/1929 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel2 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-345626 | sle_st_b_v1 | tt_setup_repair | 4.8 | repair_TNS best 3.758 last 3.758 rows 1550 | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel2 | dpkit-slw_st_a_v1__clb036e152-2991832 | slw_st_a_v1 | 5_2_route | 10.0 | drt_violations best 15 last 15 rows 15 | YOUNG: evidence 4.7 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-2783471 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_5_place_dp | 2.1 | last meaningful line 0.5 h ago (46/46 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-816491 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (70/70 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-2622556 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_5_place_dp | 2.1 | last meaningful line 0.3 h ago (45/45 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-829605 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 1_1_yosys_canonicalize | 0.0 | last meaningful line 0.0 h ago (437/437 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1_rs-2824801 | svc_hi_dsdv_svc_rs__t1_rs | 3_4_place_resized | 1.0 | last meaningful line 0.0 h ago (308/308 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t2_att-2837788 | svc_hi_dsdv_svc_rs__t2_att | 3_3_place_gp | 1.0 | overflow best 0.6639 last 0.6639 rows 27 | YOUNG: stage 0.3 h < 1 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-2656843 | svc_hi_dsdv_svc_rs__t3_rs | 3_5_place_dp | 2.1 | last meaningful line 1.3 h ago (47/47 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t4-2778084 | svc_hi_dsdv_svc_rs__t4 | 3_5_place_dp | 2.1 | last meaningful line 0.8 h ago (46/46 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t4_att-2630763 | svc_hi_dsdv_svc_rs__t4_att | 3_3_place_gp | 1.1 | overflow best 0.6587 last 0.6587 rows 27 | YOUNG: stage 0.3 h < 1 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t5-2646902 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 2.1 | last meaningful line 0.8 h ago (47/47 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-3518010 | svc_hi_dsdv_svc_rs__t6_rs | 3_5_place_dp | 2.0 | last meaningful line 0.8 h ago (47/47 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl4ea58a5c__r8afe1e027-1754335 | kv3_pc_v1 | 3_5_place_dp | 2.1 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-2504408 | kv3_pc_v1 | 3_5_place_dp | 1.6 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| intel2 | dpkit-col_h10_r2__t1__cl99efd374__pv4c1f67ff-3945699 | col_h10_r2__t1 | 3_5_place_dp | 0.5 |  | KEEP: col_h10_r2__t1__cl99efd374__pv4c1f67ff	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-374123 | slw_fe_v2 | 5_1_grt | 9.9 | grt_overflow best 0 last 381 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv6a7ae122-3029989 | col_h10_r1__t1 | 3_5_place_dp | 0.4 | repair_Violations best 0 last 0 rows 30 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-serdes__t13-1541219 | serdes__t13 | 4_1_cts | 1.8 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-serdes__t13-1541515 | serdes__t13 | 4_1_cts | 1.8 | repair_Violations best 0 last 0 rows 8 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-serdes__t14-1208863 | serdes__t14 | 5_1_grt | 2.2 | grt_overflow best 0 last 284 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc7 | dpkit-ot_s81sl_leaf__t15-3467508 | ot_s81sl_leaf__t15 | 5_1_grt | 1.6 | repair_TNS best 0 last 0 rows 19 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | dpkit-serdes__t12-2022557 | serdes__t12 | 5_1_grt | 7.9 | repair_TNS best 0 last 0 rows 2 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | dpkit-serdes__t2-2020346 | serdes__t2 | 5_1_grt | 7.9 | last meaningful line 6.0 h ago (280/1327 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-2520160 | sle_st_a_v2 | 5_2_route | 10.2 | drt_violations best 407 last 481 rows 20 | before-window best 74638, window best 407 | PROGRESS: drt_violations improved 99.5 % in window |  |
| epyc7 | dpkit-sle_su_l1__cl5ea486db-2050807 | sle_su_l1 | 5_2_route | 10.5 | drt_violations best 1556 last 3479 rows 19 | before-window best 106676, window best 1556 | PROGRESS: drt_violations improved 98.5 % in window |  |
| epyc8 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-2528883 | col_h9_r0_p4__t1 | pregrt_ff_hold | 6.1 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-sle_st_a_v2__pv4242de79-569615 | sle_st_a_v2 | 5_2_route | 10.0 | drt_violations best 124 last 124 rows 23 | before-window best 69538, window best 124 | PROGRESS: drt_violations improved 99.8 % in window |  |
| epyc9 | dpkit-slw_su_l1__cla2a78701-4108710 | slw_su_l1 | 5_2_route | 12.4 | drt_violations best 38 last 38 rows 54 | before-window best 641, window best 38 | PROGRESS: drt_violations improved 94.1 % in window |  |
| intel1 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-1519278 | sle_st_a_v1 | 5_2_route | 12.5 | drt_violations best 29 last 29 rows 18 | before-window best 72181, window best 29 | PROGRESS: drt_violations improved 100.0 % in window |  |
| intel1 | dpkit-sle_su_c-4004536 | sle_su_c | tt_setup_repair | 4.9 | repair_Violations best 0 last 0 rows 13 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3340269 | slw_fe_v1 | 4_1_cts | 7.6 | last meaningful line 0.0 h ago (9275/9275 lines) | PROGRESS: log still growing |  |
| intel1 | dpkit-slw_st_a_v2__clf4365a62-3365325 | slw_st_a_v2 | 5_2_route | 10.3 | drt_violations best 0 last 0 rows 9 | PROGRESS: drt_violations reached 0 |  |
