# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-01 14:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 5, 'UNSIGNABLE': 2, 'GRT-LABEL': 26, 'YOUNG': 238, 'NO-DATA': 6, 'EXCLUDED': 1, 'KEEP': 6, 'PROGRESS': 30}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | drdfull_full5_qc_7b32_drt | drdfull_full5_qc_7b32_drt | drt | 11.2 | last meaningful line 10.8 h ago (1436/1436 lines) | NO-PROGRESS: no new non-iteration log line for 10.8 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| epyc13 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-3270137 | col_h10_r1__t1 | 5_1_grt | 12.3 | grt rounds 5 overflow 5:24473 -> 10:17586 -> 15:15675 -> 20:12652 -> 25:18865 | UNSIGNABLE: GRT overflow flat: overflow 12652 at iteration 20 -> 18865 at iteration 25: flat | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc7 | dpkit-kv3_pv_v8e-3165056 | kv3_pv_v8e | tt_setup_repair_grt | 14.2 | repair_Violations best 113 last 139 rows 151 | before-window best 113, window best - | NO-PROGRESS: no new repair_Violations row in 6 h | REPORTED (cancel next pass) |
| epyc7 | dpkit-serdes__t1__clb45db5be-2332171 | serdes__t1 | 5_1_grt | 10.0 | last meaningful line 7.5 h ago (280/1318 lines) | NO-PROGRESS: no new non-iteration log line for 7.5 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| epyc7 | dpkit-serdes__t1__clfe1f0815-2810353 | serdes__t1 | 5_1_grt | 9.7 | last meaningful line 7.2 h ago (282/1325 lines) | NO-PROGRESS: no new non-iteration log line for 7.2 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| epyc7 | dpkit-serdes__t2-2020346 | serdes__t2 | tt_setup_repair_grt | 10.2 | repair_Viol best 1404 last 1404 rows 38 | UNSIGNABLE: tt_setup_repair_grt.log latest setup WNS -343.91 ps (< -300, gate TT >= -42); jo | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc7 | dpkit-serdes__t4-2810476 | serdes__t4 | 5_1_grt | 9.7 | last meaningful line 7.2 h ago (282/1318 lines) | NO-PROGRESS: no new non-iteration log line for 7.2 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| epyc10 | dpkit-kv3_pv_v2ne-2539065 | kv3_pv_v2ne | 5_1_grt | 10.7 | grt rounds 2 overflow 5:59949 -> 10:37334 | GRT-LABEL: DESIGN-FAIL: overflow 37334 at round 10 > 1000 |  |
| epyc13 | dpkit-coll_core-3320511 | coll_core | 5_1_grt | 6.2 | grt rounds 2 overflow 5:23111 -> 10:7248 | GRT-LABEL: DESIGN-FAIL: overflow 7248 at round 10 > 1000 |  |
| epyc13 | dpkit-kv3_pv_v4ne-1118323 | kv3_pv_v4ne | 5_1_grt | 10.5 | grt rounds 2 overflow 5:51454 -> 10:34921 | GRT-LABEL: DESIGN-FAIL: overflow 34921 at round 10 > 1000 |  |
| epyc13 | dpkit-ot_s81sl_leaf__t26-3516501 | ot_s81sl_leaf__t26 | 5_1_grt | 3.5 | grt rounds 2 overflow 5:75679 -> 10:51152 | GRT-LABEL: DESIGN-FAIL: overflow 51152 at round 10 > 1000 |  |
| epyc2 | dpkit-cbn_q01__cld9ff4c40-978174 | cbn_q01 | 5_1_grt | 13.0 | grt rounds 2 overflow 5:1235 -> 10:1138 | GRT-LABEL: DESIGN-FAIL: overflow 1138 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hgi_v6-3609559 | kv3_hgi_v6 | 5_1_grt | 6.5 | grt rounds 2 overflow 5:47474 -> 10:35975 | GRT-LABEL: DESIGN-FAIL: overflow 35975 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_pv_v4-1135541 | kv3_pv_v4 | 5_1_grt | 12.8 | grt rounds 2 overflow 5:40405 -> 10:39218 | GRT-LABEL: DESIGN-FAIL: overflow 39218 at round 10 > 1000 |  |
| epyc2 | dpkit-serdes__t13-1541219 | serdes__t13 | 5_1_grt | 4.3 | grt rounds 5 overflow 5:28464 -> 10:23057 -> 15:18392 -> 20:15455 -> 25:12814 | GRT-LABEL: DESIGN-FAIL: overflow 23057 at round 10 > 1000 |  |
| epyc7 | dpkit-cbf_q00__cl1b5a6458-4009098 | cbf_q00 | 5_1_grt | 13.9 | grt rounds 2 overflow 5:19155 -> 10:1237 | GRT-LABEL: DESIGN-FAIL: overflow 1237 at round 10 > 1000 |  |
| epyc7 | dpkit-cbf_q00_s2-2059161 | cbf_q00_s2 | 5_1_grt | 12.7 | grt rounds 2 overflow 5:92429 -> 10:38922 | GRT-LABEL: DESIGN-FAIL: overflow 38922 at round 10 > 1000 |  |
| epyc7 | dpkit-cbf_q11-492500 | cbf_q11 | 5_1_grt | 13.5 | grt rounds 2 overflow 5:10912 -> 10:3118 | GRT-LABEL: DESIGN-FAIL: overflow 3118 at round 10 > 1000 |  |
| epyc7 | dpkit-kv3_pv_v4e-2393748 | kv3_pv_v4e | 5_1_grt | 9.9 | grt rounds 2 overflow 5:44871 -> 10:33638 | GRT-LABEL: DESIGN-FAIL: overflow 33638 at round 10 > 1000 |  |
| epyc7 | dpkit-ot_s81sl_leaf__t9-3468845 | ot_s81sl_leaf__t9 | 5_1_grt | 3.8 | grt rounds 2 overflow 5:42102 -> 10:29680 | GRT-LABEL: DESIGN-FAIL: overflow 29680 at round 10 > 1000 |  |
| epyc7 | dpkit-serdes__t13-2563980 | serdes__t13 | 5_1_grt | 9.8 | grt rounds 7 overflow 10:23057 -> 15:18392 -> 20:15455 -> 25:12814 -> 30:6989 -> 35:5590 | GRT-LABEL: DESIGN-FAIL: overflow 23057 at round 10 > 1000 |  |
| epyc7 | dpkit-serdes__t14-2622961 | serdes__t14 | 5_1_grt | 9.8 | grt rounds 7 overflow 10:6479 -> 15:3356 -> 20:2552 -> 25:1784 -> 30:912 -> 35:690 | GRT-LABEL: DESIGN-FAIL: overflow 6479 at round 10 > 1000 |  |
| epyc7 | dpkit-serdes__t15__cla3d02796-910600 | serdes__t15 | 5_1_grt | 2.6 | grt rounds 4 overflow 5:30323 -> 10:8448 -> 15:4249 -> 20:3493 | GRT-LABEL: DESIGN-FAIL: overflow 8448 at round 10 > 1000 |  |
| epyc9 | dpkit-cbn_q11__cl5cc92dfe-1662867 | cbn_q11 | 5_1_grt | 14.2 | grt rounds 2 overflow 5:3980 -> 10:1418 | GRT-LABEL: DESIGN-FAIL: overflow 1418 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hg_v1p3__r838481cd7-3131396 | kv3_hg_v1p3__r838481cd7 | 5_1_grt | 13.5 | grt rounds 2 overflow 5:71256 -> 10:50100 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-kv3_hgi-4183315 | kv3_hgi | 5_1_grt | 5.9 | grt rounds 2 overflow 5:16625 -> 10:13186 | GRT-LABEL: DESIGN-FAIL: overflow 13186 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v3-3786661 | kv3_hgi_v3 | 5_1_grt | 6.2 | grt rounds 2 overflow 5:54753 -> 10:24649 | GRT-LABEL: DESIGN-FAIL: overflow 24649 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v4-3782081 | kv3_hgi_v4 | 5_1_grt | 6.2 | grt rounds 2 overflow 5:27273 -> 10:17536 | GRT-LABEL: DESIGN-FAIL: overflow 17536 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v7-3674681 | kv3_hgi_v7 | 5_1_grt | 6.3 | grt rounds 2 overflow 5:47073 -> 10:41220 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-kv3_pv_v6e-76847 | kv3_pv_v6e | 5_1_grt | 9.1 | grt rounds 2 overflow 5:58887 -> 10:45596 | GRT-LABEL: DESIGN-FAIL: overflow 45596 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_hgi_v8-693418 | kv3_hgi_v8 | 5_1_grt | 7.1 | grt rounds 2 overflow 5:60066 -> 10:42011 | GRT-LABEL: DESIGN-FAIL: overflow 42011 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_pv_v6ne-2580796 | kv3_pv_v6ne | 5_1_grt | 11.1 | grt rounds 2 overflow 5:77102 -> 10:41145 | GRT-LABEL: DESIGN-FAIL: overflow 41145 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_pv_v8-3662875 | kv3_pv_v8 | 5_1_grt | 10.4 | grt rounds 2 overflow 5:55716 -> 10:38318 | GRT-LABEL: DESIGN-FAIL: overflow 38318 at round 10 > 1000 |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2700257 | col_h9_r1__t1 | 5_1_grt | 10.7 | repair_Remaining best 100023 last 100023 rows 55 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-2120088 | col_h9_r2__t1 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (5208/5208 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pv8d57997d-1753044 | col_h9_r2__t1 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (5569/5569 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-2397076 | col_h9_r2__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (379/379 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv1aac64f0-1135364 | col_h9_r2__t1 | tt_setup_repair | 0.8 | repair_TNS best 138690 last 138690 rows 6 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t1-2529437 | dsdv_slice_c1x_C__t1 | sdc_lint | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t10-1713821 | dsdv_slice_c1x_C__t10 | 3_5_place_dp | 5.2 | last meaningful line 0.8 h ago (49/49 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t3-2483184 | dsdv_slice_c1x_C__t3 | 3_5_place_dp | 4.7 | last meaningful line 0.0 h ago (149/149 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t4-2960211 | dsdv_slice_c1x_C__t4 | 3_5_place_dp | 4.3 | last meaningful line 0.0 h ago (98/98 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t5-2484344 | dsdv_slice_c1x_C__t5 | 3_5_place_dp | 4.7 | last meaningful line 0.3 h ago (47/47 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t6-2683532 | dsdv_slice_c1x_C__t6 | 1_1_yosys_canonicalize | 2.4 | last meaningful line 1.0 h ago (134/134 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t7-2252237 | dsdv_slice_c1x_C__t7 | 3_5_place_dp | 4.8 | last meaningful line 0.0 h ago (132/132 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t8-2963856 | dsdv_slice_c1x_C__t8 | 3_3_place_gp | 4.3 | overflow best 0.5787 last 0.7011 rows 52 | YOUNG: stage 0.6 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t9-2252328 | dsdv_slice_c1x_C__t9 | 3_5_place_dp | 4.8 | last meaningful line 0.3 h ago (47/47 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c3x_C__t1-918321 | dsdv_slice_c3x_C__t1 | 3_5_place_dp | 5.8 | last meaningful line 1.5 h ago (48/48 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepe_mu_C__t1-2401923 | dsdv_slice_lepe_mu_C__t1 | 1_2_yosys | 2.5 | last meaningful line 0.0 h ago (204/204 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mu_C__t1-2210369 | dsdv_slice_lepw_mu_C__t1 | sdc_lint | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mus_C__t1-2244735 | dsdv_slice_lepw_mus_C__t1 | sdc_lint | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t74-657902 | ot_s81sl_leaf__t74 | 3_5_place_dp | 1.1 | last meaningful line 0.0 h ago (49/49 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-serdes__t13-1899710 | serdes__t13 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (11122/11122 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-serdes__t2-1367671 | serdes__t2 | 3_1_place_gp_skip_io | 0.7 | overflow best 0.9369 last 0.9414 rows 11 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-3104691 | sle_hc0 | 5_2_route | 10.4 | last meaningful line 0.0 h ago (151/151 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-127165 | sle_hc2 | 5_2_route | 12.6 | drt_violations best 80004 last 80004 rows 1 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t24__cleece78ec-1985497 | slice_station__t24 | 3_5_place_dp | 0.3 | last meaningful line 0.0 h ago (130/130 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t40__clc8fb2c8c-1951230 | slice_station__t40 | 3_3_place_gp | 0.3 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t51-353325 | slice_station__t51 | 5_2_route | 12.4 | drt_violations best 16448 last 16448 rows 2 | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-374123 | slw_fe_v2 | postcts_gate_FF | 12.4 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t3-618106 | svc_lo_dsdv_svc_rs__t3 | 2_1_floorplan | 1.1 | repair_Viol best 4035 last 4035 rows 1165 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t4-491665 | svc_lo_dsdv_svc_rs__t4 | 2_4_floorplan_pdn | 1.2 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t5-698609 | svc_lo_dsdv_svc_rs__t5 | 2_1_floorplan | 1.1 | repair_Viol best 4116 last 4116 rows 668 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t6-574446 | svc_lo_dsdv_svc_rs__t6 | 2_1_floorplan | 1.2 | repair_Viol best 4167 last 4167 rows 1331 | YOUNG: stage 0.6 h < 1 h |  |
| epyc10 | tiles_tiles_head_T2_t14_17 | tiles_tiles_head_T2_t14_17 | drt | 0.1 | last meaningful line 0.0 h ago (204/204 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | tiles_tiles_head_T2_t14_9 | tiles_tiles_head_T2_t14_9 | drt | 0.1 | last meaningful line 0.0 h ago (264/264 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | tiles_tiles_head_T2_t28_20 | tiles_tiles_head_T2_t28_20 | drt | 0.1 | last meaningful line 0.0 h ago (254/254 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-cbf_q01-2184719 | cbf_q01 | 5_2_route | 4.3 | drt_violations best 94243 last 94243 rows 1 | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc13 | dpkit-cbn_q11__cl49ae4555-3274788 | cbn_q11 | 3_3_place_gp | 0.7 | overflow best 0.098 last 0.098 rows 39 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2691948 | col_h9_r1__t1 | 5_1_grt | 12.7 | last meaningful line 5.2 h ago (1282/2333 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r2__t1__cl774acf45__pv11b6518d-501177 | col_h9_r2__t1 | 5_2_route | 2.7 | drt_violations best 61790 last 61790 rows 1 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc13 | dpkit-coll_core-3405214 | coll_core | pregrt_ff_hold | 3.5 | last meaningful line 0.0 h ago (69/69 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| epyc13 | dpkit-hd_lep0N-701141 | hd_lep0N | postcts_gate_TT | 14.2 | last meaningful line 0.0 h ago (76/76 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hub_Wi-1576005 | kv3_hub_Wi | 3_3_place_gp | 1.9 | last meaningful line 0.0 h ago (466/466 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hub_Wi-2707817 | kv3_hub_Wi | 2_1_floorplan | 1.1 | last meaningful line 0.5 h ago (1414/1414 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v1e-3594626 | kv3_pv_v1e | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (7319/7320 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v4n-3718630 | kv3_pv_v4n | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (136/136 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pve-3083260 | kv3_pve | 4_1_cts | 0.8 | last meaningful line 0.1 h ago (5809/5809 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pve-3419497 | kv3_pve | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (5705/5705 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t12-2219523 | ot_s81sl_leaf__t12 | 5_1_grt | 4.3 | last meaningful line 0.0 h ago (171/171 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t2-1868698 | ot_s81sl_leaf__t2 | 5_1_grt | 4.6 | last meaningful line 0.7 h ago (284/1292 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t23-1239201 | ot_s81sl_leaf__t23 | tt_setup_repair | 2.1 | repair_TNS best 7169.44 last 7169.44 rows 349 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t24__cl2456157b-1222554 | ot_s81sl_leaf__t24 | 5_1_grt | 2.2 | last meaningful line 0.0 h ago (47/47 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t3-3224614 | ot_s81sl_leaf__t3 | 5_1_grt | 6.3 | last meaningful line 0.2 h ago (286/1290 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t42-3003862 | ot_s81sl_leaf__t42 | 5_2_route | 6.5 | last meaningful line 0.0 h ago (270/271 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t5-1075919 | ot_s81sl_leaf__t5 | 5_1_grt | 2.3 | last meaningful line 0.0 h ago (277/278 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t56-2871617 | ot_s81sl_leaf__t56 | pregrt_ff_hold | 3.9 | repair_TNS best 868742 last 868742 rows 1 | YOUNG: stage 1.0 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t61-1124277 | ot_s81sl_leaf__t61 | pregrt_ff_hold | 2.2 | repair_TNS best 807414 last 807414 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t65-3277649 | ot_s81sl_leaf__t65 | pregrt_ff_hold | 3.6 | repair_TNS best 1.56795e+06 last 1.56795e+06 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc13 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-1419669 | slw_hc3 | 4_1_cts | 2.0 | last meaningful line 0.1 h ago (7149/7149 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc13 | tiles_tiles_head_T2_t13_13 | tiles_tiles_head_T2_t13_13 | drt | 0.0 | last meaningful line 0.0 h ago (202/202 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | tiles_tiles_head_T2_t16_20 | tiles_tiles_head_T2_t16_20 | drt | 0.0 | last meaningful line 0.0 h ago (204/204 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | tiles_tiles_head_T2_t22_11 | tiles_tiles_head_T2_t22_11 | drt | 0.0 | last meaningful line 0.0 h ago (262/262 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | tiles_tiles_head_T2_t25_26 | tiles_tiles_head_T2_t25_26 | drt | 0.1 | last meaningful line 0.0 h ago (204/204 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | tiles_tiles_s81_T_plan | tiles_tiles_s81_T_plan | plan | 1.8 | last meaningful line 1.7 h ago (10/10 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv6a7ae122-4075228 | col_h10_r1__t1 | 4_2_tapbal_grt | 2.0 | last meaningful line 1.0 h ago (70/105 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-1000392 | col_h10_r1__t1 | 4_2_tapbal_grt | 1.2 | last meaningful line 0.3 h ago (70/77 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pvf724da2a-1174491 | col_h10_r1__t1 | 4_2_tapbal_grt | 1.1 | last meaningful line 0.0 h ago (70/72 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvcd889288-4077441 | col_h10_r2__t1 | pregrt_ff_hold | 2.0 | repair_TNS best 165134 last 165134 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bab1162-304119 | col_h9_r1__t1 | tt_setup_repair | 1.7 | repair_TNS best 135193 last 135193 rows 25 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv152ea348-302867 | col_h9_r1__t1 | tt_setup_repair | 1.7 | repair_TNS best 109280 last 109280 rows 89 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-4080361 | col_h9_r1__t1 | tt_setup_repair | 2.0 | repair_TNS best 5088.14 last 5088.14 rows 165 | YOUNG: stage 0.4 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-3912693 | col_h9_r1__t1 | pregrt_ff_hold | 2.2 | repair_TNS best 36408.3 last 36408.3 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-1179345 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.1 | last meaningful line 0.3 h ago (71/92 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49636389-1240733 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.0 | last meaningful line 0.3 h ago (71/86 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv88891f20-2323515 | col_h9_r1__t1 | 4_1_cts | 0.2 | repair_Violations best 44 last 44 rows 22 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8ea75ee5-508641 | col_h9_r1__t1 | tt_setup_repair | 1.6 | repair_TNS best 135841 last 135841 rows 29 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pva2370bfd-3913298 | col_h9_r1__t1 | tt_setup_repair | 2.2 | repair_TNS best 8592.89 last 8592.89 rows 273 | YOUNG: stage 0.6 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-2363237 | col_h9_r1__t1 | 4_1_cts | 0.2 | repair_Violations best 1138 last 1138 rows 13 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-3914126 | col_h9_r1__t1 | tt_setup_repair | 2.2 | repair_TNS best 74296.3 last 74296.3 rows 315 | YOUNG: stage 0.7 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf1445dce-1242559 | col_h9_r2__t1 | tt_setup_repair | 1.0 | repair_TNS best 61737.2 last 61737.2 rows 60 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvf079625b-1311607 | col_h9_r2__t1 | tt_setup_repair | 1.0 | last meaningful line 0.0 h ago (85/85 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv8b5a5980-2251286 | col_h9_r2__t1 | 3_3_place_gp | 0.2 | overflow best 0.4661 last 0.4704 rows 7 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvd2454d1a-2455881 | col_h9_r2__t1 | 2_2_floorplan_macro | 0.1 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvfd79e8b6-3915587 | col_h9_r2__t1 | pregrt_ff_hold | 2.2 | repair_TNS best 83550.7 last 83550.7 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc2 | dpkit-coll_core-40999 | coll_core | hat_gate_after_TT | 9.9 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-dsdv_slice_lepe_mu_LP__t2-900981 | dsdv_slice_lepe_mu_LP__t2 | tt_setup_repair | 1.3 | last meaningful line 0.0 h ago (380/380 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-dsdv_slice_lepe_nh_mus_LP__t1-206087 | dsdv_slice_lepe_nh_mus_LP__t1 | pregrt_ff_hold | 1.8 | repair_TNS best 1967.71 last 1967.71 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-hd_mesh-3644787 | hd_mesh | tt_setup_repair | 2.4 | repair_TNS best 279856 last 279856 rows 419 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hgi_v2__cle0015330-3132492 | kv3_hgi_v2 | 5_2_route | 7.0 | drt_violations best 194919 last 194919 rows 1 | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc2 | dpkit-ot_s81sl_kv_leaf__t5-4081900 | ot_s81sl_kv_leaf__t5 | pregrt_ff_hold | 2.0 | repair_TNS best 364861 last 364861 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc2 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-4091062 | ot_s81sl_leaf__t24 | pregrt_ff_hold | 2.0 | repair_TNS best 715964 last 715964 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc2 | dpkit-ot_s81sl_leaf__t32-137377 | ot_s81sl_leaf__t32 | tt_setup_repair | 1.8 | repair_TNS best 10352.3 last 10352.3 rows 322 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-ot_s81sl_leaf__t6-1381965 | ot_s81sl_leaf__t6 | 4_1_cts | 0.9 | repair_Viol best 1296 last 1296 rows 260 | YOUNG: stage 0.8 h < 1 h |  |
| epyc2 | dpkit-serdes__t13-1541515 | serdes__t13 | 5_1_grt | 4.3 | last meaningful line 0.3 h ago (282/1289 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc2 | dpkit-serdes__t14-1208863 | serdes__t14 | 5_1_grt | 4.7 | last meaningful line 0.7 h ago (294/1305 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc2 | dpkit-serdes__t1__clfe1f0815-1960091 | serdes__t1 | 2_1_floorplan | 0.4 | repair_Viol best 142 last 142 rows 109 | YOUNG: stage 0.0 h < 1 h |  |
| epyc2 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-1644111 | sle_hc0 | 5_2_route | 8.4 | last meaningful line 0.2 h ago (294/295 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc2 | dpkit-sle_st_a_v1__cl989804f6__cl18eece69-3650382 | sle_st_a_v1 | hat_gate_before_TT | 2.4 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-1570651 | sle_st_a_v2 | 5_2_route | 4.3 | drt_violations best 68092 last 68092 rows 1 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t29__clc7772371-2387068 | slice_station__t29 | 3_3_place_gp | 0.2 | overflow best 0.3519 last 0.3519 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc2 | dpkit-slice_station__t49-2386173 | slice_station__t49 | 3_2_place_iop | 0.2 | last meaningful line -0.0 h ago (12/12 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2751217 | slw_fe_v1 | tt_setup_repair_grt | 15.0 | repair_Violations best 6 last 24 rows 86 | YOUNG: evidence 6.0 h < 7.5 h |  |
| epyc2 | dpkit-slw_fw_v3-2843977 | slw_fw_v3 | generate_abstract | 14.9 | last meaningful line 0.2 h ago (45/45 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | otc-3623340-4027 | 3623340 | signoff | 2.4 | last meaningful line 2.3 h ago (3/3 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc2 | tiles_tiles_head_T2_t14_24 | tiles_tiles_head_T2_t14_24 | drt | 0.0 | last meaningful line 0.0 h ago (190/190 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | tiles_tiles_head_T2_t15_3 | tiles_tiles_head_T2_t15_3 | drt | 0.1 | last meaningful line 0.0 h ago (206/206 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_head_T2_t22_20 | tiles_tiles_head_T2_t22_20 | drt | 0.1 | last meaningful line 0.0 h ago (254/254 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_head_T2_t25_3 | tiles_tiles_head_T2_t25_3 | drt | 0.1 | last meaningful line 0.0 h ago (202/202 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_head_T2_t28_13 | tiles_tiles_head_T2_t28_13 | drt | 0.0 | last meaningful line 0.0 h ago (190/190 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | tiles_tiles_head_T2_t28_18 | tiles_tiles_head_T2_t28_18 | drt | 0.1 | last meaningful line 0.0 h ago (206/206 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_head_T2_t28_6 | tiles_tiles_head_T2_t28_6 | drt | 0.0 | last meaningful line 0.0 h ago (190/190 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | tiles_tiles_head_T2_t29_23 | tiles_tiles_head_T2_t29_23 | drt | 0.0 | last meaningful line 0.0 h ago (194/194 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | tiles_tiles_head_T2_t29_6 | tiles_tiles_head_T2_t29_6 | drt | 0.1 | last meaningful line 0.0 h ago (259/259 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_head_T2_t3_18 | tiles_tiles_head_T2_t3_18 | drt | 0.0 | last meaningful line 0.0 h ago (198/198 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | tiles_tiles_head_T2_t4_3 | tiles_tiles_head_T2_t4_3 | drt | 0.0 | last meaningful line 0.0 h ago (202/202 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | tiles_tiles_head_T2_t9_13 | tiles_tiles_head_T2_t9_13 | drt | 0.0 | last meaningful line 0.0 h ago (190/190 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t15-3467508 | ot_s81sl_leaf__t15 | 5_2_route | 3.8 | last meaningful line 0.1 h ago (276/276 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-1287332 | ot_s81sl_leaf__t24 | 5_2_route | 5.3 | last meaningful line 0.1 h ago (285/286 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t38-1286694 | ot_s81sl_leaf__t38 | 5_2_route | 5.3 | last meaningful line 0.0 h ago (281/281 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t40__cl86ea32b3__sid5S-90375 | ot_s81sl_leaf__t40 | 5_2_route | 6.0 | drt_violations best 176797 last 176797 rows 1 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t12-2022557 | serdes__t12 | 5_1_grt | 10.2 | last meaningful line 0.7 h ago (281/1304 lines) | YOUNG: evidence 1.1 h < 6 h |  |
| epyc7 | dpkit-serdes__t15__cla3d02796-4046220 | serdes__t15 | 2_1_floorplan | 0.4 | last meaningful line 0.0 h ago (302/302 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-sle_hc0__cl05696ed1-1684369 | sle_hc0 | 5_2_route | 13.0 | drt_violations best 22 last 22 rows 23 | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t1-3370880 | svc_hi_dsdv_svc_rs__t1 | 3_1_place_gp_skip_io | 0.9 | overflow best 0.4534 last 0.4534 rows 38 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | tiles_tiles_head_T2_t0_20 | tiles_tiles_head_T2_t0_20 | drt | 0.1 | last meaningful line 0.0 h ago (251/251 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_tiles_head_T2_t11_25 | tiles_tiles_head_T2_t11_25 | drt | 0.1 | last meaningful line 0.0 h ago (204/204 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_tiles_head_T2_t19_6 | tiles_tiles_head_T2_t19_6 | drt | 0.0 | last meaningful line 0.0 h ago (202/202 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | tiles_tiles_head_T2_t22_8 | tiles_tiles_head_T2_t22_8 | drt | 0.0 | last meaningful line 0.0 h ago (188/188 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-1330423 | col_h10_r1__t1 | 4_2_tapbal_grt | 1.6 | last meaningful line 0.8 h ago (70/111 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv86f5e3b9-470278 | col_h10_r1__t1 | 4_2_tapbal_grt | 1.9 | last meaningful line 1.1 h ago (70/113 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pve28d14fa-160242 | col_h10_r1__t1 | 4_1_cts | 0.3 | repair_Violations best 456 last 456 rows 16 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-680849 | col_h10_r2__t1 | pregrt_ff_hold | 1.8 | repair_TNS best 30404.8 last 30404.8 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-2528883 | col_h9_r0_p4__t1 | 5_1_grt | 8.6 | last meaningful line 1.2 h ago (1287/2319 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | pregrt_ff_hold | 4.0 | repair_TNS best 172512 last 172512 rows 1 | YOUNG: evidence 1.3 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11dcdcd2-969697 | col_h9_r1__t1 | tt_setup_repair | 1.7 | repair_TNS best 123916 last 123916 rows 48 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8aaf8508-996501 | col_h9_r1__t1 | tt_setup_repair | 1.7 | repair_TNS best 107026 last 107026 rows 94 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pv3b9ba75c-4161688 | col_h9_r1__t1 | tt_setup_repair | 2.1 | repair_TNS best 335.515 last 335.515 rows 9 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_LP__t2-362848 | dsdv_slice_lepw_mus_LP__t2 | tt_setup_repair | 2.0 | repair_TNS best 207463 last 207463 rows 124 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-kv3_hg_v1__r889141819-2391842 | kv3_hg_v1__r889141819 | 5_1_grt | 4.7 | last meaningful line 0.0 h ago (180/180 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1__r8dffc461a-2072083 | kv3_hg_v1__r8dffc461a | 5_1_grt | 4.8 | last meaningful line 0.3 h ago (318/1322 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p3__r81da466fe-2379230 | kv3_hg_v1p3__r81da466fe | 5_1_grt | 4.7 | last meaningful line 0.1 h ago (304/317 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p3__r838481cd7-2675988 | kv3_hg_v1p3__r838481cd7 | 5_1_grt | 4.6 | last meaningful line 0.0 h ago (212/212 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p5-2398632 | kv3_hg_v1p5 | 5_1_grt | 4.7 | last meaningful line 0.5 h ago (318/1323 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p6-2401073 | kv3_hg_v1p6 | 5_1_grt | 4.7 | last meaningful line 0.0 h ago (173/173 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hub_Eo-1873031 | kv3_hub_Eo | 4_1_cts | 3.0 | last meaningful line 0.2 h ago (10398/10398 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hub_Wo-1725772 | kv3_hub_Wo | 4_1_cts | 3.1 | last meaningful line 0.2 h ago (11692/11692 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v4e-2835659 | kv3_pv_v4e | 5_1_grt | 8.5 | last meaningful line 1.5 h ago (284/1293 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | dpkit-seqhost__t1-566811 | seqhost__t1 | 5_2_route | 11.6 | drt_violations best 186647 last 186647 rows 1 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2091321 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_5_place_dp | 4.8 | last meaningful line 2.0 h ago (49/49 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t3-2048145 | svc_hi_dsdv_svc_rs__t3 | 3_5_place_dp | 4.8 | last meaningful line 2.5 h ago (49/49 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2904017 | svc_lo_dsdv_svc_rs_w__t1 | 3_5_place_dp | 4.5 | last meaningful line 1.0 h ago (63/63 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | eco2-base-2392827 | eco2-base | signoff | 2.8 | last meaningful line 2.8 h ago (3/3 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc8 | eco2-base-4131340 | eco2-base | - | 2.2 |  | NO-DATA: no log found |  |
| epyc8 | so_3705500_ff_27397 | so_3705500_ff_27397 | signoff | 0.6 |  | NO-DATA: empty log |  |
| epyc8 | so_3705500_tt_27397 | so_3705500_tt_27397 | signoff | 0.6 |  | NO-DATA: empty log |  |
| epyc8 | tiles_tiles_head_T2_t14_10 | tiles_tiles_head_T2_t14_10 | drt | 0.1 | last meaningful line 0.0 h ago (202/202 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2475521 | col_h9_r0_p2__t1 | tt_setup_repair | 3.6 | repair_TNS best 43203.4 last 43203.4 rows 29 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv47efee8f-2401857 | col_h9_r1__t1 | 4_1_cts | 0.2 | repair_Violations best 171 last 171 rows 20 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvfb42a1ad-2210520 | col_h9_r2__t1 | 3_3_place_gp | 0.3 | overflow best 0.3968 last 0.4087 rows 28 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-kv3_hg-820898 | kv3_hg | 5_1_grt | 5.2 | last meaningful line 2.0 h ago (310/1320 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1__r88f4bfb40-3736150 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 6.3 | last meaningful line 1.8 h ago (318/1327 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p3__r838481cd7-1516756 | kv3_hg_v1p3__r838481cd7 | 4_1_cts | 0.8 | last meaningful line 0.1 h ago (6925/6925 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p3__r8c662a835-1367745 | kv3_hg_v1p3__r8c662a835 | 4_1_cts | 1.0 | last meaningful line 0.1 h ago (7168/7168 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v1__cl141fc26e-1313175 | kv3_hgi_v1 | pregrt_ff_hold | 1.0 | repair_TNS best 54.824 last 54.824 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-kv3_hgi_v1__cl42bc8b12-706140 | kv3_hgi_v1 | 5_1_grt | 1.6 | last meaningful line 0.5 h ago (299/1307 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v2__cl2862d491-2558076 | kv3_hgi_v2 | 5_1_grt | 7.3 | last meaningful line 0.5 h ago (301/1310 lines) | YOUNG: evidence 0.7 h < 6 h |  |
| epyc9 | dpkit-kv3_hub_C-1659075 | kv3_hub_C | 3_5_place_dp | 14.2 | last meaningful line 3.0 h ago (59/59 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v8e-3464342 | kv3_pv_v8e | tt_setup_repair_grt | 13.3 | repair_Violations best 113 last 139 rows 151 | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc9 | dpkit-native59-1032838 | native59 | 5_2_route | 12.2 | drt_violations best 105682 last 105682 rows 1 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc9 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-3275677 | sle_hc0 | 5_3_fillcell | 13.5 | last meaningful line -0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-sle_sc_v1__cl115da35f-3391247 | sle_sc_v1 | 5_2_route | 13.4 | drt_violations best 18618 last 18618 rows 2 | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc9 | dpkit-slice_station__t36-2122722 | slice_station__t36 | 3_3_place_gp | 0.4 | overflow best 0.4285 last 0.4285 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-slice_station__t50__cld84c9e24-2580143 | slice_station__t50 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (20/20 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2543606 | slw_fe_v1 | tt_setup_repair_grt | 13.8 | repair_Violations best 6 last 24 rows 86 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc9 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-345438 | slw_fw_v1 | 5_2_route | 12.6 | last meaningful line 0.0 h ago (290/290 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-slw_hc2__cla3497502__cl16607c7a-4053792 | slw_hc2 | tt_setup_repair | 6.0 | repair_TNS best 1.50478e+06 last 1.50478e+06 rows 60 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-124233 | slw_st_b_v1 | 6_report | 14.8 | last meaningful line 0.0 h ago (109/109 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-2623449 | slw_st_b_v1 | 5_2_route | 13.7 | drt_violations best 92408 last 92408 rows 1 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc9 | otc-2127502-2153 | 2127502 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | so_1964235_ff_38915 | so_1964235_ff_38915 | signoff | 0.5 |  | NO-DATA: empty log |  |
| epyc9 | so_1964235_tt_38915 | so_1964235_tt_38915 | signoff | 0.5 |  | NO-DATA: empty log |  |
| epyc9 | tiles_tiles_head_T2_t16_8 | tiles_tiles_head_T2_t16_8 | drt | 0.1 | last meaningful line 0.0 h ago (360/360 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | tiles_tiles_head_T2_t9_26 | tiles_tiles_head_T2_t9_26 | drt | 0.1 | last meaningful line 0.0 h ago (251/251 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-cbx_q10__cl94a12200_h-554421 | cbx_q10 | 5_2_route | 2.3 | last meaningful line 0.3 h ago (274/275 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r1__t1__cl95b37463__pva3a8bfd1-1729290 | col_h10_r1__t1 | 3_4_place_resized | 0.6 | repair_Remaining best 58234 last 58234 rows 56 | YOUNG: stage 0.0 h < 1 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2cabd9a9-1903970 | col_h9_r1__t1 | 3_3_place_gp | 0.5 | overflow best 0.2944 last 0.2944 rows 33 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv637e5d47-2435655 | col_h9_r1__t1 | 4_1_cts | 0.2 | repair_Violations best 870 last 870 rows 13 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-col_h9_r1__t1__clf32cde8d__pvee46d7b8-133168 | col_h9_r1__t1 | tt_setup_repair | 2.4 | repair_TNS best 28184.3 last 28184.3 rows 200 | YOUNG: stage 0.6 h < 1 h |  |
| intel1 | dpkit-dsdv_slice_iq_C__t1-2184542 | dsdv_slice_iq_C__t1 | 1_2_yosys | 0.3 | last meaningful line 0.0 h ago (417/417 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-dsdv_slice_kv512_C__t1-2119964 | dsdv_slice_kv512_C__t1 | 1_2_yosys | 0.4 | last meaningful line 0.1 h ago (412/412 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv-664116 | kv3_pv | 5_1_grt | 2.3 | last meaningful line 0.8 h ago (271/1279 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel1 | dpkit-kv3_pve-854008 | kv3_pve | 5_1_grt | 2.3 | last meaningful line 0.5 h ago (273/1279 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel1 | dpkit-serdes__t12-2296376 | serdes__t12 | 1_2_yosys | 0.3 | last meaningful line 0.1 h ago (278/278 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-sle_fw_v2__cl69f5e854-2550131 | sle_fw_v2 | 2_1_floorplan | 0.2 | last meaningful line 0.0 h ago (105/105 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-sle_hc0__cl05696ed1-1959611 | sle_hc0 | 5_2_route | 14.9 | last meaningful line 0.3 h ago (295/296 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-460611 | sle_hc2 | postcts_gate_FF | 2.3 | last meaningful line 0.0 h ago (406/406 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-716230 | sle_st_a_v1 | postcts_gate_FF | 2.3 | last meaningful line 0.0 h ago (1042/1042 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel1 | dpkit-sle_stm_v1__cl27746664-2485754 | sle_stm_v1 | 5_2_route | 13.4 | last meaningful line 0.3 h ago (289/290 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel1 | dpkit-sle_stm_v1__cl27746664-760455 | sle_stm_v1 | postcts_gate_TT | 2.3 | last meaningful line 0.1 h ago (91574/91574 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel1 | dpkit-sle_su_c-862048 | sle_su_c | 5_1_grt | 2.3 | last meaningful line 0.1 h ago (286/299 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t30__cl1653104c-2283204 | slice_station__t30 | 3_3_place_gp | 0.3 | overflow best 0.2085 last 0.2214 rows 31 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-slice_station__t51-2160237 | slice_station__t51 | 3_3_place_gp | 0.3 | overflow best 0.2876 last 0.2876 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-slice_station__t52-3789341 | slice_station__t52 | 5_2_route | 12.6 | drt_violations best 2673 last 2673 rows 2 | YOUNG: evidence 5.9 h < 7.5 h |  |
| intel1 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-603473 | slw_fe_v1 | 4_1_cts | 2.3 | last meaningful line 0.0 h ago (8515/8515 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel1 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-795807 | slw_st_a_v1 | postcts_gate_FF | 2.3 | last meaningful line -0.0 h ago (35888/35888 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel1 | dpkit-slw_st_a_v2__clf4365a62-540939 | slw_st_a_v2 | 5_2_route | 2.3 | last meaningful line 0.0 h ago (142/142 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | otc-1944409-1450 | 1944409 | gen_lint_yosys | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | dpkit-cbn_q01__clab6e67f2-3327436 | cbn_q01 | tt_setup_repair_grt | 8.1 | repair_Viol best 1445 last 1445 rows 184 | YOUNG: stage 0.4 h < 1 h |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pv1a6ec9c2-2266118 | col_h10_r1__t1 | 4_2_tapbal_grt | 1.9 | last meaningful line 0.5 h ago (70/78 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-2255376 | col_h10_r1__t1 | 4_2_tapbal_grt | 1.9 | last meaningful line 1.0 h ago (70/85 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv16277ca6-2269104 | col_h10_r2__t1 | pregrt_ff_hold | 1.9 | repair_TNS best 62178 last 62178 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| intel2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4-2905121 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.8 | last meaningful line 0.0 h ago (97/97 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r2__t1__clce45cab5__pv6827937d-33349 | col_h9_r2__t1 | 3_5_place_dp | 0.5 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r2__t1__clce45cab5__pv7c30fd4e-21483 | col_h9_r2__t1 | 3_5_place_dp | 0.5 | last meaningful line 0.0 h ago (55/55 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_hub_Wi-279109 | kv3_hub_Wi | 3_4_place_resized | 5.0 | last meaningful line 0.2 h ago (662/662 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v6n-1662989 | kv3_pv_v6n | 4_1_cts | 4.0 | last meaningful line 0.1 h ago (8087/8087 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| intel2 | dpkit-serdes__t12-709119 | serdes__t12 | 1_2_yosys | 0.4 | last meaningful line 0.2 h ago (308/308 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-serdes__t13-3793654 | serdes__t13 | 2_1_floorplan | 0.6 | repair_Viol best 142 last 142 rows 95 | YOUNG: stage 0.0 h < 1 h |  |
| intel2 | dpkit-serdes__t14-1303136 | serdes__t14 | 3_1_place_gp_skip_io | 1.0 | overflow best 0.8835 last 0.8835 rows 25 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-serdes__t15__cla2127225-3921093 | serdes__t15 | synth_odb_v | 0.5 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-serdes__t15__cla3d02796-3332444 | serdes__t15 | 3_3_place_gp | 1.4 | overflow best 0.8341 last 0.8341 rows 18 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-serdes__t16-387287 | serdes__t16 | 1_2_yosys | 0.4 | last meaningful line 0.0 h ago (360/360 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-serdes__t1__clb45db5be-1160065 | serdes__t1 | 1_2_yosys | 0.3 | last meaningful line 0.2 h ago (351/351 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-serdes__t1__clfe1f0815-924186 | serdes__t1 | 1_2_yosys | 0.3 | last meaningful line 0.2 h ago (345/345 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-serdes__t2-1593847 | serdes__t2 | 3_1_place_gp_skip_io | 1.0 | overflow best 0.9382 last 0.947 rows 19 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-serdes__t3-1299456 | serdes__t3 | 3_1_place_gp_skip_io | 1.0 | overflow best 0.946 last 0.954 rows 12 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-serdes__t4-1192917 | serdes__t4 | 1_2_yosys | 0.3 | last meaningful line 0.1 h ago (345/345 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-sle_fw_v1__clf58b4dfb-2042900 | sle_fw_v1 | 5_2_route | 12.0 | last meaningful line 0.2 h ago (156/156 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-345626 | sle_st_b_v1 | 5_1_grt | 7.3 | last meaningful line 0.3 h ago (1312/2098 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t12-1658013 | slice_station__t12 | 3_5_place_dp | 0.2 | last meaningful line 0.0 h ago (67/67 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t38-1666486 | slice_station__t38 | 3_3_place_gp | 0.2 | last meaningful line 0.0 h ago (158/158 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t50__cl39451317-2429100 | slice_station__t50 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-2783471 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_5_place_dp | 4.6 | last meaningful line 3.0 h ago (46/46 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-816491 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 2.5 | overflow best 0.2983 last 0.4687 rows 367 | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-1304175 | svc_hi_dsdv_svc_pvso_entry__t2 | 1_2_yosys | 0.3 | last meaningful line 0.1 h ago (401/401 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-2622556 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_5_place_dp | 4.6 | last meaningful line 2.8 h ago (45/45 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-3121679 | svc_hi_dsdv_svc_rs__t1 | 2_4_floorplan_pdn | 0.7 | last meaningful line 0.0 h ago (35/35 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t2_att-782034 | svc_hi_dsdv_svc_rs__t2_att | 2_1_floorplan | 0.3 | repair_Viol best 4034 last 4034 rows 17 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-2656843 | svc_hi_dsdv_svc_rs__t3_rs | 3_5_place_dp | 4.6 | last meaningful line 3.8 h ago (47/47 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t4-2778084 | svc_hi_dsdv_svc_rs__t4 | 3_5_place_dp | 4.6 | last meaningful line 3.3 h ago (46/46 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t4_att-2630763 | svc_hi_dsdv_svc_rs__t4_att | 3_5_place_dp | 3.6 | last meaningful line 1.8 h ago (49/49 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t4_att-3911446 | svc_hi_dsdv_svc_rs__t4_att | 2_1_floorplan | 0.5 | repair_Viol best 4037 last 4037 rows 911 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t5-2646902 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 4.6 | last meaningful line 3.3 h ago (47/47 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t5_att-834016 | svc_hi_dsdv_svc_rs__t5_att | 2_1_floorplan | 0.3 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-3797706 | svc_hi_dsdv_svc_rs__t6 | 2_1_floorplan | 0.6 | repair_Viol best 4777 last 4777 rows 521 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-3518010 | svc_hi_dsdv_svc_rs__t6_rs | 3_5_place_dp | 4.5 | last meaningful line 3.3 h ago (47/47 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-2120699 | kv3_pc_v1 | 3_3_place_gp | 1.6 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-1002302 | col_h10_r1__t1 | 4_2_tapbal_grt | 1.2 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-1176519 | col_h10_r2__t1 | tt_setup_repair | 1.1 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc2 | dpkit-col_h10_r2__t1__cl99efd374__pv4c1f67ff-4078732 | col_h10_r2__t1 | pregrt_ff_hold | 2.0 |  | KEEP: col_h10_r2__t1__cl99efd374__pv4c1f67ff	S81-COL-INHERIT	representative (COORD 11- |  |
| intel1 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-126789 | col_h9_r1__t1 | tt_setup_repair | 2.4 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel1 | dpkit-col_h9_r2__t1__cl774acf45__pvea45273b-2195599 | col_h9_r2__t1 | 4_1_cts | 0.3 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel1 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv45d0c698-1865416 | col_h9_r2__t1 | 4_1_cts | 0.5 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadbd1880-1707406 | col_h9_r1__t1 | 4_1_cts | 0.5 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-405166 | ot_s81sl_leaf__t24 | 5_2_route | 12.4 | drt_violations best 284 last 284 rows 8 | before-window best 126848, window best 284 | PROGRESS: drt_violations improved 99.8 % in window |  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3390276 | col_h10_r2__t1 | 5_2_route | 12.3 | drt_violations best 4 last 4 rows 42 | before-window best 93708, window best 4 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc13 | dpkit-slw_su_l1__cla2a78701-985414 | slw_su_l1 | 5_2_route | 10.7 | drt_violations best 1 last 1 rows 51 | before-window best 134995, window best 1 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv6c1e320a-3027494 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.1 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv70f04488-3866701 | col_h9_r1__t1 | 4_1_cts | 0.5 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadb6c679-3995578 | col_h9_r1__t1 | 4_1_cts | 0.5 | repair_Violations best 0 last 0 rows 5 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-61406 | col_h9_r1__t1 | 4_1_cts | 0.3 | repair_Violations best 0 last 0 rows 7 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-serdes__t3-3302972 | serdes__t3 | 5_1_grt | 9.4 | repair_TNS best 0 last 0 rows 15 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-2520160 | sle_st_a_v2 | 5_2_route | 12.5 | drt_violations best 407 last 2217 rows 26 | before-window best 2658, window best 407 | PROGRESS: drt_violations improved 84.7 % in window |  |
| epyc7 | dpkit-sle_su_l1__cl5ea486db-2050807 | sle_su_l1 | 5_2_route | 12.7 | drt_violations best 1556 last 1875 rows 23 | before-window best 6509, window best 1556 | PROGRESS: drt_violations improved 76.1 % in window |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-138317 | col_h10_r0_p1__t1 | pregrt_ff_hold | 7.7 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-3752328 | col_h10_r1__t1 | 4_2_tapbal_grt | 4.0 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r2__t1__clb8d86cd5__pv6a2b031b-174862 | col_h9_r2__t1 | 4_1_cts | 0.3 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-sle_st_a_v1__cl67389ecd-3469483 | sle_st_a_v1 | 5_2_route | 14.9 | drt_violations best 1 last 1 rows 50 | before-window best 74061, window best 1 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-3920551 | sle_ctl | 4_1_cts | 6.1 | last meaningful line 1.0 h ago (16296/16296 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-sle_st_a_v2__pv4242de79-569615 | sle_st_a_v2 | 5_2_route | 12.5 | drt_violations best 95 last 95 rows 30 | before-window best 1988, window best 95 | PROGRESS: drt_violations improved 95.2 % in window |  |
| epyc9 | dpkit-slw_su_l1__clcc9d0155-2238445 | slw_su_l1 | 5_2_route | 11.2 | drt_violations best 3 last 3 rows 50 | before-window best 132412, window best 3 | PROGRESS: drt_violations improved 100.0 % in window |  |
| intel1 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-1929478 | col_h10_r1__t1 | 4_1_cts | 0.5 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-1715164 | col_h10_r2__t1 | 3_5_place_dp | 0.6 | repair_Violations best 0 last 0 rows 30 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-col_h10_r2__t1__cl99efd374__pv7a8a5452-1817143 | col_h10_r2__t1 | 4_1_cts | 0.5 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11c696bc-1787443 | col_h9_r1__t1 | 4_1_cts | 0.5 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-2991586 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.9 | repair_Violations best 0 last 0 rows 5 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv06a1adf6-1795633 | col_h9_r2__t1 | 4_1_cts | 0.5 | repair_Violations best 0 last 0 rows 5 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pvb3f647ea-1810171 | col_h9_r2__t1 | 3_5_place_dp | 0.5 | repair_Violations best 0 last 0 rows 14 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-sle_fw_v1__cl9d029624-1144535 | sle_fw_v1 | 5_1_grt | 11.7 | repair_TNS best 0 last 0 rows 2 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel1 | dpkit-sle_st_a_v1__cl67389ecd-2483051 | sle_st_a_v1 | 5_2_route | 13.4 | drt_violations best 3 last 3 rows 25 | before-window best 74061, window best 3 | PROGRESS: drt_violations improved 100.0 % in window |  |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | STATUS | 12.5 | last meaningful line 3.4 h ago (9/9 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv047ea3b3-2270089 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.9 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-kv3_sys_c-1658254 | kv3_sys_c | 5_1_grt | 4.0 | repair_TNS best 0 last 0 rows 38 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
