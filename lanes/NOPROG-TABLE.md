# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-01 12:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 6, 'UNSIGNABLE': 3, 'GRT-LABEL': 29, 'YOUNG': 205, 'NO-DATA': 9, 'EXCLUDED': 2, 'KEEP': 5, 'PROGRESS': 28}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | drdfull_full5_qc_7b32_drt | drdfull_full5_qc_7b32_drt | drt | 9.7 | last meaningful line 9.3 h ago (1436/1436 lines) | NO-PROGRESS: no new non-iteration log line for 9.3 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| epyc2 | dpkit-serdes__t12-3391114 | serdes__t12 | tt_setup_repair_grt | 13.0 | repair_Violations best 0 last 0 rows 13 | UNSIGNABLE: tt_setup_repair_grt.log latest setup WNS -523.62 ps (< -300, gate TT >= -42); jo | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc7 | dpkit-serdes__t1__clb45db5be-2332171 | serdes__t1 | 5_1_grt | 8.7 | last meaningful line 6.2 h ago (280/1316 lines) | NO-PROGRESS: no new non-iteration log line for 6.2 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| epyc8 | dpkit-kv3_hg_v1__r889141819-2391842 | kv3_hg_v1__r889141819 | tt_setup_repair | 3.2 | repair_Violations best 6105 last 6134 rows 92 | UNSIGNABLE: tt_setup_repair.log latest setup WNS -313.65 ps (< -300, gate TT >= -42); job ag | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc9 | dpkit-kv3_pv_v2-1975976 | kv3_pv_v2 | pregrt_ff_hold | 9.9 | repair_TNS best 125913 last 125913 rows 1 | before-window best 125913, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc9 | dpkit-sle_fw_v2__cl69f5e854-361840 | sle_fw_v2 | 5_1_grt | 11.1 | repair_TNS best 149344 last 149344 rows 2 | before-window best 150149, window best 149344 | NO-PROGRESS: repair_TNS best 149344 vs 150149 before window: < 2 % in 6 h | REPORTED (cancel next pass) |
| epyc9 | dpkit-slw_su_l1__cla2a78701-4108710 | slw_su_l1 | 5_2_route | 13.4 | drt_violations best 38 last 38 rows 54 | before-window best 38, window best 38 | NO-PROGRESS: drt_violations best 38 vs 38 before window: < 2 % in 6 h | REPORTED (cancel next pass) |
| intel2 | dpkit-kv3_pv_v2n-4105874 | kv3_pv_v2n | pregrt_ff_hold | 10.8 | repair_TNS best 144996 last 144996 rows 1 | before-window best 144996, window best 144996 | NO-PROGRESS: repair_TNS best 144996 vs 144996 before window: < 2 % in 2 h | CANCELLED |
| intel2 | dpkit-kv3_pv_v7-3406547 | kv3_pv_v7 | tt_setup_repair | 3.7 | repair_TNS best 73540.6 last 73540.6 rows 92 | UNSIGNABLE: tt_setup_repair.log latest setup WNS -517.52 ps (< -300, gate TT >= -42); job ag | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc10 | dpkit-kv3_pv_v2ne-2539065 | kv3_pv_v2ne | 5_1_grt | 9.2 | grt rounds 2 overflow 5:59949 -> 10:37334 | GRT-LABEL: DESIGN-FAIL: overflow 37334 at round 10 > 1000 |  |
| epyc13 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-3270137 | col_h10_r1__t1 | 5_1_grt | 10.8 | grt rounds 4 overflow 5:24473 -> 10:17586 -> 15:15675 -> 20:12652 | GRT-LABEL: DESIGN-FAIL: overflow 17586 at round 10 > 1000 |  |
| epyc13 | dpkit-coll_core-3320511 | coll_core | 5_1_grt | 4.7 | grt rounds 2 overflow 5:23111 -> 10:7248 | GRT-LABEL: DESIGN-FAIL: overflow 7248 at round 10 > 1000 |  |
| epyc13 | dpkit-hd_lep0N-701141 | hd_lep0N | 5_1_grt | 12.7 | grt rounds 2 overflow 5:50228 -> 10:48990 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc13 | dpkit-ot_s81sl_leaf__t22-3304307 | ot_s81sl_leaf__t22 | 5_1_grt | 4.8 | grt rounds 2 overflow 5:74159 -> 10:58449 | GRT-LABEL: DESIGN-FAIL: overflow 58449 at round 10 > 1000 |  |
| epyc13 | dpkit-ot_s81sl_leaf__t42-3003862 | ot_s81sl_leaf__t42 | 5_1_grt | 5.0 | grt rounds 2 overflow 5:25920 -> 10:16522 | GRT-LABEL: DESIGN-FAIL: overflow 16522 at round 10 > 1000 |  |
| epyc2 | dpkit-cbn_q01__cld9ff4c40-978174 | cbn_q01 | 5_1_grt | 11.5 | grt rounds 2 overflow 5:1235 -> 10:1138 | GRT-LABEL: DESIGN-FAIL: overflow 1138 at round 10 > 1000 |  |
| epyc2 | dpkit-coll_core-40999 | coll_core | 5_1_grt | 8.4 | grt rounds 2 overflow 5:10681 -> 10:7211 | GRT-LABEL: DESIGN-FAIL: overflow 7211 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hgi_v6-3609559 | kv3_hgi_v6 | 5_1_grt | 5.0 | grt rounds 2 overflow 5:47474 -> 10:35975 | GRT-LABEL: DESIGN-FAIL: overflow 35975 at round 10 > 1000 |  |
| epyc7 | dpkit-cbf_q00__cl1b5a6458-4009098 | cbf_q00 | 5_1_grt | 12.6 | grt rounds 2 overflow 5:19155 -> 10:1237 | GRT-LABEL: DESIGN-FAIL: overflow 1237 at round 10 > 1000 |  |
| epyc7 | dpkit-cbf_q00_s2-2059161 | cbf_q00_s2 | 5_1_grt | 11.5 | grt rounds 2 overflow 5:92429 -> 10:38922 | GRT-LABEL: DESIGN-FAIL: overflow 38922 at round 10 > 1000 |  |
| epyc7 | dpkit-cbf_q11-492500 | cbf_q11 | 5_1_grt | 12.3 | grt rounds 2 overflow 5:10912 -> 10:3118 | GRT-LABEL: DESIGN-FAIL: overflow 3118 at round 10 > 1000 |  |
| epyc7 | dpkit-serdes__t13-2563980 | serdes__t13 | 5_1_grt | 8.6 | grt rounds 6 overflow 5:28464 -> 10:23057 -> 15:18392 -> 20:15455 -> 25:12814 -> 30:6989 | GRT-LABEL: DESIGN-FAIL: overflow 23057 at round 10 > 1000 |  |
| epyc7 | dpkit-serdes__t14-2622961 | serdes__t14 | 5_1_grt | 8.6 | grt rounds 6 overflow 5:13904 -> 10:6479 -> 15:3356 -> 20:2552 -> 25:1784 -> 30:912 | GRT-LABEL: DESIGN-FAIL: overflow 6479 at round 10 > 1000 |  |
| epyc7 | dpkit-serdes__t15__cla3d02796-910600 | serdes__t15 | 5_1_grt | 1.3 | grt rounds 2 overflow 5:30323 -> 10:8448 | GRT-LABEL: DESIGN-FAIL: overflow 8448 at round 10 > 1000 |  |
| epyc7 | dpkit-serdes__t4-2810476 | serdes__t4 | 5_1_grt | 8.5 | grt rounds 6 overflow 5:23660 -> 10:9011 -> 15:5992 -> 20:4497 -> 25:2651 -> 30:704 | GRT-LABEL: DESIGN-FAIL: overflow 9011 at round 10 > 1000 |  |
| epyc9 | dpkit-cbn_q11__cl5cc92dfe-1662867 | cbn_q11 | 5_1_grt | 12.7 | grt rounds 2 overflow 5:3980 -> 10:1418 | GRT-LABEL: DESIGN-FAIL: overflow 1418 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hg_v1p3__r838481cd7-3131396 | kv3_hg_v1p3__r838481cd7 | 5_1_grt | 12.0 | grt rounds 2 overflow 5:71256 -> 10:50100 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-kv3_hgi-4183315 | kv3_hgi | 5_1_grt | 4.4 | grt rounds 2 overflow 5:21543 -> 10:15781 | GRT-LABEL: DESIGN-FAIL: overflow 15781 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v2__cl2862d491-2558076 | kv3_hgi_v2 | 5_1_grt | 5.8 | grt rounds 2 overflow 5:20748 -> 10:14643 | GRT-LABEL: DESIGN-FAIL: overflow 14643 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v3-3786661 | kv3_hgi_v3 | 5_1_grt | 4.7 | grt rounds 2 overflow 5:54753 -> 10:24649 | GRT-LABEL: DESIGN-FAIL: overflow 24649 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v4-3782081 | kv3_hgi_v4 | 5_1_grt | 4.7 | grt rounds 2 overflow 5:27273 -> 10:17536 | GRT-LABEL: DESIGN-FAIL: overflow 17536 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v7-3674681 | kv3_hgi_v7 | 5_1_grt | 4.8 | grt rounds 2 overflow 5:47073 -> 10:41220 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-kv3_pv_v6e-76847 | kv3_pv_v6e | 5_1_grt | 7.6 | grt rounds 2 overflow 5:58887 -> 10:45596 | GRT-LABEL: DESIGN-FAIL: overflow 45596 at round 10 > 1000 |  |
| intel1 | dpkit-kv3_pv-664116 | kv3_pv | 5_1_grt | 0.8 | grt rounds 2 overflow 5:63613 -> 10:54774 | GRT-LABEL: DESIGN-FAIL: overflow 54774 at round 10 > 1000 |  |
| intel1 | dpkit-kv3_pve-854008 | kv3_pve | 5_1_grt | 0.8 | grt rounds 2 overflow 5:85411 -> 10:50441 | GRT-LABEL: DESIGN-FAIL: overflow 50441 at round 10 > 1000 |  |
| intel2 | dpkit-cbn_q01__clab6e67f2-3327436 | cbn_q01 | 5_1_grt | 6.6 | grt rounds 2 overflow 5:2201 -> 10:1873 | GRT-LABEL: DESIGN-FAIL: overflow 1873 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_pv_v6ne-2580796 | kv3_pv_v6ne | 5_1_grt | 9.6 | grt rounds 2 overflow 5:77102 -> 10:41145 | GRT-LABEL: DESIGN-FAIL: overflow 41145 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_pv_v8-3662875 | kv3_pv_v8 | 5_1_grt | 8.9 | grt rounds 2 overflow 5:55716 -> 10:38318 | GRT-LABEL: DESIGN-FAIL: overflow 38318 at round 10 > 1000 |  |
| epyc10 | dpkit-cbf_q01_s2-1831865 | cbf_q01_s2 | 5_2_route | 9.8 | last meaningful line 0.3 h ago (295/296 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc10 | dpkit-cbf_q01_s2-916898 | cbf_q01_s2 | 5_2_route | 7.5 | last meaningful line 0.3 h ago (283/284 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q01__cldd6ea846-749974 | cbn_q01 | 5_2_route | 10.7 | drt_violations best 129772 last 129772 rows 1 | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2700257 | col_h9_r1__t1 | 3_3_place_gp | 9.2 | last meaningful line 0.0 h ago (227/227 lines) | YOUNG: evidence 0.0 h < 6 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t1-2082364 | dsdv_slice_c1x_C__t1 | 3_1_place_gp_skip_io | 3.4 | overflow best 0.2873 last 0.2873 rows 39 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t10-1713821 | dsdv_slice_c1x_C__t10 | 3_3_place_gp | 3.7 | last meaningful line 0.2 h ago (63/63 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t3-2483184 | dsdv_slice_c1x_C__t3 | 3_1_place_gp_skip_io | 3.2 | overflow best 0.2166 last 0.2166 rows 42 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t4-2960211 | dsdv_slice_c1x_C__t4 | 2_1_floorplan | 2.8 | last meaningful line 0.0 h ago (101/101 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t5-2484344 | dsdv_slice_c1x_C__t5 | 3_1_place_gp_skip_io | 3.2 | overflow best 0.4666 last 0.4666 rows 34 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t6-2683532 | dsdv_slice_c1x_C__t6 | sdc_lint | 0.9 | last meaningful line 0.9 h ago (1/1 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t7-2252237 | dsdv_slice_c1x_C__t7 | 3_3_place_gp | 3.3 | last meaningful line 0.0 h ago (59/59 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t8-2963856 | dsdv_slice_c1x_C__t8 | 1_2_yosys | 2.8 | last meaningful line 0.0 h ago (149/149 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t9-2252328 | dsdv_slice_c1x_C__t9 | 3_1_place_gp_skip_io | 3.3 | overflow best 0.5005 last 0.5005 rows 34 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_c3x_C__t1-918321 | dsdv_slice_c3x_C__t1 | 3_5_place_dp | 4.3 | last meaningful line 0.0 h ago (48/48 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_kv512_C__t1-288203 | dsdv_slice_kv512_C__t1 | 3_5_place_dp | 4.8 | last meaningful line 2.5 h ago (46/46 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepe_mu_C__t1-2401923 | dsdv_slice_lepe_mu_C__t1 | sdc_lint | 1.0 | last meaningful line 1.0 h ago (1/1 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mu_C__t1-1824105 | dsdv_slice_lepw_mu_C__t1 | 3_3_place_gp | 3.6 | last meaningful line 0.2 h ago (233/233 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mus_C__t1-1464717 | dsdv_slice_lepw_mus_C__t1 | 3_3_place_gp | 3.8 | overflow best 0.724 last 0.8565 rows 8 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t16-1244302 | ot_s81sl_leaf__t16 | postcts_gate_TT | 7.3 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-405166 | ot_s81sl_leaf__t24 | 5_2_route | 10.9 | drt_violations best 126848 last 126848 rows 1 | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t44__clf4ea6d4b-1241315 | ot_s81sl_leaf__t44 | hat_gate_before_FF | 7.3 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t58-4010146 | ot_s81sl_leaf__t58 | 3_1_place_gp_skip_io | 0.1 | overflow best 0.7592 last 0.7592 rows 22 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-3104691 | sle_hc0 | postcts_gate_TT | 8.9 | last meaningful line 0.0 h ago (793/793 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-127165 | sle_hc2 | 5_2_route | 11.1 | last meaningful line 0.1 h ago (156/156 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t51-353325 | slice_station__t51 | 5_2_route | 10.9 | drt_violations best 83488 last 83488 rows 1 | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-374123 | slw_fe_v2 | hat_gate_after_TT | 10.9 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-cbf_q01-2184719 | cbf_q01 | 5_2_route | 2.8 | drt_violations best 94243 last 94243 rows 1 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3390276 | col_h10_r2__t1 | 5_2_route | 10.8 | drt_violations best 5 last 5 rows 30 | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2691948 | col_h9_r1__t1 | 5_1_grt | 11.2 | last meaningful line 3.7 h ago (1282/2325 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r2__t1__cl774acf45__pv11b6518d-501177 | col_h9_r2__t1 | 5_2_route | 1.2 | last meaningful line 0.1 h ago (1282/1283 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-coll_core-3405214 | coll_core | 4_1_cts | 2.0 | last meaningful line 0.0 h ago (12001/12001 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hub_Wi-1576005 | kv3_hub_Wi | 2_1_floorplan | 0.4 | repair_Viol best 2734 last 2734 rows 755 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-kv3_pv_v1e-2040472 | kv3_pv_v1e | 2_1_floorplan | 0.1 | repair_Viol best 131 last 131 rows 26 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | dpkit-kv3_pv_v3e-1118560 | kv3_pv_v3e | pregrt_ff_hold | 9.0 | repair_TNS best 119591 last 119591 rows 1 | YOUNG: evidence 1.9 h < 2.5 h |  |
| epyc13 | dpkit-kv3_pv_v4n-2031979 | kv3_pv_v4n | 2_1_floorplan | 0.1 | repair_Viol best 133 last 133 rows 87 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | dpkit-kv3_pv_v4ne-1118323 | kv3_pv_v4ne | 5_1_grt | 9.0 | last meaningful line 1.3 h ago (284/1292 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pve-1608038 | kv3_pve | 3_1_place_gp_skip_io | 0.4 | overflow best 0.0987 last 0.0987 rows 45 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-kv3_pve-2012973 | kv3_pve | 2_2_floorplan_macro | 0.1 | last meaningful line 0.0 h ago (70/70 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t12-2219523 | ot_s81sl_leaf__t12 | pregrt_ff_hold | 2.8 | repair_TNS best 1.04828e+06 last 1.04828e+06 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t17-2237731 | ot_s81sl_leaf__t17 | 5_1_grt | 2.8 | last meaningful line 0.0 h ago (281/282 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t2-1868698 | ot_s81sl_leaf__t2 | pregrt_ff_hold | 3.1 | repair_TNS best 745325 last 745325 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t23-1239201 | ot_s81sl_leaf__t23 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (296/296 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t24__cl2456157b-1222554 | ot_s81sl_leaf__t24 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (6642/6642 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t26-3516501 | ot_s81sl_leaf__t26 | pregrt_ff_hold | 2.0 | repair_Violations best 108 last 108 rows 97 | YOUNG: stage 0.8 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t3-3224614 | ot_s81sl_leaf__t3 | pregrt_ff_hold | 4.8 | repair_TNS best 1.07881e+06 last 1.07881e+06 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t41-2402158 | ot_s81sl_leaf__t41 | 5_1_grt | 2.7 | last meaningful line 0.2 h ago (279/1284 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t44__clf6cf8492-3949043 | ot_s81sl_leaf__t44 | 5_1_grt | 4.4 | last meaningful line 1.0 h ago (282/1292 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t47-3911188 | ot_s81sl_leaf__t47 | 5_1_grt | 4.4 | last meaningful line 0.7 h ago (283/1293 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t5-1075919 | ot_s81sl_leaf__t5 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (5785/5785 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t50-2956027 | ot_s81sl_leaf__t50 | 5_1_grt | 2.3 | last meaningful line 0.2 h ago (277/1282 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t56-2871617 | ot_s81sl_leaf__t56 | 4_1_cts | 2.4 | last meaningful line 0.0 h ago (10020/10020 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t61-1124277 | ot_s81sl_leaf__t61 | 4_1_cts | 0.7 | repair_Viol best 1772 last 1772 rows 281 | YOUNG: stage 0.7 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t65-3277649 | ot_s81sl_leaf__t65 | 4_1_cts | 2.1 | last meaningful line 0.0 h ago (8957/8957 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t71-2860207 | ot_s81sl_leaf__t71 | pregrt_ff_hold | 2.4 | repair_Violations best 1860 last 1860 rows 32 | YOUNG: stage 0.7 h < 1 h |  |
| epyc13 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-1419669 | slw_hc3 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (94/94 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | tiles_tiles_head_T2_t0_17 | tiles_tiles_head_T2_t0_17 | drt | 0.1 | last meaningful line 0.0 h ago (204/204 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | tiles_tiles_head_T2_t10_8 | tiles_tiles_head_T2_t10_8 | drt | 0.1 | last meaningful line 0.0 h ago (248/248 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | tiles_tiles_head_T2_t11_20 | tiles_tiles_head_T2_t11_20 | drt | 0.0 | last meaningful line 0.0 h ago (194/194 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | tiles_tiles_head_T2_t2_20 | tiles_tiles_head_T2_t2_20 | drt | 0.0 | last meaningful line 0.0 h ago (188/188 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | tiles_tiles_s81_T_plan | tiles_tiles_s81_T_plan | plan | 0.3 | last meaningful line 0.2 h ago (10/10 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | die-integ-clkbay-grt-r22-1201 | die-integ-clkbay-grt-r22 | combo | 0.2 | last meaningful line 0.0 h ago (209/209 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvcd889288-4077441 | col_h10_r2__t1 | 4_2_tapbal_grt | 0.5 | last meaningful line 0.0 h ago (71/75 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-3912693 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.7 | last meaningful line 0.0 h ago (50/50 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8ea75ee5-508641 | col_h9_r1__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (177/177 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9a5bd576-307815 | col_h9_r1__t1 | 3_3_place_gp | 0.2 | last meaningful line 0.0 h ago (225/225 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pva2370bfd-3913298 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.7 | last meaningful line 0.0 h ago (69/70 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-173658 | col_h9_r1__t1 | 3_3_place_gp | 0.3 | overflow best 0.3511 last 0.3511 rows 31 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4-373874 | col_h9_r2__t1 | 3_3_place_gp | 0.2 | last meaningful line 0.0 h ago (63/63 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvf079625b-108926 | col_h9_r2__t1 | 3_5_place_dp | 0.4 | repair_Violations best 91976 last 91976 rows 13 | YOUNG: stage 0.0 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv1aac64f0-235796 | col_h9_r2__t1 | 3_3_place_gp | 0.3 | overflow best 0.3968 last 0.4052 rows 29 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-dsdv_slice_lepe_nh_mus_LP__t1-206087 | dsdv_slice_lepe_nh_mus_LP__t1 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (3717/3717 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-hd_mesh-3644787 | hd_mesh | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (7128/7128 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hgi_v2__cle0015330-3132492 | kv3_hgi_v2 | 5_2_route | 5.5 | last meaningful line 0.2 h ago (281/282 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc2 | dpkit-ot_s81sl_kv_leaf__t5-4081900 | ot_s81sl_kv_leaf__t5 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (329/329 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc2 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-4091062 | ot_s81sl_leaf__t24 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (419/419 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc2 | dpkit-ot_s81sl_leaf__t32-137377 | ot_s81sl_leaf__t32 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (172/172 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-serdes__t13-1541515 | serdes__t13 | tt_setup_repair | 2.8 | repair_TNS best 1684.46 last 1684.46 rows 37 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc2 | dpkit-serdes__t14-1208863 | serdes__t14 | tt_setup_repair_grt | 3.2 | repair_Viol best 1418 last 1418 rows 8 | YOUNG: stage 0.3 h < 1 h |  |
| epyc2 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-1644111 | sle_hc0 | postcts_gate_FF | 6.9 | last meaningful line 0.1 h ago (799/799 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-sle_st_a_v1__cl989804f6__cl18eece69-3650382 | sle_st_a_v1 | 4_1_cts | 0.9 | last meaningful line 0.1 h ago (7283/7283 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc2 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-1570651 | sle_st_a_v2 | 5_2_route | 2.8 | last meaningful line -0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2751217 | slw_fe_v1 | tt_setup_repair_grt | 13.5 | repair_Violations best 6 last 24 rows 86 | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc2 | dpkit-slw_fw_v3-2843977 | slw_fw_v3 | 5_2_route | 13.4 | drt_violations best 12011 last 12011 rows 3 | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc2 | otc-3623340-4027 | 3623340 | signoff | 0.9 | last meaningful line 0.8 h ago (3/3 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc2 | tiles_tiles_head_T2_t14_2 | tiles_tiles_head_T2_t14_2 | drt | 0.0 | last meaningful line 0.0 h ago (194/194 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | tiles_tiles_head_T2_t15_5 | tiles_tiles_head_T2_t15_5 | drt | 0.0 | last meaningful line 0.0 h ago (192/192 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | tiles_tiles_head_T2_t16_12 | tiles_tiles_head_T2_t16_12 | drt | 0.0 | last meaningful line 0.0 h ago (196/196 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | tiles_tiles_head_T2_t16_16 | tiles_tiles_head_T2_t16_16 | drt | 0.0 | last meaningful line 0.0 h ago (188/188 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | tiles_tiles_head_T2_t17_20 | tiles_tiles_head_T2_t17_20 | drt | 0.1 | last meaningful line 0.0 h ago (267/267 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_head_T2_t17_23 | tiles_tiles_head_T2_t17_23 | drt | 0.1 | last meaningful line 0.0 h ago (482/482 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_head_T2_t18_20 | tiles_tiles_head_T2_t18_20 | drt | 0.1 | last meaningful line 0.0 h ago (256/256 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_head_T2_t23_20 | tiles_tiles_head_T2_t23_20 | drt | 0.1 | last meaningful line 0.0 h ago (262/262 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_head_T2_t26_20 | tiles_tiles_head_T2_t26_20 | drt | 0.1 | last meaningful line 0.0 h ago (248/248 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_head_T2_t4_20 | tiles_tiles_head_T2_t4_20 | drt | 0.1 | last meaningful line 0.0 h ago (448/448 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_head_T2_t5_20 | tiles_tiles_head_T2_t5_20 | drt | 0.1 | last meaningful line 0.0 h ago (249/249 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_head_T2_t8_8 | tiles_tiles_head_T2_t8_8 | drt | 0.0 | last meaningful line 0.0 h ago (198/198 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvebe696ff-2516500 | col_h9_r1__t1 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv06a1adf6-2666468 | col_h9_r2__t1 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (237/237 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v4e-2393748 | kv3_pv_v4e | 5_1_grt | 8.7 | last meaningful line 1.3 h ago (283/1293 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v8e-3165056 | kv3_pv_v8e | tt_setup_repair_grt | 13.0 | repair_Violations best 113 last 139 rows 151 | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t15-3467508 | ot_s81sl_leaf__t15 | 5_1_grt | 2.6 | last meaningful line 0.2 h ago (277/1284 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-1287332 | ot_s81sl_leaf__t24 | postcts_gate_TT | 4.0 | last meaningful line 0.0 h ago (875/875 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t38-1286694 | ot_s81sl_leaf__t38 | 5_1_grt | 4.0 | last meaningful line 0.0 h ago (1891/1891 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t40__cl86ea32b3__sid5S-90375 | ot_s81sl_leaf__t40 | 5_2_route | 4.8 | last meaningful line 0.1 h ago (287/288 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t9-3468845 | ot_s81sl_leaf__t9 | pregrt_ff_hold | 2.6 | repair_Violations best 3378 last 3378 rows 13 | YOUNG: stage 0.8 h < 1 h |  |
| epyc7 | dpkit-serdes__t12-2022557 | serdes__t12 | hat_gate_before_TT | 8.9 | last meaningful line 0.0 h ago (35/35 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t3-3302972 | serdes__t3 | 5_1_grt | 8.1 | last meaningful line 5.0 h ago (284/1333 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc7 | dpkit-sle_hc0__cl05696ed1-1684369 | sle_hc0 | 5_2_route | 11.7 | drt_violations best 62 last 62 rows 13 | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc7 | tiles_tiles_head_T2_t21_20 | tiles_tiles_head_T2_t21_20 | drt | 0.1 | last meaningful line 0.0 h ago (254/254 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_tiles_head_T2_t2_23 | tiles_tiles_head_T2_t2_23 | drt | 0.1 | last meaningful line 0.0 h ago (447/447 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_tiles_head_T2_t2_27 | tiles_tiles_head_T2_t2_27 | drt | 0.0 | last meaningful line 0.0 h ago (253/253 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | tiles_tiles_head_T2_t5_23 | tiles_tiles_head_T2_t5_23 | drt | 0.1 | last meaningful line 0.0 h ago (254/254 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-cbf_q11-1147627 | cbf_q11 | 3_1_place_gp_skip_io | 0.1 | overflow best 0.9974 last 0.9974 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-138317 | col_h10_r0_p1__t1 | pregrt_ff_hold | 6.2 | repair_TNS best 92321.5 last 92321.5 rows 1 | YOUNG: evidence 1.7 h < 2.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-1330423 | col_h10_r1__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (139/139 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-3752328 | col_h10_r1__t1 | 4_2_tapbal_grt | 2.5 | last meaningful line 1.8 h ago (70/108 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv86f5e3b9-470278 | col_h10_r1__t1 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (4109/4109 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-2528883 | col_h9_r0_p4__t1 | 5_1_grt | 7.1 | last meaningful line 0.0 h ago (110/110 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | tt_setup_repair | 2.5 | repair_TNS best 4284.5 last 4284.5 rows 113 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11dcdcd2-969697 | col_h9_r1__t1 | 4_1_cts | 0.2 | repair_Violations best 133 last 151 rows 11 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pv3b9ba75c-4161688 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.6 | last meaningful line 0.0 h ago (71/77 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-1039660 | col_h9_r2__t1 | 3_3_place_gp | 0.2 | last meaningful line 0.0 h ago (65/65 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_LP__t2-362848 | dsdv_slice_lepw_mus_LP__t2 | 4_1_cts | 0.5 | repair_Viol best 963 last 963 rows 712 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-kv3_hg_v1__r8dffc461a-2072083 | kv3_hg_v1__r8dffc461a | pregrt_ff_hold | 3.3 | repair_Violations best 4216 last 4226 rows 31 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-kv3_hg_v1p3__r81da466fe-2379230 | kv3_hg_v1p3__r81da466fe | tt_setup_repair | 3.2 | repair_Violations best 4577 last 4579 rows 137 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p3__r838481cd7-2675988 | kv3_hg_v1p3__r838481cd7 | tt_setup_repair | 3.1 | repair_Violations best 4751 last 4751 rows 123 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p5-2398632 | kv3_hg_v1p5 | tt_setup_repair | 3.2 | repair_Violations best 4975 last 4981 rows 127 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p6-2401073 | kv3_hg_v1p6 | tt_setup_repair | 3.2 | repair_Violations best 4905 last 4905 rows 113 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hub_Eo-1873031 | kv3_hub_Eo | 4_1_cts | 1.5 | last meaningful line 0.0 h ago (10296/10296 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hub_Wo-1725772 | kv3_hub_Wo | 4_1_cts | 1.6 | last meaningful line 0.2 h ago (11154/11154 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v12e-2502632 | kv3_pv_v12e | 3_3_place_gp | 1.3 | overflow best 0.0989 last 0.0989 rows 45 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-seqhost__t1-566811 | seqhost__t1 | 5_2_route | 10.1 | last meaningful line 0.3 h ago (291/292 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t13-1729507 | serdes__t13 | 3_4_place_resized | 1.6 | last meaningful line 0.0 h ago (403/403 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-1391503 | sle_st_a_v1 | generate_abstract | 11.5 | last meaningful line 0.3 h ago (72/72 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2091321 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_5_place_dp | 3.3 | last meaningful line 0.5 h ago (49/49 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t3-2048145 | svc_hi_dsdv_svc_rs__t3 | 3_5_place_dp | 3.3 | last meaningful line 1.0 h ago (49/49 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2904017 | svc_lo_dsdv_svc_rs_w__t1 | 3_4_place_resized | 3.0 | repair_Remaining best 566628 last 566628 rows 199 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | eco2-base-2392827 | eco2-base | signoff | 1.3 | last meaningful line 1.3 h ago (3/3 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | eco2-base-4131340 | eco2-base | - | 0.7 |  | NO-DATA: no log found |  |
| epyc8 | otc-164269-3689 | 164269 | signoff | 0.6 | last meaningful line 0.5 h ago (3/3 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | tiles_tiles_head_T2_t23_8 | tiles_tiles_head_T2_t23_8 | drt | 0.0 | last meaningful line 0.0 h ago (200/200 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2475521 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 2.1 | last meaningful line 0.5 h ago (72/79 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg-820898 | kv3_hg | 5_1_grt | 3.7 | last meaningful line 0.5 h ago (310/1316 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1__r88f4bfb40-3736150 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 4.8 | last meaningful line 0.3 h ago (318/1322 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v1__cl42bc8b12-706140 | kv3_hgi_v1 | 4_1_cts | 0.1 | last meaningful line -0.0 h ago (3797/3797 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_C-1659075 | kv3_hub_C | 3_5_place_dp | 12.7 | last meaningful line 1.5 h ago (59/59 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v8e-3464342 | kv3_pv_v8e | tt_setup_repair_grt | 11.8 | repair_Violations best 113 last 139 rows 151 | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc9 | dpkit-native59-1032838 | native59 | 5_2_route | 10.7 | last meaningful line 0.2 h ago (272/273 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-3920551 | sle_ctl | 4_1_cts | 4.6 | last meaningful line 0.2 h ago (16268/16268 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc9 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-3275677 | sle_hc0 | 5_2_route | 12.0 | drt_violations best 83183 last 83183 rows 1 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | dpkit-sle_sc_v1__cl115da35f-3391247 | sle_sc_v1 | 5_2_route | 11.9 | drt_violations best 107990 last 107990 rows 1 | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc9 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2543606 | slw_fe_v1 | tt_setup_repair_grt | 12.3 | repair_Violations best 6 last 24 rows 86 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-345438 | slw_fw_v1 | postcts_gate_FF | 11.1 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_hc2__cla3497502__cl16607c7a-4053792 | slw_hc2 | 4_1_cts | 4.5 | last meaningful line 0.2 h ago (5526/5526 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc9 | dpkit-slw_hc2__cla3497502__cldc737267-4105921 | slw_hc2 | 3_3_place_gp | 0.8 | last meaningful line 0.1 h ago (65/65 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-124233 | slw_st_b_v1 | 5_2_route | 13.3 | drt_violations best 92408 last 92408 rows 1 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-2623449 | slw_st_b_v1 | 5_2_route | 12.2 | last meaningful line 0.1 h ago (287/288 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | eco2-base-2901236 | eco2-base | - | 1.9 |  | NO-DATA: no log found |  |
| epyc9 | otc-467991-24900 | 467991 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc9 | otc-677729-29390 | 677729 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | so_3968462_ff_79625 | so_3968462_ff_79625 | signoff | 0.9 |  | NO-DATA: empty log |  |
| epyc9 | so_3968462_tt_79625 | so_3968462_tt_79625 | signoff | 0.9 |  | NO-DATA: empty log |  |
| epyc9 | tiles_tiles_head_T2_t24_8 | tiles_tiles_head_T2_t24_8 | drt | 0.1 | last meaningful line 0.0 h ago (262/262 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | tiles_tiles_head_T2_t8_20 | tiles_tiles_head_T2_t8_20 | drt | 0.1 | last meaningful line 0.0 h ago (206/206 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-cbx_q10__cl94a12200_h-554421 | cbx_q10 | postcts_gate_TT | 0.8 | last meaningful line 0.0 h ago (879/879 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__clf32cde8d__pvee46d7b8-133168 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.9 | last meaningful line 0.1 h ago (71/77 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-sle_fw_v1__cl9d029624-1144535 | sle_fw_v1 | 5_1_grt | 10.2 | last meaningful line 0.1 h ago (1968/1973 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel1 | dpkit-sle_hc0__cl05696ed1-1959611 | sle_hc0 | 5_2_route | 13.4 | last meaningful line 0.0 h ago (146/146 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-460611 | sle_hc2 | postcts_gate_FF | 0.8 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel1 | dpkit-sle_st_a_v1__cl67389ecd-2483051 | sle_st_a_v1 | 5_2_route | 11.9 | drt_violations best 690 last 690 rows 8 | YOUNG: evidence 5.3 h < 7.5 h |  |
| intel1 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-716230 | sle_st_a_v1 | postcts_gate_TT | 0.8 | last meaningful line 0.1 h ago (43/43 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-sle_stm_v1__cl27746664-2485754 | sle_stm_v1 | 5_2_route | 11.9 | last meaningful line 0.2 h ago (151/151 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel1 | dpkit-sle_stm_v1__cl27746664-760455 | sle_stm_v1 | postcts_gate_TT | 0.8 | last meaningful line 0.1 h ago (43/43 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel1 | dpkit-sle_su_c-862048 | sle_su_c | pregrt_ff_hold | 0.8 | repair_TNS best 5214.12 last 5214.12 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-slice_station__t52-3789341 | slice_station__t52 | 5_2_route | 11.1 | drt_violations best 27506 last 27506 rows 1 | YOUNG: evidence 4.4 h < 7.5 h |  |
| intel1 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-603473 | slw_fe_v1 | 4_1_cts | 0.8 | last meaningful line 0.1 h ago (108/108 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel1 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-795807 | slw_st_a_v1 | postcts_gate_TT | 0.8 | last meaningful line 0.0 h ago (538/538 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-slw_st_a_v2__clf4365a62-540939 | slw_st_a_v2 | postcts_gate_TT | 0.8 | last meaningful line 0.1 h ago (485/485 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | otc-2961866-17999 | 2961866 | - | 0.4 |  | NO-DATA: no log found |  |
| intel1 | otc-2969008-25732 | 2969008 | - | 0.4 |  | NO-DATA: no log found |  |
| intel2 | dpkit-cbn_q01__clab6e67f2-3446169 | cbn_q01 | postcts_gate_TT | 10.2 | last meaningful line 0.1 h ago (43/43 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pv1a6ec9c2-2266118 | col_h10_r1__t1 | 4_1_cts | 0.4 | repair_Violations best 1089 last 1089 rows 14 | YOUNG: stage 0.4 h < 1 h |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-2255376 | col_h10_r1__t1 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (3955/3955 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11c696bc-1878195 | col_h9_r1__t1 | 3_5_place_dp | 0.5 | repair_Violations best 9485 last 9485 rows 11 | YOUNG: stage 0.0 h < 1 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49636389-1843559 | col_h9_r1__t1 | 3_5_place_dp | 0.6 | repair_Violations best 1191 last 1191 rows 14 | YOUNG: stage 0.0 h < 1 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b-1863769 | col_h9_r1__t1 | 3_5_place_dp | 0.5 | repair_Violations best 1349 last 1349 rows 14 | YOUNG: stage 0.0 h < 1 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv637e5d47-1867963 | col_h9_r1__t1 | 3_5_place_dp | 0.5 | repair_Violations best 1868 last 1868 rows 13 | YOUNG: stage 0.0 h < 1 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv70f04488-2024118 | col_h9_r1__t1 | 3_4_place_resized | 0.5 | last meaningful line 0.0 h ago (52/52 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv88891f20-2141943 | col_h9_r1__t1 | 3_3_place_gp | 0.4 | overflow best 0.3517 last 0.3517 rows 31 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9c5966b7-2077134 | col_h9_r1__t1 | 3_3_place_gp | 0.5 | overflow best 0.1977 last 0.1977 rows 36 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadb6c679-2028451 | col_h9_r1__t1 | 3_4_place_resized | 0.5 | last meaningful line 0.0 h ago (52/52 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r2__t1__cl774acf45__pv11b6518d-3027919 | col_h9_r2__t1 | 2_1_floorplan | 0.0 | repair_Viol best 2770 last 2770 rows 51 | YOUNG: stage 0.0 h < 1 h |  |
| intel2 | dpkit-kv3_hgi_v8-693418 | kv3_hgi_v8 | 5_1_grt | 5.6 | last meaningful line 3.0 h ago (313/1323 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| intel2 | dpkit-kv3_hub_Wi-279109 | kv3_hub_Wi | 3_3_place_gp | 3.5 | overflow best 0.2024 last 0.2103 rows 42 | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl23f6a148-993800 | kv3_pc_v1 | 3_5_place_dp | 4.1 | last meaningful line 1.8 h ago (66/66 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v4n-136608 | kv3_pv_v4n | 3_5_place_dp | 1.3 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v6n-1662989 | kv3_pv_v6n | 4_1_cts | 2.5 | last meaningful line 0.1 h ago (7960/7960 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| intel2 | dpkit-kv3_sys_c-1658254 | kv3_sys_c | pregrt_ff_hold | 2.5 | last meaningful line 0.0 h ago (85/85 lines) | YOUNG: evidence 0.2 h < 2.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t6-547706 | ot_s81sl_leaf__t6 | 3_5_place_dp | 1.2 | last meaningful line 0.0 h ago (100/100 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-serdes__t16-3953498 | serdes__t16 | 3_3_place_gp | 1.5 | overflow best 0.7518 last 0.7518 rows 72 | YOUNG: stage 0.3 h < 1 h |  |
| intel2 | dpkit-sle_fw_v1__clf58b4dfb-2042900 | sle_fw_v1 | hat_gate_after_FF | 10.5 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-345626 | sle_st_b_v1 | pregrt_ff_hold | 5.8 | repair_TNS best 17520.3 last 17520.3 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| intel2 | dpkit-slw_st_a_v1__clb036e152-2991832 | slw_st_a_v1 | abstract_exact | 11.0 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-2783471 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_5_place_dp | 3.1 | last meaningful line 1.5 h ago (46/46 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-816491 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 1.0 | overflow best 0.4518 last 0.4518 rows 37 | YOUNG: stage 0.4 h < 1 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-2622556 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_5_place_dp | 3.1 | last meaningful line 1.3 h ago (45/45 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-829605 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_3_place_gp | 1.0 | overflow best 0.6524 last 0.6524 rows 34 | YOUNG: stage 0.4 h < 1 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t2_att-2837788 | svc_hi_dsdv_svc_rs__t2_att | 3_5_place_dp | 2.0 | last meaningful line 0.1 h ago (86/86 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-2656843 | svc_hi_dsdv_svc_rs__t3_rs | 3_5_place_dp | 3.1 | last meaningful line 2.3 h ago (47/47 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t4-2778084 | svc_hi_dsdv_svc_rs__t4 | 3_5_place_dp | 3.1 | last meaningful line 1.8 h ago (46/46 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t4_att-2630763 | svc_hi_dsdv_svc_rs__t4_att | 3_5_place_dp | 2.1 | last meaningful line 0.3 h ago (49/49 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t5-2646902 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 3.1 | last meaningful line 1.8 h ago (47/47 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-3518010 | svc_hi_dsdv_svc_rs__t6_rs | 3_5_place_dp | 3.0 | last meaningful line 1.8 h ago (47/47 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel2 | otc-1579996-29955 | 1579996 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-2120699 | kv3_pc_v1 | 1_2_yosys | 0.1 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-2504408 | kv3_pc_v1 | 3_5_place_dp | 2.6 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc2 | dpkit-col_h10_r2__t1__cl99efd374__pv4c1f67ff-4078732 | col_h10_r2__t1 | 4_2_tapbal_grt | 0.5 |  | KEEP: col_h10_r2__t1__cl99efd374__pv4c1f67ff	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc7 | dpkit-col_h9_r2__t1__cl774acf45__pvea45273b-2583909 | col_h9_r2__t1 | 2_1_floorplan | 0.1 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv45d0c698-2540665 | col_h9_r2__t1 | 2_1_floorplan | 0.1 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel1 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-126789 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.9 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-1883651 | col_h10_r2__t1 | 3_5_place_dp | 0.5 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc13 | dpkit-slw_su_l1__cla2a78701-985414 | slw_su_l1 | 5_2_route | 9.2 | drt_violations best 1 last 1 rows 49 | before-window best 134995, window best 1 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv6a7ae122-4075228 | col_h10_r1__t1 | 4_1_cts | 0.5 | repair_Violations best 0 last 0 rows 12 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bab1162-304119 | col_h9_r1__t1 | 4_1_cts | 0.2 | repair_Violations best 0 last 0 rows 27 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv152ea348-302867 | col_h9_r1__t1 | 4_1_cts | 0.2 | repair_Violations best 0 last 0 rows 23 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-4080361 | col_h9_r1__t1 | 4_1_cts | 0.5 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-3914126 | col_h9_r1__t1 | 4_1_cts | 0.7 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv6a2b031b-89130 | col_h9_r2__t1 | 3_5_place_dp | 0.4 | repair_Violations best 0 last 0 rows 15 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf0595d0f-103563 | col_h9_r2__t1 | 3_5_place_dp | 0.4 | repair_Violations best 0 last 0 rows 15 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvfd79e8b6-3915587 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.7 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-kv3_pv_v4-1135541 | kv3_pv_v4 | tt_setup_repair_grt | 11.3 | repair_Violations best 0 last 0 rows 45 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-serdes__t13-1541219 | serdes__t13 | pregrt_ff_hold | 2.8 | repair_Violations best 0 last 0 rows 12 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-serdes__t1__clfe1f0815-2810353 | serdes__t1 | 5_1_grt | 8.5 | last meaningful line 6.0 h ago (282/1321 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-serdes__t2-2020346 | serdes__t2 | 5_1_grt | 8.9 | repair_TNS best 0 last 0 rows 21 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-2520160 | sle_st_a_v2 | 5_2_route | 11.2 | drt_violations best 407 last 446 rows 23 | before-window best 74638, window best 407 | PROGRESS: drt_violations improved 99.5 % in window |  |
| epyc7 | dpkit-sle_su_l1__cl5ea486db-2050807 | sle_su_l1 | 5_2_route | 11.5 | drt_violations best 1556 last 1941 rows 22 | before-window best 106676, window best 1556 | PROGRESS: drt_violations improved 98.5 % in window |  |
| epyc8 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-680849 | col_h10_r2__t1 | 4_1_cts | 0.3 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8aaf8508-996501 | col_h9_r1__t1 | 4_1_cts | 0.2 | repair_Violations best 0 last 0 rows 23 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-kv3_pv_v4e-2835659 | kv3_pv_v4e | 5_1_grt | 7.0 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc8 | dpkit-sle_st_a_v1__cl67389ecd-3469483 | sle_st_a_v1 | 5_2_route | 13.4 | drt_violations best 1 last 1 rows 50 | before-window best 74061, window best 1 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc9 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-98755 | sle_hc2 | 5_2_route | 11.3 | drt_violations best 0 last 0 rows 8 | PROGRESS: drt_violations reached 0 |  |
| epyc9 | dpkit-sle_st_a_v2__pv4242de79-569615 | sle_st_a_v2 | 5_2_route | 11.0 | drt_violations best 110 last 110 rows 27 | before-window best 69538, window best 110 | PROGRESS: drt_violations improved 99.8 % in window |  |
| epyc9 | dpkit-slw_su_l1__clcc9d0155-2238445 | slw_su_l1 | 5_2_route | 9.7 | drt_violations best 3 last 3 rows 48 | before-window best 132412, window best 3 | PROGRESS: drt_violations improved 100.0 % in window |  |
| intel1 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-2991586 | col_h9_r1__t1 | 4_1_cts | 0.4 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | STATUS | 11.0 | last meaningful line 1.9 h ago (9/9 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv16277ca6-2269104 | col_h10_r2__t1 | 4_1_cts | 0.4 | repair_Violations best 0 last 0 rows 14 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv047ea3b3-2270089 | col_h9_r1__t1 | 4_1_cts | 0.4 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4108910d-1735549 | col_h9_r1__t1 | 3_5_place_dp | 0.6 | repair_Violations best 0 last 0 rows 22 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49f0ba38-1738594 | col_h9_r1__t1 | 3_5_place_dp | 0.6 | repair_Violations best 0 last 0 rows 22 | PROGRESS: repair_Violations reached 0 |  |
