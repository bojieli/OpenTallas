# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-01 14:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 5, 'UNSIGNABLE': 1, 'GRT-LABEL': 27, 'YOUNG': 233, 'NO-DATA': 5, 'KEEP': 8, 'EXCLUDED': 1, 'PROGRESS': 36}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | drdfull_full5_qc_7b32_drt | drdfull_full5_qc_7b32_drt | drt | 11.7 | last meaningful line 11.3 h ago (1436/1436 lines) | NO-PROGRESS: no new non-iteration log line for 11.3 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| epyc13 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-3270137 | col_h10_r1__t1 | 5_1_grt | 12.8 | grt rounds 5 overflow 5:24473 -> 10:17586 -> 15:15675 -> 20:12652 -> 25:18865 | UNSIGNABLE: GRT overflow flat: overflow 12652 at iteration 20 -> 18865 at iteration 25: flat | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2751217 | slw_fe_v1 | tt_setup_repair_grt | 15.5 | repair_Violations best 6 last 24 rows 86 | before-window best 6, window best - | NO-PROGRESS: no new repair_Violations row in 6 h | REPORTED (cancel next pass) |
| epyc7 | dpkit-serdes__t1__clb45db5be-2332171 | serdes__t1 | 5_1_grt | 10.7 | last meaningful line 8.2 h ago (280/1320 lines) | NO-PROGRESS: no new non-iteration log line for 8.2 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| epyc7 | dpkit-serdes__t1__clfe1f0815-2810353 | serdes__t1 | 5_1_grt | 10.5 | last meaningful line 8.0 h ago (282/1326 lines) | NO-PROGRESS: no new non-iteration log line for 8.0 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| epyc7 | dpkit-serdes__t4-2810476 | serdes__t4 | 5_1_grt | 10.5 | last meaningful line 8.0 h ago (282/1319 lines) | NO-PROGRESS: no new non-iteration log line for 8.0 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| epyc10 | dpkit-kv3_pv_v2ne-2539065 | kv3_pv_v2ne | 5_1_grt | 11.2 | grt rounds 2 overflow 5:59949 -> 10:37334 | GRT-LABEL: DESIGN-FAIL: overflow 37334 at round 10 > 1000 |  |
| epyc13 | dpkit-coll_core-3320511 | coll_core | 5_1_grt | 6.7 | grt rounds 2 overflow 5:23111 -> 10:7248 | GRT-LABEL: DESIGN-FAIL: overflow 7248 at round 10 > 1000 |  |
| epyc13 | dpkit-kv3_pv_v4ne-1118323 | kv3_pv_v4ne | 5_1_grt | 11.0 | grt rounds 2 overflow 5:51454 -> 10:34921 | GRT-LABEL: DESIGN-FAIL: overflow 34921 at round 10 > 1000 |  |
| epyc13 | dpkit-ot_s81sl_leaf__t26-3516501 | ot_s81sl_leaf__t26 | 5_1_grt | 4.0 | grt rounds 2 overflow 5:75679 -> 10:51152 | GRT-LABEL: DESIGN-FAIL: overflow 51152 at round 10 > 1000 |  |
| epyc2 | dpkit-cbn_q01__cld9ff4c40-978174 | cbn_q01 | 5_1_grt | 13.5 | grt rounds 2 overflow 5:1235 -> 10:1138 | GRT-LABEL: DESIGN-FAIL: overflow 1138 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hgi_v6-3609559 | kv3_hgi_v6 | 5_1_grt | 7.0 | grt rounds 2 overflow 5:47474 -> 10:35975 | GRT-LABEL: DESIGN-FAIL: overflow 35975 at round 10 > 1000 |  |
| epyc2 | dpkit-serdes__t13-1541515 | serdes__t13 | 5_1_grt | 4.8 | grt rounds 2 overflow 5:39121 -> 10:13274 | GRT-LABEL: DESIGN-FAIL: overflow 13274 at round 10 > 1000 |  |
| epyc7 | dpkit-cbf_q00__cl1b5a6458-4009098 | cbf_q00 | 5_1_grt | 14.6 | grt rounds 2 overflow 5:19155 -> 10:1237 | GRT-LABEL: DESIGN-FAIL: overflow 1237 at round 10 > 1000 |  |
| epyc7 | dpkit-cbf_q00_s2-2059161 | cbf_q00_s2 | 5_1_grt | 13.5 | grt rounds 2 overflow 5:92429 -> 10:38922 | GRT-LABEL: DESIGN-FAIL: overflow 38922 at round 10 > 1000 |  |
| epyc7 | dpkit-cbf_q11-492500 | cbf_q11 | 5_1_grt | 14.3 | grt rounds 2 overflow 5:10912 -> 10:3118 | GRT-LABEL: DESIGN-FAIL: overflow 3118 at round 10 > 1000 |  |
| epyc7 | dpkit-kv3_pv_v4e-2393748 | kv3_pv_v4e | 5_1_grt | 10.7 | grt rounds 2 overflow 5:44871 -> 10:33638 | GRT-LABEL: DESIGN-FAIL: overflow 33638 at round 10 > 1000 |  |
| epyc7 | dpkit-serdes__t13-2563980 | serdes__t13 | 5_1_grt | 10.6 | grt rounds 7 overflow 10:23057 -> 15:18392 -> 20:15455 -> 25:12814 -> 30:6989 -> 35:5590 | GRT-LABEL: DESIGN-FAIL: overflow 23057 at round 10 > 1000 |  |
| epyc7 | dpkit-serdes__t14-2622961 | serdes__t14 | 5_1_grt | 10.6 | grt rounds 7 overflow 10:6479 -> 15:3356 -> 20:2552 -> 25:1784 -> 30:912 -> 35:690 | GRT-LABEL: DESIGN-FAIL: overflow 6479 at round 10 > 1000 |  |
| epyc7 | dpkit-serdes__t15__cla3d02796-910600 | serdes__t15 | 5_1_grt | 3.3 | grt rounds 4 overflow 5:30323 -> 10:8448 -> 15:4249 -> 20:3493 | GRT-LABEL: DESIGN-FAIL: overflow 8448 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_pv_v4e-2835659 | kv3_pv_v4e | 5_1_grt | 9.0 | grt rounds 2 overflow 5:61339 -> 10:42853 | GRT-LABEL: DESIGN-FAIL: overflow 42853 at round 10 > 1000 |  |
| epyc9 | dpkit-cbn_q11__cl5cc92dfe-1662867 | cbn_q11 | 5_1_grt | 14.7 | grt rounds 2 overflow 5:3980 -> 10:1418 | GRT-LABEL: DESIGN-FAIL: overflow 1418 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hg-820898 | kv3_hg | 5_1_grt | 5.7 | grt rounds 2 overflow 5:47185 -> 10:40533 | GRT-LABEL: DESIGN-FAIL: overflow 40533 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hg_v1p3__r838481cd7-3131396 | kv3_hg_v1p3__r838481cd7 | 5_1_grt | 14.0 | grt rounds 2 overflow 5:71256 -> 10:50100 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-kv3_hgi-4183315 | kv3_hgi | 5_1_grt | 6.4 | grt rounds 2 overflow 5:16625 -> 10:13186 | GRT-LABEL: DESIGN-FAIL: overflow 13186 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v1__cl42bc8b12-706140 | kv3_hgi_v1 | 5_1_grt | 2.1 | grt rounds 2 overflow 5:47491 -> 10:44502 | GRT-LABEL: DESIGN-FAIL: overflow 44502 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v2__cl2862d491-2558076 | kv3_hgi_v2 | 5_1_grt | 7.8 | grt rounds 2 overflow 5:16055 -> 10:15095 | GRT-LABEL: DESIGN-FAIL: overflow 15095 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v3-3786661 | kv3_hgi_v3 | 5_1_grt | 6.7 | grt rounds 2 overflow 5:54753 -> 10:24649 | GRT-LABEL: DESIGN-FAIL: overflow 24649 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v7-3674681 | kv3_hgi_v7 | 5_1_grt | 6.8 | grt rounds 2 overflow 5:47073 -> 10:41220 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-kv3_pv_v6e-76847 | kv3_pv_v6e | 5_1_grt | 9.6 | grt rounds 2 overflow 5:58887 -> 10:45596 | GRT-LABEL: DESIGN-FAIL: overflow 45596 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_hgi_v8-693418 | kv3_hgi_v8 | 5_1_grt | 7.6 | grt rounds 2 overflow 5:60066 -> 10:42011 | GRT-LABEL: DESIGN-FAIL: overflow 42011 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_pv_v6ne-2580796 | kv3_pv_v6ne | 5_1_grt | 11.6 | grt rounds 2 overflow 5:77102 -> 10:41145 | GRT-LABEL: DESIGN-FAIL: overflow 41145 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_pv_v8-3662875 | kv3_pv_v8 | 5_1_grt | 10.9 | grt rounds 2 overflow 5:55716 -> 10:38318 | GRT-LABEL: DESIGN-FAIL: overflow 38318 at round 10 > 1000 |  |
| epyc10 | dpkit-cbf_q01_s2-3295542 | cbf_q01_s2 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (29/29 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2700257 | col_h9_r1__t1 | 5_1_grt | 11.2 | repair_TNS best 368221 last 368221 rows 1 | YOUNG: stage 1.0 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4ef1b59c-3386346 | col_h9_r1__t1 | 2_1_floorplan | 0.1 | repair_Viol best 3589 last 3589 rows 786 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadbd1880-1707406 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.0 | last meaningful line 0.3 h ago (71/92 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-3376395 | col_h9_r1__t1 | 2_1_floorplan | 0.1 | repair_Viol best 3589 last 3589 rows 570 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pv8d57997d-1753044 | col_h9_r2__t1 | tt_setup_repair | 1.0 | repair_TNS best 33108.3 last 33108.3 rows 133 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv1aac64f0-1135364 | col_h9_r2__t1 | tt_setup_repair | 1.3 | repair_TNS best 27426 last 27426 rows 448 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv31e47bd5-3163016 | col_h9_r2__t1 | 3_3_place_gp | 0.2 | overflow best 0.4636 last 0.4712 rows 4 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv40e9fb5a-3389089 | col_h9_r2__t1 | 2_1_floorplan | 0.1 | repair_Viol best 2770 last 2770 rows 929 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t1-2529437 | dsdv_slice_c1x_C__t1 | sdc_lint | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t10-1713821 | dsdv_slice_c1x_C__t10 | 3_5_place_dp | 5.7 | last meaningful line 1.3 h ago (49/49 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t3-2755316 | dsdv_slice_c1x_C__t3 | sdc_lint | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t4-3020746 | dsdv_slice_c1x_C__t4 | sdc_lint | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t5-2484344 | dsdv_slice_c1x_C__t5 | 3_5_place_dp | 5.2 | last meaningful line 0.0 h ago (137/137 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t6-2683532 | dsdv_slice_c1x_C__t6 | port_bind | 2.9 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t7-2930072 | dsdv_slice_c1x_C__t7 | sdc_lint | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t8-2963856 | dsdv_slice_c1x_C__t8 | 3_5_place_dp | 4.8 | last meaningful line 0.1 h ago (47/47 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c3x_C__t1-918321 | dsdv_slice_c3x_C__t1 | 3_5_place_dp | 6.3 | last meaningful line 2.0 h ago (48/48 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepe_mu_C__t1-2401923 | dsdv_slice_lepe_mu_C__t1 | 3_1_place_gp_skip_io | 3.0 | overflow best 0.8524 last 0.8784 rows 17 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mu_C__t1-2210369 | dsdv_slice_lepw_mu_C__t1 | sdc_lint | 0.7 | last meaningful line 0.7 h ago (1/1 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mus_C__t1-2244735 | dsdv_slice_lepw_mus_C__t1 | sdc_lint | 0.7 | last meaningful line 0.7 h ago (1/1 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-serdes__t2-1367671 | serdes__t2 | 3_3_place_gp | 1.2 | overflow best 0.4325 last 0.4325 rows 84 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-3104691 | sle_hc0 | 5_2_route | 10.9 | last meaningful line 0.1 h ago (287/288 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-127165 | sle_hc2 | 5_2_route | 13.1 | drt_violations best 9238 last 9238 rows 2 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t51-353325 | slice_station__t51 | 5_2_route | 12.9 | drt_violations best 1320 last 1320 rows 4 | YOUNG: evidence 6.0 h < 7.5 h |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-374123 | slw_fe_v2 | postcts_gate_FF | 12.9 | last meaningful line 0.1 h ago (1723/1723 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t3-618106 | svc_lo_dsdv_svc_rs__t3 | 3_1_place_gp_skip_io | 1.6 | overflow best 0.9199 last 0.9284 rows 12 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t4-491665 | svc_lo_dsdv_svc_rs__t4 | 3_1_place_gp_skip_io | 1.7 | overflow best 0.6114 last 0.6114 rows 33 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t5-698609 | svc_lo_dsdv_svc_rs__t5 | 3_1_place_gp_skip_io | 1.6 | overflow best 0.9137 last 0.9247 rows 16 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t6-574446 | svc_lo_dsdv_svc_rs__t6 | 3_1_place_gp_skip_io | 1.7 | overflow best 0.9172 last 0.9251 rows 16 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-cbf_q01-2184719 | cbf_q01 | 5_2_route | 4.8 | drt_violations best 14913 last 14913 rows 3 | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc13 | dpkit-cbn_q01__cldd6ea846-181256 | cbn_q01 | 3_3_place_gp | 0.4 | overflow best 0.1669 last 0.1669 rows 7 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2691948 | col_h9_r1__t1 | 5_1_grt | 13.2 | repair_Remaining best 30336 last 30336 rows 177 | YOUNG: evidence 6.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r2__t1__cl774acf45__pv11b6518d-501177 | col_h9_r2__t1 | 5_2_route | 3.2 | drt_violations best 61790 last 61790 rows 1 | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc13 | dpkit-coll_core-3405214 | coll_core | pregrt_ff_hold | 4.0 | repair_Violations best 68 last 68 rows 16 | YOUNG: stage 0.5 h < 1 h |  |
| epyc13 | dpkit-kv3_hub_Wi-1576005 | kv3_hub_Wi | 3_3_place_gp | 2.4 | overflow best 0.6534 last 0.6534 rows 38 | YOUNG: stage 0.6 h < 1 h |  |
| epyc13 | dpkit-kv3_hub_Wi-2707817 | kv3_hub_Wi | 3_1_place_gp_skip_io | 1.6 | overflow best 0.3571 last 0.3571 rows 37 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-kv3_pv_v1e-3594626 | kv3_pv_v1e | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (7558/7558 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v4n-3718630 | kv3_pv_v4n | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (7506/7506 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t2-1868698 | ot_s81sl_leaf__t2 | 5_1_grt | 5.1 | last meaningful line 1.2 h ago (284/1294 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t23-1239201 | ot_s81sl_leaf__t23 | pregrt_ff_hold | 2.6 | repair_TNS best 823436 last 823436 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t24__cl2456157b-1222554 | ot_s81sl_leaf__t24 | 5_1_grt | 2.7 | repair_Remaining best 202599 last 202599 rows 57 | YOUNG: stage 0.5 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t3-3224614 | ot_s81sl_leaf__t3 | 5_1_grt | 6.8 | last meaningful line 0.7 h ago (286/1294 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t42-3003862 | ot_s81sl_leaf__t42 | 5_2_route | 7.0 | last meaningful line 0.2 h ago (276/277 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t5-1075919 | ot_s81sl_leaf__t5 | 5_1_grt | 2.8 | last meaningful line 0.5 h ago (277/1285 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t56-2871617 | ot_s81sl_leaf__t56 | 5_1_grt | 4.4 | last meaningful line 0.1 h ago (173/173 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t61-1124277 | ot_s81sl_leaf__t61 | pregrt_ff_hold | 2.7 | repair_TNS best 807414 last 807414 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t65-3277649 | ot_s81sl_leaf__t65 | pregrt_ff_hold | 4.1 | repair_TNS best 1.56795e+06 last 1.56795e+06 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc13 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-1419669 | slw_hc3 | 4_1_cts | 2.5 | last meaningful line 0.0 h ago (7216/7216 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc13 | tiles_tiles_s81_T_plan | tiles_tiles_s81_T_plan | plan | 2.3 | last meaningful line 2.2 h ago (10/10 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc2 | dpkit-cbf_q11-3191116 | cbf_q11 | 4_1_cts | 0.1 | last meaningful line -0.0 h ago (3684/3684 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-cbn_q00__cld7bf7197-2817360 | cbn_q00 | 3_3_place_gp | 0.4 | overflow best 0.1906 last 0.1916 rows 12 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv6a7ae122-4075228 | col_h10_r1__t1 | 4_2_tapbal_grt | 2.5 | last meaningful line 1.5 h ago (70/123 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-1000392 | col_h10_r1__t1 | 4_2_tapbal_grt | 1.7 | last meaningful line 0.8 h ago (70/96 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pvf724da2a-1174491 | col_h10_r1__t1 | 4_2_tapbal_grt | 1.6 | last meaningful line 0.5 h ago (70/82 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cld01bb4ae-3251204 | col_h10_r1__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (121/121 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvcd889288-4077441 | col_h10_r2__t1 | pregrt_ff_hold | 2.5 | repair_TNS best 165134 last 165134 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bab1162-304119 | col_h9_r1__t1 | tt_setup_repair | 2.2 | repair_TNS best 43925 last 43925 rows 255 | YOUNG: stage 0.6 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv152ea348-302867 | col_h9_r1__t1 | tt_setup_repair | 2.2 | repair_TNS best 29740.4 last 29740.4 rows 354 | YOUNG: stage 0.7 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-4080361 | col_h9_r1__t1 | pregrt_ff_hold | 2.5 | repair_TNS best 58429 last 58429 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-3912693 | col_h9_r1__t1 | pregrt_ff_hold | 2.7 | repair_TNS best 36408.3 last 36408.3 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-1179345 | col_h9_r1__t1 | tt_setup_repair | 1.6 | repair_Remaining best 141944 last 141944 rows 23 | YOUNG: stage 0.0 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5bdf9f51-3236164 | col_h9_r1__t1 | 2_1_floorplan | 0.1 | repair_Viol best 3589 last 3589 rows 842 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv88891f20-2323515 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.7 | last meaningful line -0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8ea75ee5-508641 | col_h9_r1__t1 | tt_setup_repair | 2.1 | repair_TNS best 41787.8 last 41787.8 rows 263 | YOUNG: stage 0.6 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pva2370bfd-3913298 | col_h9_r1__t1 | pregrt_ff_hold | 2.7 | repair_TNS best 103338 last 103338 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-3158080 | col_h9_r1__t1 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvebe696ff-3178791 | col_h9_r1__t1 | 4_1_cts | 0.1 | repair_Violations best 10162 last 10162 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-3914126 | col_h9_r1__t1 | tt_setup_repair | 2.7 | repair_TNS best 50849.8 last 50849.8 rows 643 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__cl774acf45__pv11b6518d-3257652 | col_h9_r2__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (212/212 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf1445dce-1242559 | col_h9_r2__t1 | tt_setup_repair | 1.5 | repair_TNS best 8605.78 last 8605.78 rows 401 | YOUNG: stage 0.6 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvf079625b-1311607 | col_h9_r2__t1 | tt_setup_repair | 1.5 | repair_TNS best 32632.7 last 32632.7 rows 319 | YOUNG: stage 0.5 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvfd79e8b6-3915587 | col_h9_r2__t1 | pregrt_ff_hold | 2.7 | repair_TNS best 83550.7 last 83550.7 rows 1 | YOUNG: evidence 1.2 h < 2.5 h |  |
| epyc2 | dpkit-coll_core-40999 | coll_core | postcts_gate_FF | 10.4 | last meaningful line 0.0 h ago (53/53 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-dsdv_slice_lepe_mu_LP__t2-900981 | dsdv_slice_lepe_mu_LP__t2 | tt_setup_repair | 1.8 | repair_TNS best 13077.5 last 13077.5 rows 262 | YOUNG: stage 0.5 h < 1 h |  |
| epyc2 | dpkit-dsdv_slice_lepe_nh_mus_LP__t1-206087 | dsdv_slice_lepe_nh_mus_LP__t1 | 5_1_grt | 2.3 | last meaningful line 0.0 h ago (161/161 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-hd_mesh-3644787 | hd_mesh | tt_setup_repair | 2.9 | repair_TNS best 184014 last 184014 rows 625 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hgi_v2__cle0015330-3132492 | kv3_hgi_v2 | 5_2_route | 7.5 | drt_violations best 194919 last 194919 rows 1 | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v4-1135541 | kv3_pv_v4 | 5_1_grt | 13.3 | last meaningful line 0.5 h ago (278/1285 lines) | YOUNG: evidence 1.3 h < 6 h |  |
| epyc2 | dpkit-ot_s81sl_kv_leaf__t5-4081900 | ot_s81sl_kv_leaf__t5 | 5_1_grt | 2.5 | last meaningful line 0.2 h ago (288/1292 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-4091062 | ot_s81sl_leaf__t24 | 5_1_grt | 2.5 | last meaningful line 0.0 h ago (158/158 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-ot_s81sl_leaf__t32-137377 | ot_s81sl_leaf__t32 | pregrt_ff_hold | 2.3 | repair_TNS best 813374 last 813374 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc2 | dpkit-ot_s81sl_leaf__t6-1381965 | ot_s81sl_leaf__t6 | 4_1_cts | 1.4 | last meaningful line 0.0 h ago (10500/10500 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc2 | dpkit-serdes__t13-1541219 | serdes__t13 | tt_setup_repair_grt | 4.8 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-serdes__t14-1208863 | serdes__t14 | 5_1_grt | 5.2 | last meaningful line 0.0 h ago (2032/2032 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc2 | dpkit-serdes__t1__clfe1f0815-1960091 | serdes__t1 | 3_1_place_gp_skip_io | 0.9 | overflow best 0.5819 last 0.5819 rows 35 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-1644111 | sle_hc0 | 5_2_route | 8.9 | drt_violations best 78912 last 78912 rows 1 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc2 | dpkit-sle_st_a_v1__cl989804f6__cl18eece69-3650382 | sle_st_a_v1 | 5_1_grt | 2.9 | repair_Remaining best 4954 last 4954 rows 189 | YOUNG: stage 0.4 h < 1 h |  |
| epyc2 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-1570651 | sle_st_a_v2 | 5_2_route | 4.8 | drt_violations best 68092 last 68092 rows 1 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t26-3230787 | slice_station__t26 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t41-3229052 | slice_station__t41 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (12/12 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t52-3237529 | slice_station__t52 | 2_3_floorplan_tapcell | 0.1 | last meaningful line 0.0 h ago (22/22 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t6__cl0755c26e-3168366 | slice_station__t6 | 3_3_place_gp | 0.1 | overflow best 0.3342 last 0.3342 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc2 | dpkit-slice_station__t7__cl503f4913-3217767 | slice_station__t7 | 3_3_place_gp | 0.1 | last meaningful line 0.0 h ago (67/67 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-slw_fw_v3-2843977 | slw_fw_v3 | abstract_exact | 15.4 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv6c1e320a-3027494 | col_h9_r1__t1 | tt_setup_repair | 1.8 | repair_TNS best 76201.3 last 76201.3 rows 307 | YOUNG: stage 0.6 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pve171243a-1553517 | col_h9_r2__t1 | 3_3_place_gp | 0.3 | overflow best 0.375 last 0.375 rows 31 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvf390b1f5-1534201 | col_h9_r2__t1 | 3_3_place_gp | 0.3 | overflow best 0.3506 last 0.3506 rows 31 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t15-3467508 | ot_s81sl_leaf__t15 | 5_2_route | 4.6 | last meaningful line 0.2 h ago (285/286 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-1287332 | ot_s81sl_leaf__t24 | 5_2_route | 6.0 | last meaningful line 0.2 h ago (293/294 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t38-1286694 | ot_s81sl_leaf__t38 | 5_2_route | 6.0 | last meaningful line 0.2 h ago (288/289 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t40__cl86ea32b3__sid5S-90375 | ot_s81sl_leaf__t40 | 5_2_route | 6.8 | drt_violations best 54545 last 54545 rows 3 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t12-2022557 | serdes__t12 | 5_1_grt | 10.9 | last meaningful line 1.5 h ago (281/1313 lines) | YOUNG: evidence 1.8 h < 6 h |  |
| epyc7 | dpkit-serdes__t15__cla3d02796-4046220 | serdes__t15 | 3_3_place_gp | 1.2 | overflow best 0.8361 last 0.8483 rows 48 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-serdes__t2-2020346 | serdes__t2 | 5_1_grt | 10.9 | last meaningful line 0.0 h ago (201/201 lines) | YOUNG: evidence 0.3 h < 6 h |  |
| epyc7 | dpkit-sle_hc0__cl05696ed1-1684369 | sle_hc0 | 5_2_route | 13.7 | drt_violations best 21 last 21 rows 26 | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc7 | dpkit-slw_hc2__cla3497502__cldc737267-1554141 | slw_hc2 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (101/101 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t1-3370880 | svc_hi_dsdv_svc_rs__t1 | 3_4_place_resized | 1.6 | last meaningful line 0.0 h ago (33/33 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-1330423 | col_h10_r1__t1 | 4_2_tapbal_grt | 2.1 | last meaningful line 1.3 h ago (70/117 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-3752328 | col_h10_r1__t1 | tt_setup_measure | 4.5 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv86f5e3b9-470278 | col_h10_r1__t1 | 4_2_tapbal_grt | 2.4 | last meaningful line 1.6 h ago (70/123 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-680849 | col_h10_r2__t1 | pregrt_ff_hold | 2.3 | repair_TNS best 30404.8 last 30404.8 rows 1 | YOUNG: evidence 1.0 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-2528883 | col_h9_r0_p4__t1 | 5_1_grt | 9.1 | repair_Remaining best 125482 last 125482 rows 117 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | pregrt_ff_hold | 4.5 | repair_TNS best 172512 last 172512 rows 1 | YOUNG: evidence 1.8 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-2149827 | col_h9_r1__t1 | 2_1_floorplan | 0.1 | repair_Viol best 3589 last 3589 rows 80 | YOUNG: stage 0.0 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11dcdcd2-969697 | col_h9_r1__t1 | tt_setup_repair | 2.2 | repair_TNS best 30050.5 last 30050.5 rows 359 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv15cef3f7-2284070 | col_h9_r1__t1 | 2_1_floorplan | 0.0 | last meaningful line 0.0 h ago (65/65 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4108910d-2286339 | col_h9_r1__t1 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (92/92 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8aaf8508-996501 | col_h9_r1__t1 | tt_setup_repair | 2.2 | repair_TNS best 26884.4 last 26884.4 rows 438 | YOUNG: stage 0.7 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-1877487 | col_h9_r1__t1 | 3_3_place_gp | 0.2 | last meaningful line 0.0 h ago (49/49 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pv3b9ba75c-4161688 | col_h9_r1__t1 | pregrt_ff_hold | 2.6 | repair_TNS best 72250.3 last 72250.3 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvb11188eb-2293468 | col_h9_r2__t1 | 1_synth | 0.0 | last meaningful line 0.0 h ago (64/64 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvb6ec679e-2285275 | col_h9_r2__t1 | port_bind | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_LP__t2-362848 | dsdv_slice_lepw_mus_LP__t2 | tt_setup_repair | 2.5 | repair_TNS best 112600 last 112600 rows 390 | YOUNG: stage 1.0 h < 1 h |  |
| epyc8 | dpkit-kv3_hg_v1__r889141819-2391842 | kv3_hg_v1__r889141819 | 5_1_grt | 5.2 | last meaningful line 0.2 h ago (318/1322 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1__r8dffc461a-2072083 | kv3_hg_v1__r8dffc461a | 5_1_grt | 5.3 | last meaningful line 0.8 h ago (318/1325 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p3__r81da466fe-2379230 | kv3_hg_v1p3__r81da466fe | 5_1_grt | 5.2 | last meaningful line 0.5 h ago (318/1323 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p3__r838481cd7-2675988 | kv3_hg_v1p3__r838481cd7 | 5_1_grt | 5.1 | last meaningful line 0.3 h ago (318/1322 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p5-2398632 | kv3_hg_v1p5 | 5_1_grt | 5.2 | last meaningful line 1.0 h ago (318/1325 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p6-2401073 | kv3_hg_v1p6 | 5_1_grt | 5.2 | last meaningful line 0.1 h ago (318/320 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hub_Eo-1873031 | kv3_hub_Eo | 4_1_cts | 3.5 | last meaningful line 0.1 h ago (11193/11193 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hub_Wo-1725772 | kv3_hub_Wo | 4_1_cts | 3.6 | last meaningful line 0.1 h ago (11749/11749 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc8 | dpkit-seqhost__t1-566811 | seqhost__t1 | 5_2_route | 12.1 | drt_violations best 186647 last 186647 rows 1 | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t16-1993958 | serdes__t16 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (255/255 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t7__cl362204c4-2300949 | slice_station__t7 | 2_4_floorplan_pdn | 0.0 | last meaningful line 0.0 h ago (20/20 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t8-1924573 | slice_station__t8 | 3_3_place_gp | 0.2 | last meaningful line 0.0 h ago (68/68 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2091321 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_5_place_dp | 5.3 | last meaningful line 2.5 h ago (49/49 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t3-2048145 | svc_hi_dsdv_svc_rs__t3 | 3_5_place_dp | 5.3 | last meaningful line 3.0 h ago (49/49 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2904017 | svc_lo_dsdv_svc_rs_w__t1 | 3_5_place_dp | 5.0 | last meaningful line 1.5 h ago (63/63 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | eco2-base-2392827 | eco2-base | signoff | 3.3 | last meaningful line 3.3 h ago (3/3 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc8 | eco2-base-4131340 | eco2-base | - | 2.7 |  | NO-DATA: no log found |  |
| epyc8 | otc-1725602-28793 | 1725602 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | so_3705500_ff_27397 | so_3705500_ff_27397 | signoff | 1.1 |  | NO-DATA: empty log |  |
| epyc8 | so_3705500_tt_27397 | so_3705500_tt_27397 | signoff | 1.1 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2475521 | col_h9_r0_p2__t1 | tt_setup_repair | 4.1 | repair_TNS best 973.703 last 973.703 rows 300 | YOUNG: stage 0.6 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4593e8e5-3306772 | col_h9_r1__t1 | 2_1_floorplan | 0.1 | repair_Viol best 3589 last 3589 rows 555 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv47efee8f-2401857 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.7 | last meaningful line 0.0 h ago (71/72 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4bd36c74-3379073 | col_h9_r1__t1 | port_bind | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv58f6356d-3397694 | col_h9_r1__t1 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (237/237 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pvafa6f454-2981004 | col_h9_r1__t1 | 3_3_place_gp | 0.3 | overflow best 0.4561 last 0.4584 rows 14 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-3222007 | col_h9_r1__t1 | 2_2_floorplan_macro | 0.1 | last meaningful line 0.0 h ago (214/214 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1__r88f4bfb40-3736150 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 6.8 | last meaningful line 2.3 h ago (318/1328 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p3__r838481cd7-1516756 | kv3_hg_v1p3__r838481cd7 | 4_1_cts | 1.3 | last meaningful line 0.0 h ago (7034/7034 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p3__r8c662a835-1367745 | kv3_hg_v1p3__r8c662a835 | 4_1_cts | 1.5 | last meaningful line 0.0 h ago (7277/7277 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v1__cl141fc26e-1313175 | kv3_hgi_v1 | 5_1_grt | 1.5 | last meaningful line 0.0 h ago (301/304 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v4-3782081 | kv3_hgi_v4 | tt_setup_repair_grt | 6.7 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_C-1659075 | kv3_hub_C | 3_5_place_dp | 14.7 | last meaningful line 3.5 h ago (59/59 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc9 | dpkit-native59-1032838 | native59 | 5_2_route | 12.7 | drt_violations best 15168 last 15168 rows 2 | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc9 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-3275677 | sle_hc0 | generate_abstract | 14.0 | last meaningful line 0.0 h ago (47/47 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-slice_station__t36-2122722 | slice_station__t36 | 3_5_place_dp | 0.9 | last meaningful line 0.0 h ago (128/128 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2543606 | slw_fe_v1 | tt_setup_repair_grt | 14.3 | repair_Violations best 6 last 24 rows 86 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc9 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-345438 | slw_fw_v1 | 5_2_route | 13.1 | last meaningful line 0.2 h ago (300/301 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_hc2__cla3497502__cl16607c7a-4053792 | slw_hc2 | tt_setup_repair | 6.5 | repair_TNS best 835921 last 835921 rows 531 | YOUNG: stage 0.7 h < 1 h |  |
| epyc9 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-124233 | slw_st_b_v1 | generate_abstract | 15.3 | last meaningful line 0.1 h ago (47/47 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-2623449 | slw_st_b_v1 | 5_2_route | 14.2 | drt_violations best 11928 last 11928 rows 2 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc9 | so_1964235_tt_38915 | so_1964235_tt_38915 | signoff | 1.0 |  | NO-DATA: empty log |  |
| intel1 | dpkit-cbx_q10__cl94a12200_h-554421 | cbx_q10 | 5_2_route | 2.8 | last meaningful line 0.2 h ago (280/281 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11c696bc-1787443 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.0 | last meaningful line 0.0 h ago (71/78 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv7466df46-3410150 | col_h9_r1__t1 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (123/123 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc22584f3-3317102 | col_h9_r1__t1 | 3_3_place_gp | 0.3 | last meaningful line 0.0 h ago (65/65 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-2991586 | col_h9_r1__t1 | tt_setup_repair | 2.4 | repair_TNS best 43548.6 last 43548.6 rows 120 | YOUNG: stage 0.4 h < 1 h |  |
| intel1 | dpkit-col_h9_r1__t1__clf32cde8d__pvee46d7b8-133168 | col_h9_r1__t1 | tt_setup_repair | 2.9 | repair_TNS best 17662.1 last 17662.1 rows 439 | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv06a1adf6-1795633 | col_h9_r2__t1 | tt_setup_repair | 1.0 | last meaningful line 0.0 h ago (54/54 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv14626557-3323685 | col_h9_r2__t1 | 3_3_place_gp | 0.3 | overflow best 0.4636 last 0.4636 rows 2 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv4937edd4-3418505 | col_h9_r2__t1 | 3_3_place_gp | 0.2 | last meaningful line 0.0 h ago (49/49 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv7b8853b5-3125526 | col_h9_r2__t1 | 3_3_place_gp | 0.4 | overflow best 0.3959 last 0.4237 rows 26 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv843b0fff-3234993 | col_h9_r2__t1 | 3_3_place_gp | 0.3 | overflow best 0.4636 last 0.4729 rows 10 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv9cc104a8-3034899 | col_h9_r2__t1 | 3_4_place_resized | 0.4 | last meaningful line -0.0 h ago (12/12 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pva8c07948-3166142 | col_h9_r2__t1 | 3_3_place_gp | 0.4 | overflow best 0.3954 last 0.3954 rows 19 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pvb3258867-3222320 | col_h9_r2__t1 | 3_3_place_gp | 0.4 | overflow best 0.4661 last 0.4735 rows 12 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pvf9c773d5-3131605 | col_h9_r2__t1 | 3_3_place_gp | 0.4 | overflow best 0.3955 last 0.4278 rows 25 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-dsdv_slice_iq_C__t1-2184542 | dsdv_slice_iq_C__t1 | 2_1_floorplan | 0.8 | repair_Viol best 2845 last 2845 rows 1045 | YOUNG: stage 0.4 h < 1 h |  |
| intel1 | dpkit-dsdv_slice_kv512_C__t1-2119964 | dsdv_slice_kv512_C__t1 | 2_1_floorplan | 0.9 | last meaningful line 0.0 h ago (1403/1403 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv-664116 | kv3_pv | 5_1_grt | 2.8 | last meaningful line 1.3 h ago (271/1281 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v7-3516452 | kv3_pv_v7 | 2_1_floorplan | 0.2 | repair_Viol best 130 last 130 rows 78 | YOUNG: stage 0.0 h < 1 h |  |
| intel1 | dpkit-kv3_pve-854008 | kv3_pve | 5_1_grt | 2.8 | last meaningful line 1.0 h ago (273/1281 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| intel1 | dpkit-serdes__t12-2296376 | serdes__t12 | 2_4_floorplan_pdn | 0.8 | last meaningful line 0.0 h ago (102/102 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-sle_fw_v1__cl9d029624-1144535 | sle_fw_v1 | 5_1_grt | 12.2 | last meaningful line 0.1 h ago (2138/2144 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| intel1 | dpkit-sle_fw_v2__cl69f5e854-2550131 | sle_fw_v2 | 3_3_place_gp | 0.7 | overflow best 0.422 last 0.422 rows 20 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-sle_hc0__cl05696ed1-1959611 | sle_hc0 | 5_2_route | 15.4 | last meaningful line 0.2 h ago (299/300 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-460611 | sle_hc2 | postcts_gate_FF | 2.8 | last meaningful line 0.2 h ago (813/813 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel1 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-716230 | sle_st_a_v1 | 5_2_route | 2.8 | last meaningful line 0.0 h ago (147/147 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| intel1 | dpkit-sle_stm_v1__cl27746664-2485754 | sle_stm_v1 | 5_2_route | 13.9 | last meaningful line 0.5 h ago (291/292 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| intel1 | dpkit-sle_stm_v1__cl27746664-760455 | sle_stm_v1 | postcts_gate_FF | 2.8 | last meaningful line 0.2 h ago (788/788 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel1 | dpkit-sle_su_c-862048 | sle_su_c | 5_1_grt | 2.8 | last meaningful line 0.5 h ago (300/1306 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t51-2160237 | slice_station__t51 | 3_4_place_resized | 0.8 | last meaningful line 0.0 h ago (253/253 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t52-3789341 | slice_station__t52 | 6_report | 13.1 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-603473 | slw_fe_v1 | 4_1_cts | 2.8 | last meaningful line 0.0 h ago (8926/8927 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| intel1 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-795807 | slw_st_a_v1 | 5_2_route | 2.8 | last meaningful line 0.1 h ago (271/271 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| intel1 | dpkit-slw_st_a_v2__clf4365a62-540939 | slw_st_a_v2 | 5_2_route | 2.8 | last meaningful line 0.2 h ago (270/271 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel1 | otc-1944409-1450 | 1944409 | gen_lint_yosys | 1.0 | last meaningful line 1.0 h ago (1/1 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | dpkit-cbn_q01__clab6e67f2-3327436 | cbn_q01 | hat_gate_before_FF | 8.6 | last meaningful line 0.1 h ago (49/49 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pv1a6ec9c2-2266118 | col_h10_r1__t1 | 4_2_tapbal_grt | 2.4 | last meaningful line 1.0 h ago (70/82 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-2255376 | col_h10_r1__t1 | 4_2_tapbal_grt | 2.4 | last meaningful line 1.5 h ago (70/99 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv16277ca6-2269104 | col_h10_r2__t1 | pregrt_ff_hold | 2.4 | repair_TNS best 62178 last 62178 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv047ea3b3-2270089 | col_h9_r1__t1 | tt_setup_repair | 2.4 | repair_TNS best 94688 last 94688 rows 118 | YOUNG: stage 0.4 h < 1 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-3177613 | col_h9_r1__t1 | 3_4_place_resized | 0.5 | last meaningful line 0.0 h ago (180/180 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4-2905121 | col_h9_r2__t1 | tt_setup_repair | 1.3 | repair_TNS best 36044.2 last 36044.2 rows 75 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-kv3_hub_Wi-279109 | kv3_hub_Wi | 3_4_place_resized | 5.5 | last meaningful line 0.5 h ago (662/662 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v6n-1662989 | kv3_pv_v6n | 4_1_cts | 4.5 | last meaningful line 0.0 h ago (8333/8333 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| intel2 | dpkit-kv3_sys_c-1658254 | kv3_sys_c | tt_setup_repair_grt | 4.5 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-serdes__t12-709119 | serdes__t12 | 3_3_place_gp | 0.9 | last meaningful line 0.0 h ago (25/25 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-serdes__t13-3793654 | serdes__t13 | 3_1_place_gp_skip_io | 1.1 | overflow best 0.9429 last 0.9526 rows 18 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-serdes__t14-1303136 | serdes__t14 | 3_3_place_gp | 1.5 | overflow best 0.3894 last 0.3894 rows 90 | YOUNG: stage 0.4 h < 1 h |  |
| intel2 | dpkit-serdes__t15__cla2127225-3921093 | serdes__t15 | 3_1_place_gp_skip_io | 1.0 | overflow best 0.9334 last 0.9471 rows 18 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-serdes__t15__cla3d02796-3332444 | serdes__t15 | 3_4_place_resized | 1.9 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-serdes__t16-387287 | serdes__t16 | 3_1_place_gp_skip_io | 0.9 | overflow best 0.9399 last 0.9399 rows 6 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-serdes__t1__clb45db5be-1160065 | serdes__t1 | 2_4_floorplan_pdn | 0.8 | last meaningful line 0.0 h ago (104/104 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-serdes__t1__clfe1f0815-924186 | serdes__t1 | 2_4_floorplan_pdn | 0.8 | last meaningful line 0.0 h ago (104/104 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-serdes__t2-1593847 | serdes__t2 | 3_3_place_gp | 1.5 | overflow best 0.4248 last 0.4248 rows 84 | YOUNG: stage 0.3 h < 1 h |  |
| intel2 | dpkit-serdes__t3-1299456 | serdes__t3 | 3_3_place_gp | 1.5 | overflow best 0.8091 last 0.8091 rows 60 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-serdes__t4-1192917 | serdes__t4 | 2_4_floorplan_pdn | 0.8 | last meaningful line 0.1 h ago (140/140 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-sle_fw_v1__clf58b4dfb-2042900 | sle_fw_v1 | 5_2_route | 12.5 | last meaningful line 0.3 h ago (291/291 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-345626 | sle_st_b_v1 | 5_1_grt | 7.8 | last meaningful line 0.1 h ago (2226/2232 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-2783471 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_5_place_dp | 5.1 | last meaningful line 3.5 h ago (46/46 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-816491 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 3.0 | overflow best 0.2983 last 0.4632 rows 488 | YOUNG: evidence 2.4 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-1304175 | svc_hi_dsdv_svc_pvso_entry__t2 | 2_1_floorplan | 0.8 | last meaningful line 0.0 h ago (1507/1507 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-2622556 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_5_place_dp | 5.1 | last meaningful line 3.3 h ago (45/45 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-3121679 | svc_hi_dsdv_svc_rs__t1 | 3_1_place_gp_skip_io | 1.2 | overflow best 0.4333 last 0.4333 rows 39 | YOUNG: stage 0.4 h < 1 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t2_att-782034 | svc_hi_dsdv_svc_rs__t2_att | 3_3_place_gp | 0.8 | overflow best 0.8376 last 0.8697 rows 17 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-2656843 | svc_hi_dsdv_svc_rs__t3_rs | 3_5_place_dp | 5.1 | last meaningful line 4.3 h ago (47/47 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t4-2778084 | svc_hi_dsdv_svc_rs__t4 | 3_5_place_dp | 5.1 | last meaningful line 3.8 h ago (46/46 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t4_att-2630763 | svc_hi_dsdv_svc_rs__t4_att | 3_5_place_dp | 4.1 | last meaningful line 2.3 h ago (49/49 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t4_att-3911446 | svc_hi_dsdv_svc_rs__t4_att | 3_3_place_gp | 1.0 | overflow best 0.7496 last 0.7496 rows 23 | YOUNG: stage 0.3 h < 1 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t5-2646902 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 5.1 | last meaningful line 3.8 h ago (47/47 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t5_att-834016 | svc_hi_dsdv_svc_rs__t5_att | 3_1_place_gp_skip_io | 0.8 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-3797706 | svc_hi_dsdv_svc_rs__t6 | 3_1_place_gp_skip_io | 1.1 | overflow best 0.9409 last 0.9409 rows 16 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-3518010 | svc_hi_dsdv_svc_rs__t6_rs | 3_5_place_dp | 5.0 | last meaningful line 3.8 h ago (47/47 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pvb2cd22a7-3338354 | col_h9_r2__t1 | 2_4_floorplan_pdn | 0.1 |  | KEEP: col_h9_r2__t1__clb8d86cd5__pvb2cd22a7	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-2120699 | kv3_pc_v1 | 3_5_place_dp | 2.1 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-1002302 | col_h10_r1__t1 | 4_2_tapbal_grt | 1.7 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-1176519 | col_h10_r2__t1 | pregrt_ff_hold | 1.6 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc2 | dpkit-col_h10_r2__t1__cl99efd374__pv4c1f67ff-4078732 | col_h10_r2__t1 | pregrt_ff_hold | 2.5 |  | KEEP: col_h10_r2__t1__cl99efd374__pv4c1f67ff	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-1442973 | col_h9_r1__t1 | 3_3_place_gp | 0.4 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel1 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-126789 | col_h9_r1__t1 | tt_setup_repair | 2.9 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel1 | dpkit-col_h9_r2__t1__cl774acf45__pvea45273b-2195599 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.8 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel1 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv45d0c698-1865416 | col_h9_r2__t1 | 4_2_tapbal_grt | 1.0 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-2120088 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.8 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-2397076 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.6 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-serdes__t13-1899710 | serdes__t13 | 4_1_cts | 0.9 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3390276 | col_h10_r2__t1 | 5_2_route | 12.8 | drt_violations best 4 last 4 rows 43 | before-window best 93708, window best 4 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc13 | dpkit-ot_s81sl_leaf__t12-2219523 | ot_s81sl_leaf__t12 | 5_1_grt | 4.8 | grt_overflow best 0 last 594 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc13 | dpkit-slw_su_l1__cla2a78701-985414 | slw_su_l1 | 5_2_route | 11.2 | drt_violations best 1 last 1 rows 53 | before-window best 134995, window best 1 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2ec9c8a9-2641195 | col_h9_r1__t1 | 3_5_place_dp | 0.5 | repair_Violations best 0 last 0 rows 22 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49636389-1240733 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.5 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9c5966b7-2630774 | col_h9_r1__t1 | 4_1_cts | 0.5 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvcb813ee7-2643128 | col_h9_r1__t1 | 3_5_place_dp | 0.5 | repair_Violations best 0 last 0 rows 23 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-2363237 | col_h9_r1__t1 | 4_1_cts | 0.7 | repair_Violations best 0 last 0 rows 13 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv70f04488-3866701 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.3 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9a5bd576-1306659 | col_h9_r1__t1 | 4_1_cts | 0.4 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadb6c679-3995578 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.2 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvb2dac3cf-1691625 | col_h9_r1__t1 | 4_1_cts | 0.2 | repair_Violations best 0 last 0 rows 27 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-61406 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.1 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvfef7c177-1281192 | col_h9_r2__t1 | 4_1_cts | 0.4 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv09b9967e-1702082 | col_h9_r2__t1 | 4_1_cts | 0.2 | repair_Violations best 0 last 0 rows 14 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-serdes__t3-3302972 | serdes__t3 | 5_1_grt | 10.1 | repair_TNS best 0 last 0 rows 21 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-2520160 | sle_st_a_v2 | 5_2_route | 13.2 | drt_violations best 407 last 2217 rows 26 | before-window best 1194, window best 407 | PROGRESS: drt_violations improved 65.9 % in window |  |
| epyc7 | dpkit-sle_su_l1__cl5ea486db-2050807 | sle_su_l1 | 5_2_route | 13.5 | drt_violations best 1556 last 1875 rows 24 | before-window best 2465, window best 1556 | PROGRESS: drt_violations improved 36.9 % in window |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-138317 | col_h10_r0_p1__t1 | pregrt_ff_hold | 8.2 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pve28d14fa-160242 | col_h10_r1__t1 | 4_1_cts | 0.8 | repair_Violations best 0 last 0 rows 6 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r2__t1__clb8d86cd5__pv6a2b031b-174862 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.8 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-sle_st_a_v1__cl67389ecd-3469483 | sle_st_a_v1 | 5_2_route | 15.4 | drt_violations best 1 last 1 rows 50 | before-window best 15206, window best 1 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc9 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf0595d0f-2703529 | col_h9_r2__t1 | 4_1_cts | 0.5 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-kv3_pv_v8e-3464342 | kv3_pv_v8e | tt_setup_repair_grt | 13.8 | repair_Violations best 113 last 139 rows 151 | before-window best 20525, window best 113 | PROGRESS: repair_Violations improved 99.4 % in window |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-3920551 | sle_ctl | 4_1_cts | 6.6 | last meaningful line 0.7 h ago (16297/16297 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-sle_sc_v1__cl115da35f-3391247 | sle_sc_v1 | 5_2_route | 13.9 | drt_violations best 0 last 0 rows 12 | PROGRESS: drt_violations reached 0 |  |
| epyc9 | dpkit-sle_st_a_v2__pv4242de79-569615 | sle_st_a_v2 | 5_2_route | 13.0 | drt_violations best 92 last 92 rows 31 | before-window best 1337, window best 92 | PROGRESS: drt_violations improved 93.1 % in window |  |
| epyc9 | dpkit-slw_su_l1__clcc9d0155-2238445 | slw_su_l1 | 5_2_route | 11.7 | drt_violations best 3 last 3 rows 50 | before-window best 132412, window best 3 | PROGRESS: drt_violations improved 100.0 % in window |  |
| intel1 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-1929478 | col_h10_r1__t1 | 4_1_cts | 1.0 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-col_h10_r2__t1__cl99efd374__pv7a8a5452-1817143 | col_h10_r2__t1 | 4_2_tapbal_grt | 1.0 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv637e5d47-2435655 | col_h9_r1__t1 | 4_1_cts | 0.7 | repair_Violations best 0 last 0 rows 13 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-sle_st_a_v1__cl67389ecd-2483051 | sle_st_a_v1 | 5_2_route | 13.9 | drt_violations best 1 last 1 rows 42 | before-window best 74061, window best 1 | PROGRESS: drt_violations improved 100.0 % in window |  |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | STATUS | 13.0 | last meaningful line 3.9 h ago (9/9 lines) | PROGRESS: log still growing |  |
