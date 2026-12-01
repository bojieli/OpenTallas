# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-01 14:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 4, 'UNSIGNABLE': 1, 'GRT-LABEL': 25, 'NO-DATA': 6, 'YOUNG': 249, 'EXCLUDED': 1, 'KEEP': 7, 'PROGRESS': 30}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | drdfull_full5_qc_7b32_drt | drdfull_full5_qc_7b32_drt | drt | 11.4 | last meaningful line 11.0 h ago (1436/1436 lines) | NO-PROGRESS: no new non-iteration log line for 11.0 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| epyc13 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-3270137 | col_h10_r1__t1 | 5_1_grt | 12.6 | grt rounds 5 overflow 5:24473 -> 10:17586 -> 15:15675 -> 20:12652 -> 25:18865 | UNSIGNABLE: GRT overflow flat: overflow 12652 at iteration 20 -> 18865 at iteration 25: flat | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc7 | dpkit-serdes__t1__clb45db5be-2332171 | serdes__t1 | 5_1_grt | 10.5 | last meaningful line 8.0 h ago (280/1319 lines) | NO-PROGRESS: no new non-iteration log line for 8.0 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| epyc7 | dpkit-serdes__t1__clfe1f0815-2810353 | serdes__t1 | 5_1_grt | 10.2 | last meaningful line 7.7 h ago (282/1326 lines) | NO-PROGRESS: no new non-iteration log line for 7.7 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| epyc7 | dpkit-serdes__t4-2810476 | serdes__t4 | 5_1_grt | 10.2 | last meaningful line 7.7 h ago (282/1319 lines) | NO-PROGRESS: no new non-iteration log line for 7.7 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| epyc10 | dpkit-kv3_pv_v2ne-2539065 | kv3_pv_v2ne | 5_1_grt | 11.0 | grt rounds 2 overflow 5:59949 -> 10:37334 | GRT-LABEL: DESIGN-FAIL: overflow 37334 at round 10 > 1000 |  |
| epyc13 | dpkit-coll_core-3320511 | coll_core | 5_1_grt | 6.5 | grt rounds 2 overflow 5:23111 -> 10:7248 | GRT-LABEL: DESIGN-FAIL: overflow 7248 at round 10 > 1000 |  |
| epyc13 | dpkit-kv3_pv_v4ne-1118323 | kv3_pv_v4ne | 5_1_grt | 10.8 | grt rounds 2 overflow 5:51454 -> 10:34921 | GRT-LABEL: DESIGN-FAIL: overflow 34921 at round 10 > 1000 |  |
| epyc13 | dpkit-ot_s81sl_leaf__t26-3516501 | ot_s81sl_leaf__t26 | 5_1_grt | 3.7 | grt rounds 2 overflow 5:75679 -> 10:51152 | GRT-LABEL: DESIGN-FAIL: overflow 51152 at round 10 > 1000 |  |
| epyc2 | dpkit-cbn_q01__cld9ff4c40-978174 | cbn_q01 | 5_1_grt | 13.2 | grt rounds 2 overflow 5:1235 -> 10:1138 | GRT-LABEL: DESIGN-FAIL: overflow 1138 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hgi_v6-3609559 | kv3_hgi_v6 | 5_1_grt | 6.8 | grt rounds 2 overflow 5:47474 -> 10:35975 | GRT-LABEL: DESIGN-FAIL: overflow 35975 at round 10 > 1000 |  |
| epyc2 | dpkit-serdes__t13-1541219 | serdes__t13 | 5_1_grt | 4.6 | grt rounds 5 overflow 5:28464 -> 10:23057 -> 15:18392 -> 20:15455 -> 25:12814 | GRT-LABEL: DESIGN-FAIL: overflow 23057 at round 10 > 1000 |  |
| epyc7 | dpkit-cbf_q00__cl1b5a6458-4009098 | cbf_q00 | 5_1_grt | 14.4 | grt rounds 2 overflow 5:19155 -> 10:1237 | GRT-LABEL: DESIGN-FAIL: overflow 1237 at round 10 > 1000 |  |
| epyc7 | dpkit-cbf_q00_s2-2059161 | cbf_q00_s2 | 5_1_grt | 13.2 | grt rounds 2 overflow 5:92429 -> 10:38922 | GRT-LABEL: DESIGN-FAIL: overflow 38922 at round 10 > 1000 |  |
| epyc7 | dpkit-cbf_q11-492500 | cbf_q11 | 5_1_grt | 14.0 | grt rounds 2 overflow 5:10912 -> 10:3118 | GRT-LABEL: DESIGN-FAIL: overflow 3118 at round 10 > 1000 |  |
| epyc7 | dpkit-kv3_pv_v4e-2393748 | kv3_pv_v4e | 5_1_grt | 10.4 | grt rounds 2 overflow 5:44871 -> 10:33638 | GRT-LABEL: DESIGN-FAIL: overflow 33638 at round 10 > 1000 |  |
| epyc7 | dpkit-serdes__t13-2563980 | serdes__t13 | 5_1_grt | 10.3 | grt rounds 7 overflow 10:23057 -> 15:18392 -> 20:15455 -> 25:12814 -> 30:6989 -> 35:5590 | GRT-LABEL: DESIGN-FAIL: overflow 23057 at round 10 > 1000 |  |
| epyc7 | dpkit-serdes__t14-2622961 | serdes__t14 | 5_1_grt | 10.3 | grt rounds 7 overflow 10:6479 -> 15:3356 -> 20:2552 -> 25:1784 -> 30:912 -> 35:690 | GRT-LABEL: DESIGN-FAIL: overflow 6479 at round 10 > 1000 |  |
| epyc7 | dpkit-serdes__t15__cla3d02796-910600 | serdes__t15 | 5_1_grt | 3.1 | grt rounds 4 overflow 5:30323 -> 10:8448 -> 15:4249 -> 20:3493 | GRT-LABEL: DESIGN-FAIL: overflow 8448 at round 10 > 1000 |  |
| epyc9 | dpkit-cbn_q11__cl5cc92dfe-1662867 | cbn_q11 | 5_1_grt | 14.4 | grt rounds 2 overflow 5:3980 -> 10:1418 | GRT-LABEL: DESIGN-FAIL: overflow 1418 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hg_v1p3__r838481cd7-3131396 | kv3_hg_v1p3__r838481cd7 | 5_1_grt | 13.8 | grt rounds 2 overflow 5:71256 -> 10:50100 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-kv3_hgi-4183315 | kv3_hgi | 5_1_grt | 6.1 | grt rounds 2 overflow 5:16625 -> 10:13186 | GRT-LABEL: DESIGN-FAIL: overflow 13186 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v2__cl2862d491-2558076 | kv3_hgi_v2 | 5_1_grt | 7.6 | grt rounds 2 overflow 5:16055 -> 10:15095 | GRT-LABEL: DESIGN-FAIL: overflow 15095 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v3-3786661 | kv3_hgi_v3 | 5_1_grt | 6.5 | grt rounds 2 overflow 5:54753 -> 10:24649 | GRT-LABEL: DESIGN-FAIL: overflow 24649 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v4-3782081 | kv3_hgi_v4 | 5_1_grt | 6.5 | grt rounds 2 overflow 5:27273 -> 10:17536 | GRT-LABEL: DESIGN-FAIL: overflow 17536 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v7-3674681 | kv3_hgi_v7 | 5_1_grt | 6.6 | grt rounds 2 overflow 5:47073 -> 10:41220 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-kv3_pv_v6e-76847 | kv3_pv_v6e | 5_1_grt | 9.4 | grt rounds 2 overflow 5:58887 -> 10:45596 | GRT-LABEL: DESIGN-FAIL: overflow 45596 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_hgi_v8-693418 | kv3_hgi_v8 | 5_1_grt | 7.4 | grt rounds 2 overflow 5:60066 -> 10:42011 | GRT-LABEL: DESIGN-FAIL: overflow 42011 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_pv_v6ne-2580796 | kv3_pv_v6ne | 5_1_grt | 11.4 | grt rounds 2 overflow 5:77102 -> 10:41145 | GRT-LABEL: DESIGN-FAIL: overflow 41145 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_pv_v8-3662875 | kv3_pv_v8 | 5_1_grt | 10.7 | grt rounds 2 overflow 5:55716 -> 10:38318 | GRT-LABEL: DESIGN-FAIL: overflow 38318 at round 10 > 1000 |  |
| epyc10 | ap-ageom-kw-kv3-pv-v12e-dump-3049060 | kv3-pv-v12e-dump | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2700257 | col_h9_r1__t1 | 5_1_grt | 10.9 | repair_TNS best 378118 last 378118 rows 4 | YOUNG: stage 0.7 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadbd1880-1707406 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.7 | last meaningful line 0.0 h ago (71/77 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-2120088 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.5 | last meaningful line 0.0 h ago (71/74 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-2397076 | col_h9_r2__t1 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (5218/5218 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv1aac64f0-1135364 | col_h9_r2__t1 | tt_setup_repair | 1.1 | repair_TNS best 59504.2 last 59504.2 rows 192 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t1-2529437 | dsdv_slice_c1x_C__t1 | sdc_lint | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t10-1713821 | dsdv_slice_c1x_C__t10 | 3_5_place_dp | 5.4 | last meaningful line 1.0 h ago (49/49 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t3-2755316 | dsdv_slice_c1x_C__t3 | sdc_lint | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t4-3020746 | dsdv_slice_c1x_C__t4 | sdc_lint | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t5-2484344 | dsdv_slice_c1x_C__t5 | 3_5_place_dp | 4.9 | last meaningful line 0.5 h ago (47/47 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t6-2683532 | dsdv_slice_c1x_C__t6 | 1_1_yosys_canonicalize | 2.6 | last meaningful line 0.0 h ago (237/237 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t7-2930072 | dsdv_slice_c1x_C__t7 | sdc_lint | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t8-2963856 | dsdv_slice_c1x_C__t8 | 3_4_place_resized | 4.6 | repair_Remaining best 216691 last 216691 rows 183 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t9-2252328 | dsdv_slice_c1x_C__t9 | 3_5_place_dp | 5.1 | last meaningful line 0.0 h ago (98/98 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c3x_C__t1-918321 | dsdv_slice_c3x_C__t1 | 3_5_place_dp | 6.0 | last meaningful line 1.8 h ago (48/48 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepe_mu_C__t1-2401923 | dsdv_slice_lepe_mu_C__t1 | 2_1_floorplan | 2.7 | last meaningful line 0.0 h ago (101/101 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mu_C__t1-2210369 | dsdv_slice_lepw_mu_C__t1 | sdc_lint | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mus_C__t1-2244735 | dsdv_slice_lepw_mus_C__t1 | sdc_lint | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-serdes__t2-1367671 | serdes__t2 | 3_3_place_gp | 0.9 | last meaningful line 0.0 h ago (56/56 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-3104691 | sle_hc0 | 5_2_route | 10.7 | last meaningful line 0.1 h ago (155/155 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-127165 | sle_hc2 | 5_2_route | 12.8 | drt_violations best 80004 last 80004 rows 1 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t40__clc8fb2c8c-1951230 | slice_station__t40 | 3_5_place_dp | 0.6 | last meaningful line 0.0 h ago (86/86 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t51-353325 | slice_station__t51 | 5_2_route | 12.7 | drt_violations best 11614 last 11614 rows 3 | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-374123 | slw_fe_v2 | postcts_gate_FF | 12.7 | last meaningful line 0.0 h ago (1590/1590 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t3-618106 | svc_lo_dsdv_svc_rs__t3 | 2_4_floorplan_pdn | 1.4 | last meaningful line 0.1 h ago (47/47 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t4-491665 | svc_lo_dsdv_svc_rs__t4 | 3_1_place_gp_skip_io | 1.5 | overflow best 0.9597 last 0.9597 rows 5 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t5-698609 | svc_lo_dsdv_svc_rs__t5 | 2_4_floorplan_pdn | 1.3 | last meaningful line 0.0 h ago (100/100 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t6-574446 | svc_lo_dsdv_svc_rs__t6 | 2_4_floorplan_pdn | 1.4 | last meaningful line 0.0 h ago (48/48 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | tiles_tiles_head_T2_t16_3 | tiles_tiles_head_T2_t16_3 | drt | 0.0 | last meaningful line 0.0 h ago (257/257 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-cbf_q01-2184719 | cbf_q01 | 5_2_route | 4.6 | drt_violations best 20120 last 20120 rows 2 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc13 | dpkit-cbn_q01__cldd6ea846-181256 | cbn_q01 | 2_4_floorplan_pdn | 0.1 | last meaningful line -0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-cbn_q11__cl49ae4555-3274788 | cbn_q11 | 3_5_place_dp | 0.9 | last meaningful line 0.0 h ago (145/145 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r2__t1__cl774acf45__pv11b6518d-501177 | col_h9_r2__t1 | 5_2_route | 2.9 | drt_violations best 61790 last 61790 rows 1 | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc13 | dpkit-coll_core-3405214 | coll_core | pregrt_ff_hold | 3.8 | repair_TNS best 32116 last 32116 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-hd_lep0N-701141 | hd_lep0N | postcts_gate_TT | 14.5 | last meaningful line 0.0 h ago (535/535 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hub_Wi-1576005 | kv3_hub_Wi | 3_3_place_gp | 2.2 | last meaningful line 0.2 h ago (529/529 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hub_Wi-2707817 | kv3_hub_Wi | 3_1_place_gp_skip_io | 1.4 | overflow best 0.9962 last 0.9962 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | dpkit-kv3_pv_v1e-3594626 | kv3_pv_v1e | 4_1_cts | 0.7 | last meaningful line 0.1 h ago (7439/7439 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v4n-3718630 | kv3_pv_v4n | 4_1_cts | 0.6 | repair_Viol best 927 last 927 rows 579 | YOUNG: stage 0.5 h < 1 h |  |
| epyc13 | dpkit-kv3_pve-3419497 | kv3_pve | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (5810/5810 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t12-2219523 | ot_s81sl_leaf__t12 | 5_1_grt | 4.6 | last meaningful line 0.2 h ago (282/1288 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t2-1868698 | ot_s81sl_leaf__t2 | 5_1_grt | 4.8 | last meaningful line 1.0 h ago (284/1293 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t23-1239201 | ot_s81sl_leaf__t23 | pregrt_ff_hold | 2.4 | last meaningful line 0.0 h ago (77/77 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t24__cl2456157b-1222554 | ot_s81sl_leaf__t24 | 5_1_grt | 2.4 | last meaningful line 0.1 h ago (168/168 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t3-3224614 | ot_s81sl_leaf__t3 | 5_1_grt | 6.6 | last meaningful line 0.5 h ago (286/1292 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t42-3003862 | ot_s81sl_leaf__t42 | 5_2_route | 6.7 | last meaningful line 0.1 h ago (274/275 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t5-1075919 | ot_s81sl_leaf__t5 | 5_1_grt | 2.5 | last meaningful line 0.3 h ago (277/1283 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t56-2871617 | ot_s81sl_leaf__t56 | pregrt_ff_hold | 4.1 | repair_Violations best 3795 last 3840 rows 36 | YOUNG: evidence 1.2 h < 2.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t61-1124277 | ot_s81sl_leaf__t61 | pregrt_ff_hold | 2.5 | repair_TNS best 807414 last 807414 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t65-3277649 | ot_s81sl_leaf__t65 | pregrt_ff_hold | 3.9 | repair_TNS best 1.56795e+06 last 1.56795e+06 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| epyc13 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-1419669 | slw_hc3 | 4_1_cts | 2.3 | last meaningful line 0.2 h ago (7176/7176 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc13 | tiles_tiles_head_T2_t14_6 | tiles_tiles_head_T2_t14_6 | drt | 0.1 | last meaningful line -0.0 h ago (318/318 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | tiles_tiles_head_T2_t18_27 | tiles_tiles_head_T2_t18_27 | drt | 0.0 | last meaningful line 0.0 h ago (354/354 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | tiles_tiles_head_T2_t3_25 | tiles_tiles_head_T2_t3_25 | drt | 0.0 | last meaningful line 0.0 h ago (200/200 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | tiles_tiles_head_T2_t9_3 | tiles_tiles_head_T2_t9_3 | drt | 0.0 | last meaningful line -0.0 h ago (251/251 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | tiles_tiles_s81_T_plan | tiles_tiles_s81_T_plan | plan | 2.0 | last meaningful line 2.0 h ago (10/10 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc2 | dpkit-cbn_q00__cld7bf7197-2817360 | cbn_q00 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv6a7ae122-4075228 | col_h10_r1__t1 | 4_2_tapbal_grt | 2.3 | last meaningful line 1.3 h ago (70/115 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-1000392 | col_h10_r1__t1 | 4_2_tapbal_grt | 1.4 | last meaningful line 0.5 h ago (70/82 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pvf724da2a-1174491 | col_h10_r1__t1 | 4_2_tapbal_grt | 1.3 | last meaningful line 0.3 h ago (70/76 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvcd889288-4077441 | col_h10_r2__t1 | pregrt_ff_hold | 2.3 | repair_TNS best 165134 last 165134 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bab1162-304119 | col_h9_r1__t1 | tt_setup_repair | 2.0 | repair_TNS best 88244.2 last 88244.2 rows 133 | YOUNG: stage 0.3 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv152ea348-302867 | col_h9_r1__t1 | tt_setup_repair | 2.0 | repair_TNS best 59100.3 last 59100.3 rows 194 | YOUNG: stage 0.5 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-4080361 | col_h9_r1__t1 | tt_setup_repair | 2.3 | repair_TNS best 1749.84 last 1749.84 rows 12 | YOUNG: stage 0.6 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2ec9c8a9-2641195 | col_h9_r1__t1 | 3_3_place_gp | 0.2 | overflow best 0.5247 last 0.5247 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-3912693 | col_h9_r1__t1 | pregrt_ff_hold | 2.4 | repair_TNS best 36408.3 last 36408.3 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49636389-1240733 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.3 | last meaningful line 0.5 h ago (71/96 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8ea75ee5-508641 | col_h9_r1__t1 | tt_setup_repair | 1.8 | repair_TNS best 89112.8 last 89112.8 rows 137 | YOUNG: stage 0.3 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9c5966b7-2630774 | col_h9_r1__t1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (5280/5280 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pva2370bfd-3913298 | col_h9_r1__t1 | tt_setup_repair | 2.4 | repair_TNS best 441.274 last 441.274 rows 44 | YOUNG: stage 0.9 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvcb813ee7-2643128 | col_h9_r1__t1 | 3_3_place_gp | 0.2 | overflow best 0.521 last 0.521 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-3914126 | col_h9_r1__t1 | tt_setup_repair | 2.4 | repair_TNS best 56069 last 56069 rows 478 | YOUNG: stage 1.0 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf1445dce-1242559 | col_h9_r2__t1 | tt_setup_repair | 1.3 | repair_TNS best 15969 last 15969 rows 209 | YOUNG: stage 0.4 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvf079625b-1311607 | col_h9_r2__t1 | tt_setup_repair | 1.2 | repair_TNS best 61068.1 last 61068.1 rows 136 | YOUNG: stage 0.3 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv9e92407b-2645650 | col_h9_r2__t1 | 3_3_place_gp | 0.2 | overflow best 0.4661 last 0.4725 rows 10 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvd2454d1a-2455881 | col_h9_r2__t1 | 3_4_place_resized | 0.4 | last meaningful line 0.0 h ago (52/52 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvfd79e8b6-3915587 | col_h9_r2__t1 | pregrt_ff_hold | 2.4 | repair_TNS best 83550.7 last 83550.7 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc2 | dpkit-coll_core-40999 | coll_core | hat_gate_after_FF | 10.1 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-dsdv_slice_lepe_mu_LP__t2-900981 | dsdv_slice_lepe_mu_LP__t2 | tt_setup_repair | 1.5 | repair_TNS best 50264.6 last 50264.6 rows 92 | YOUNG: stage 0.3 h < 1 h |  |
| epyc2 | dpkit-dsdv_slice_lepe_nh_mus_LP__t1-206087 | dsdv_slice_lepe_nh_mus_LP__t1 | pregrt_ff_hold | 2.0 | repair_TNS best 21654.8 last 21654.8 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc2 | dpkit-hd_mesh-3644787 | hd_mesh | tt_setup_repair | 2.6 | repair_TNS best 231322 last 231322 rows 513 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hgi_v2__cle0015330-3132492 | kv3_hgi_v2 | 5_2_route | 7.3 | drt_violations best 194919 last 194919 rows 1 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v4-1135541 | kv3_pv_v4 | 5_1_grt | 13.1 | last meaningful line 0.3 h ago (278/1284 lines) | YOUNG: evidence 1.0 h < 6 h |  |
| epyc2 | dpkit-ot_s81sl_kv_leaf__t5-4081900 | ot_s81sl_kv_leaf__t5 | 5_1_grt | 2.3 | last meaningful line 0.0 h ago (159/159 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-4091062 | ot_s81sl_leaf__t24 | pregrt_ff_hold | 2.3 | repair_TNS best 715964 last 715964 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc2 | dpkit-ot_s81sl_leaf__t32-137377 | ot_s81sl_leaf__t32 | pregrt_ff_hold | 2.1 | last meaningful line 0.0 h ago (80/80 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| epyc2 | dpkit-ot_s81sl_leaf__t6-1381965 | ot_s81sl_leaf__t6 | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (10220/10221 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc2 | dpkit-serdes__t13-1541515 | serdes__t13 | 5_1_grt | 4.6 | last meaningful line 0.5 h ago (282/1291 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc2 | dpkit-serdes__t14-1208863 | serdes__t14 | 5_1_grt | 4.9 | last meaningful line 0.2 h ago (1331/1917 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc2 | dpkit-serdes__t1__clfe1f0815-1960091 | serdes__t1 | 2_4_floorplan_pdn | 0.7 | last meaningful line 0.0 h ago (104/104 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-1644111 | sle_hc0 | 5_2_route | 8.7 | last meaningful line 0.2 h ago (298/299 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc2 | dpkit-sle_st_a_v1__cl989804f6__cl18eece69-3650382 | sle_st_a_v1 | 5_1_grt | 2.6 | last meaningful line 0.0 h ago (164/164 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-1570651 | sle_st_a_v2 | 5_2_route | 4.5 | drt_violations best 68092 last 68092 rows 1 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t29__clc7772371-2387068 | slice_station__t29 | 3_5_place_dp | 0.4 | last meaningful line 0.0 h ago (130/130 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t49-2386173 | slice_station__t49 | 3_3_place_gp | 0.4 | overflow best 0.2557 last 0.2623 rows 38 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-slw_fw_v3-2843977 | slw_fw_v3 | abstract_exact | 15.1 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | otc-3623340-4027 | 3623340 | signoff | 2.7 | last meaningful line 2.6 h ago (3/3 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc2 | tiles_tiles_head_T2_t10_25 | tiles_tiles_head_T2_t10_25 | drt | 0.0 | last meaningful line 0.0 h ago (196/196 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | tiles_tiles_head_T2_t11_27 | tiles_tiles_head_T2_t11_27 | drt | 0.0 | last meaningful line 0.0 h ago (264/264 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | tiles_tiles_head_T2_t13_3 | tiles_tiles_head_T2_t13_3 | drt | 0.0 | last meaningful line 0.0 h ago (255/255 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | tiles_tiles_head_T2_t14_13 | tiles_tiles_head_T2_t14_13 | drt | 0.1 | last meaningful line 0.0 h ago (204/204 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_head_T2_t14_20 | tiles_tiles_head_T2_t14_20 | drt | 0.1 | last meaningful line 0.0 h ago (255/255 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_head_T2_t15_26 | tiles_tiles_head_T2_t15_26 | drt | 0.1 | last meaningful line 0.0 h ago (319/319 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_head_T2_t15_27 | tiles_tiles_head_T2_t15_27 | drt | 0.0 | last meaningful line 0.0 h ago (247/247 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | tiles_tiles_head_T2_t17_25 | tiles_tiles_head_T2_t17_25 | drt | 0.0 | last meaningful line 0.0 h ago (244/244 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | tiles_tiles_head_T2_t19_3 | tiles_tiles_head_T2_t19_3 | drt | 0.0 | last meaningful line 0.0 h ago (196/196 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | tiles_tiles_head_T2_t23_27 | tiles_tiles_head_T2_t23_27 | drt | 0.0 | last meaningful line 0.0 h ago (202/202 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | tiles_tiles_head_T2_t27_2 | tiles_tiles_head_T2_t27_2 | drt | 0.0 | last meaningful line 0.0 h ago (260/260 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | tiles_tiles_head_T2_t28_27 | tiles_tiles_head_T2_t28_27 | drt | 0.0 | last meaningful line 0.0 h ago (204/204 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv6c1e320a-3027494 | col_h9_r1__t1 | tt_setup_repair | 1.6 | repair_TNS best 122927 last 122927 rows 174 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv70f04488-3866701 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.0 | last meaningful line 0.3 h ago (71/96 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadb6c679-3995578 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.0 | last meaningful line 0.0 h ago (115/115 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-61406 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.8 | last meaningful line 0.1 h ago (71/83 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvfef7c177-1281192 | col_h9_r2__t1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (290/290 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvc6132d1e-1256073 | col_h9_r2__t1 | 3_3_place_gp | 0.2 | overflow best 0.5199 last 0.5199 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pve0486b40-1081151 | col_h9_r2__t1 | 3_3_place_gp | 0.3 | overflow best 0.3095 last 0.3095 rows 33 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pve171243a-1553517 | col_h9_r2__t1 | 2_1_floorplan | 0.0 | last meaningful line 0.0 h ago (49/49 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvf390b1f5-1534201 | col_h9_r2__t1 | 2_1_floorplan | 0.1 | repair_Viol best 2770 last 2770 rows 128 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t15-3467508 | ot_s81sl_leaf__t15 | 5_2_route | 4.3 | last meaningful line 0.3 h ago (281/282 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-1287332 | ot_s81sl_leaf__t24 | 5_2_route | 5.8 | last meaningful line 0.1 h ago (291/292 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t38-1286694 | ot_s81sl_leaf__t38 | 5_2_route | 5.8 | last meaningful line 0.2 h ago (286/287 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t40__cl86ea32b3__sid5S-90375 | ot_s81sl_leaf__t40 | 5_2_route | 6.5 | drt_violations best 70464 last 70464 rows 2 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t12-2022557 | serdes__t12 | 5_1_grt | 10.7 | last meaningful line 1.2 h ago (281/1310 lines) | YOUNG: evidence 1.6 h < 6 h |  |
| epyc7 | dpkit-serdes__t15__cla3d02796-4046220 | serdes__t15 | 3_1_place_gp_skip_io | 0.9 | overflow best 0.5254 last 0.5254 rows 36 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-serdes__t2-2020346 | serdes__t2 | 5_1_grt | 10.7 | last meaningful line -0.0 h ago (154/154 lines) | YOUNG: evidence 0.1 h < 6 h |  |
| epyc7 | dpkit-sle_hc0__cl05696ed1-1684369 | sle_hc0 | 5_2_route | 13.5 | drt_violations best 22 last 22 rows 23 | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t7__cl945bc067-1276420 | slice_station__t7 | 3_3_place_gp | 0.2 | overflow best 0.2085 last 0.2206 rows 33 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-slw_hc2__cla3497502__cldc737267-1554141 | slw_hc2 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t1-3370880 | svc_hi_dsdv_svc_rs__t1 | 3_3_place_gp | 1.4 | overflow best 0.6625 last 0.6625 rows 30 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | tiles_tiles_head_T2_t12_3 | tiles_tiles_head_T2_t12_3 | drt | 0.1 | last meaningful line 0.0 h ago (265/265 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_tiles_head_T2_t16_25 | tiles_tiles_head_T2_t16_25 | drt | 0.0 | last meaningful line 0.0 h ago (204/204 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | tiles_tiles_head_T2_t18_25 | tiles_tiles_head_T2_t18_25 | drt | 0.0 | last meaningful line 0.0 h ago (250/250 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | tiles_tiles_head_T2_t27_1 | tiles_tiles_head_T2_t27_1 | drt | 0.0 | last meaningful line 0.0 h ago (429/429 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-1330423 | col_h10_r1__t1 | 4_2_tapbal_grt | 1.8 | last meaningful line 1.0 h ago (70/117 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-3752328 | col_h10_r1__t1 | tt_setup_repair | 4.3 | repair_TNS best 1662.79 last 1662.79 rows 71 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv86f5e3b9-470278 | col_h10_r1__t1 | 4_2_tapbal_grt | 2.2 | last meaningful line 1.3 h ago (70/122 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pve28d14fa-160242 | col_h10_r1__t1 | 4_1_cts | 0.6 | repair_Violations best 10 last 73 rows 13 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-680849 | col_h10_r2__t1 | pregrt_ff_hold | 2.1 | repair_TNS best 30404.8 last 30404.8 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| epyc8 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-2528883 | col_h9_r0_p4__t1 | 5_1_grt | 8.9 | repair_Remaining best 135482 last 135482 rows 107 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | pregrt_ff_hold | 4.3 | repair_TNS best 172512 last 172512 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11dcdcd2-969697 | col_h9_r1__t1 | tt_setup_repair | 2.0 | repair_TNS best 67193 last 67193 rows 180 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8aaf8508-996501 | col_h9_r1__t1 | tt_setup_repair | 2.0 | repair_TNS best 49274.7 last 49274.7 rows 229 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pv3b9ba75c-4161688 | col_h9_r1__t1 | pregrt_ff_hold | 2.4 | repair_TNS best 72250.3 last 72250.3 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_LP__t2-362848 | dsdv_slice_lepw_mus_LP__t2 | tt_setup_repair | 2.3 | repair_TNS best 164208 last 164208 rows 220 | YOUNG: stage 0.7 h < 1 h |  |
| epyc8 | dpkit-kv3_hg_v1__r889141819-2391842 | kv3_hg_v1__r889141819 | 5_1_grt | 5.0 | last meaningful line 0.1 h ago (304/317 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1__r8dffc461a-2072083 | kv3_hg_v1__r8dffc461a | 5_1_grt | 5.1 | last meaningful line 0.5 h ago (318/1323 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p3__r81da466fe-2379230 | kv3_hg_v1p3__r81da466fe | 5_1_grt | 5.0 | last meaningful line 0.3 h ago (318/320 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p3__r838481cd7-2675988 | kv3_hg_v1p3__r838481cd7 | 5_1_grt | 4.8 | last meaningful line 0.0 h ago (318/320 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p5-2398632 | kv3_hg_v1p5 | 5_1_grt | 4.9 | last meaningful line 0.8 h ago (318/1324 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p6-2401073 | kv3_hg_v1p6 | 5_1_grt | 4.9 | last meaningful line 0.0 h ago (200/200 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hub_Eo-1873031 | kv3_hub_Eo | 4_1_cts | 3.3 | last meaningful line 0.0 h ago (10909/10909 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hub_Wo-1725772 | kv3_hub_Wo | 4_1_cts | 3.4 | last meaningful line 0.0 h ago (11745/11746 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v4e-2835659 | kv3_pv_v4e | 5_1_grt | 8.7 | last meaningful line 1.8 h ago (284/1294 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | dpkit-seqhost__t1-566811 | seqhost__t1 | 5_2_route | 11.8 | drt_violations best 186647 last 186647 rows 1 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2091321 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_5_place_dp | 5.1 | last meaningful line 2.3 h ago (49/49 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t3-2048145 | svc_hi_dsdv_svc_rs__t3 | 3_5_place_dp | 5.1 | last meaningful line 2.8 h ago (49/49 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2904017 | svc_lo_dsdv_svc_rs_w__t1 | 3_5_place_dp | 4.7 | last meaningful line 1.3 h ago (63/63 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | eco2-base-2392827 | eco2-base | signoff | 3.1 | last meaningful line 3.0 h ago (3/3 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc8 | eco2-base-4131340 | eco2-base | - | 2.4 |  | NO-DATA: no log found |  |
| epyc8 | so_3705500_ff_27397 | so_3705500_ff_27397 | signoff | 0.9 |  | NO-DATA: empty log |  |
| epyc8 | so_3705500_tt_27397 | so_3705500_tt_27397 | signoff | 0.9 |  | NO-DATA: empty log |  |
| epyc8 | tiles_tiles_head_T2_t18_3 | tiles_tiles_head_T2_t18_3 | drt | 0.0 | last meaningful line 0.0 h ago (248/248 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2475521 | col_h9_r0_p2__t1 | tt_setup_repair | 3.9 | repair_TNS best 9630.08 last 9630.08 rows 152 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pvafa6f454-2981004 | col_h9_r1__t1 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (237/237 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg-820898 | kv3_hg | 5_1_grt | 5.4 | last meaningful line 2.3 h ago (310/1320 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1__r88f4bfb40-3736150 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 6.5 | last meaningful line 2.0 h ago (318/1328 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p3__r838481cd7-1516756 | kv3_hg_v1p3__r838481cd7 | 4_1_cts | 1.1 | last meaningful line 0.1 h ago (6957/6957 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p3__r8c662a835-1367745 | kv3_hg_v1p3__r8c662a835 | 4_1_cts | 1.2 | last meaningful line 0.1 h ago (7234/7234 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v1__cl141fc26e-1313175 | kv3_hgi_v1 | 5_1_grt | 1.3 | last meaningful line 0.0 h ago (162/162 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v1__cl42bc8b12-706140 | kv3_hgi_v1 | 5_1_grt | 1.8 | last meaningful line 0.8 h ago (299/1309 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_C-1659075 | kv3_hub_C | 3_5_place_dp | 14.4 | last meaningful line 3.3 h ago (59/59 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v8e-3464342 | kv3_pv_v8e | tt_setup_repair_grt | 13.6 | repair_Violations best 113 last 139 rows 151 | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc9 | dpkit-native59-1032838 | native59 | 5_2_route | 12.4 | drt_violations best 105682 last 105682 rows 1 | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc9 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-3275677 | sle_hc0 | 6_report | 13.7 | last meaningful line 0.1 h ago (154/154 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-sle_sc_v1__cl115da35f-3391247 | sle_sc_v1 | 5_2_route | 13.6 | drt_violations best 13770 last 13770 rows 3 | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc9 | dpkit-slice_station__t36-2122722 | slice_station__t36 | 3_3_place_gp | 0.6 | overflow best 0.1981 last 0.1981 rows 39 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-slice_station__t50__cld84c9e24-2580143 | slice_station__t50 | 3_3_place_gp | 0.3 | overflow best 0.1994 last 0.1994 rows 21 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2543606 | slw_fe_v1 | tt_setup_repair_grt | 14.0 | repair_Violations best 6 last 24 rows 86 | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc9 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-345438 | slw_fw_v1 | 5_2_route | 12.9 | last meaningful line 0.1 h ago (298/299 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-slw_hc2__cla3497502__cl16607c7a-4053792 | slw_hc2 | tt_setup_repair | 6.3 | repair_TNS best 1.1748e+06 last 1.1748e+06 rows 267 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-124233 | slw_st_b_v1 | 6_report | 15.1 | last meaningful line 0.1 h ago (144/144 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-2623449 | slw_st_b_v1 | 5_2_route | 14.0 | drt_violations best 92408 last 92408 rows 1 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc9 | so_1964235_ff_38915 | so_1964235_ff_38915 | signoff | 0.7 |  | NO-DATA: empty log |  |
| epyc9 | so_1964235_tt_38915 | so_1964235_tt_38915 | signoff | 0.7 |  | NO-DATA: empty log |  |
| epyc9 | tiles_tiles_head_T2_t25_1 | tiles_tiles_head_T2_t25_1 | drt | 0.0 | last meaningful line 0.0 h ago (333/333 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | tiles_tiles_head_T2_t8_25 | tiles_tiles_head_T2_t8_25 | drt | 0.1 | last meaningful line 0.0 h ago (263/263 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-cbx_q10__cl94a12200_h-554421 | cbx_q10 | 5_2_route | 2.6 | last meaningful line 0.3 h ago (276/277 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r2__t1__cl99efd374__pv7a8a5452-1817143 | col_h10_r2__t1 | 4_2_tapbal_grt | 0.8 | last meaningful line 0.0 h ago (99/99 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11c696bc-1787443 | col_h9_r1__t1 | 4_1_cts | 0.8 | repair_Violations best 10 last 10 rows 2 | YOUNG: stage 0.8 h < 1 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc22584f3-3317102 | col_h9_r1__t1 | synth_odb_v | 0.1 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-2991586 | col_h9_r1__t1 | tt_setup_repair | 2.1 | repair_TNS best 73117.9 last 73117.9 rows 42 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-col_h9_r1__t1__clf32cde8d__pvee46d7b8-133168 | col_h9_r1__t1 | tt_setup_repair | 2.6 | repair_TNS best 18504.4 last 18504.4 rows 344 | YOUNG: stage 0.9 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv06a1adf6-1795633 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.8 | last meaningful line 0.1 h ago (71/74 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv14626557-3323685 | col_h9_r2__t1 | 2_1_floorplan | 0.0 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv7b8853b5-3125526 | col_h9_r2__t1 | 2_3_floorplan_tapcell | 0.2 | last meaningful line -0.0 h ago (12/12 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv843b0fff-3234993 | col_h9_r2__t1 | 2_1_floorplan | 0.1 | repair_Viol best 2770 last 2770 rows 625 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv9cc104a8-3034899 | col_h9_r2__t1 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (145/145 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pva8c07948-3166142 | col_h9_r2__t1 | 2_1_floorplan | 0.1 | repair_Viol best 2770 last 2770 rows 1218 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pvb3258867-3222320 | col_h9_r2__t1 | 2_1_floorplan | 0.1 | repair_Viol best 2770 last 2770 rows 723 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pvf9c773d5-3131605 | col_h9_r2__t1 | 2_2_floorplan_macro | 0.1 | last meaningful line -0.0 h ago (205/205 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-dsdv_slice_iq_C__t1-2184542 | dsdv_slice_iq_C__t1 | 2_1_floorplan | 0.6 | repair_Viol best 2845 last 2845 rows 230 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-dsdv_slice_kv512_C__t1-2119964 | dsdv_slice_kv512_C__t1 | 2_1_floorplan | 0.6 | repair_Viol best 2813 last 2813 rows 443 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-kv3_pv-664116 | kv3_pv | 5_1_grt | 2.5 | last meaningful line 1.0 h ago (271/1280 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| intel1 | dpkit-kv3_pve-854008 | kv3_pve | 5_1_grt | 2.5 | last meaningful line 0.8 h ago (273/1280 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| intel1 | dpkit-serdes__t12-2296376 | serdes__t12 | synth_odb_v | 0.5 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-sle_fw_v2__cl69f5e854-2550131 | sle_fw_v2 | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-sle_hc0__cl05696ed1-1959611 | sle_hc0 | 5_2_route | 15.2 | last meaningful line 0.3 h ago (297/298 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-460611 | sle_hc2 | postcts_gate_FF | 2.6 | last meaningful line 0.0 h ago (750/750 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel1 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-716230 | sle_st_a_v1 | postcts_gate_FF | 2.5 | last meaningful line -0.0 h ago (11589/11589 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel1 | dpkit-sle_stm_v1__cl27746664-2485754 | sle_stm_v1 | 5_2_route | 13.6 | last meaningful line 0.5 h ago (289/290 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel1 | dpkit-sle_stm_v1__cl27746664-760455 | sle_stm_v1 | postcts_gate_FF | 2.5 | last meaningful line 0.0 h ago (788/788 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-sle_su_c-862048 | sle_su_c | 5_1_grt | 2.5 | last meaningful line 0.3 h ago (300/1304 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t51-2160237 | slice_station__t51 | 3_3_place_gp | 0.6 | overflow best 0.214 last 0.214 rows 31 | YOUNG: stage 0.3 h < 1 h |  |
| intel1 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-603473 | slw_fe_v1 | 4_1_cts | 2.6 | last meaningful line 0.2 h ago (8584/8584 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel1 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-795807 | slw_st_a_v1 | 5_2_route | 2.5 | last meaningful line 0.0 h ago (148/148 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| intel1 | dpkit-slw_st_a_v2__clf4365a62-540939 | slw_st_a_v2 | 5_2_route | 2.6 | last meaningful line 0.0 h ago (269/269 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | otc-1944409-1450 | 1944409 | gen_lint_yosys | 0.7 | last meaningful line 0.7 h ago (1/1 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | dpkit-cbn_q01__clab6e67f2-3327436 | cbn_q01 | hat_gate_before_TT | 8.3 | last meaningful line 0.0 h ago (49/49 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pv1a6ec9c2-2266118 | col_h10_r1__t1 | 4_2_tapbal_grt | 2.1 | last meaningful line 0.8 h ago (70/80 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-2255376 | col_h10_r1__t1 | 4_2_tapbal_grt | 2.1 | last meaningful line 1.3 h ago (70/93 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv16277ca6-2269104 | col_h10_r2__t1 | pregrt_ff_hold | 2.1 | repair_TNS best 62178 last 62178 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv047ea3b3-2270089 | col_h9_r1__t1 | tt_setup_repair | 2.1 | repair_TNS best 132698 last 132698 rows 31 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-3177613 | col_h9_r1__t1 | 3_1_place_gp_skip_io | 0.2 | last meaningful line -0.0 h ago (23/23 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_hub_Wi-279109 | kv3_hub_Wi | 3_4_place_resized | 5.2 | last meaningful line 0.3 h ago (662/662 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v6n-1662989 | kv3_pv_v6n | 4_1_cts | 4.3 | last meaningful line 0.0 h ago (8176/8176 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| intel2 | dpkit-kv3_sys_c-1658254 | kv3_sys_c | 5_1_grt | 4.3 | last meaningful line 0.1 h ago (3059/3065 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel2 | dpkit-serdes__t12-709119 | serdes__t12 | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-serdes__t13-3793654 | serdes__t13 | 2_4_floorplan_pdn | 0.8 | last meaningful line 0.1 h ago (140/140 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-serdes__t14-1303136 | serdes__t14 | 3_3_place_gp | 1.3 | overflow best 0.889 last 0.9017 rows 27 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-serdes__t15__cla2127225-3921093 | serdes__t15 | 2_4_floorplan_pdn | 0.8 | last meaningful line 0.1 h ago (102/102 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-serdes__t15__cla3d02796-3332444 | serdes__t15 | 3_3_place_gp | 1.7 | overflow best 0.4845 last 0.4845 rows 87 | YOUNG: stage 0.4 h < 1 h |  |
| intel2 | dpkit-serdes__t16-387287 | serdes__t16 | 2_4_floorplan_pdn | 0.7 | last meaningful line 0.0 h ago (101/101 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-serdes__t1__clb45db5be-1160065 | serdes__t1 | 2_1_floorplan | 0.5 | repair_Viol best 142 last 142 rows 110 | YOUNG: stage 0.0 h < 1 h |  |
| intel2 | dpkit-serdes__t1__clfe1f0815-924186 | serdes__t1 | 2_1_floorplan | 0.6 | repair_Viol best 142 last 142 rows 174 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-serdes__t2-1593847 | serdes__t2 | 3_3_place_gp | 1.2 | overflow best 0.954 last 0.988 rows 3 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-serdes__t3-1299456 | serdes__t3 | 3_1_place_gp_skip_io | 1.3 | overflow best 0.3118 last 0.3118 rows 41 | YOUNG: stage 0.4 h < 1 h |  |
| intel2 | dpkit-serdes__t4-1192917 | serdes__t4 | 2_1_floorplan | 0.5 | repair_Viol best 142 last 142 rows 90 | YOUNG: stage 0.0 h < 1 h |  |
| intel2 | dpkit-sle_fw_v1__clf58b4dfb-2042900 | sle_fw_v1 | 5_2_route | 12.2 | last meaningful line 0.0 h ago (291/291 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t38-1666486 | slice_station__t38 | 3_5_place_dp | 0.5 | last meaningful line 0.0 h ago (76/76 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t50__cl39451317-2429100 | slice_station__t50 | 3_3_place_gp | 0.4 | overflow best 0.1794 last 0.1794 rows 2 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-2783471 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_5_place_dp | 4.9 | last meaningful line 3.3 h ago (46/46 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-816491 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 2.8 | overflow best 0.2983 last 0.4565 rows 429 | YOUNG: evidence 2.2 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-1304175 | svc_hi_dsdv_svc_pvso_entry__t2 | 2_1_floorplan | 0.5 | repair_Viol best 4029 last 4029 rows 524 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-2622556 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_5_place_dp | 4.9 | last meaningful line 3.0 h ago (45/45 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-3121679 | svc_hi_dsdv_svc_rs__t1 | 3_1_place_gp_skip_io | 1.0 | overflow best 0.9725 last 0.9771 rows 13 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t2_att-782034 | svc_hi_dsdv_svc_rs__t2_att | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-2656843 | svc_hi_dsdv_svc_rs__t3_rs | 3_5_place_dp | 4.9 | last meaningful line 4.0 h ago (47/47 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t4-2778084 | svc_hi_dsdv_svc_rs__t4 | 3_5_place_dp | 4.9 | last meaningful line 3.5 h ago (46/46 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t4_att-2630763 | svc_hi_dsdv_svc_rs__t4_att | 3_5_place_dp | 3.8 | last meaningful line 2.0 h ago (49/49 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t4_att-3911446 | svc_hi_dsdv_svc_rs__t4_att | 3_3_place_gp | 0.8 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t5-2646902 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 4.9 | last meaningful line 3.5 h ago (47/47 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t5_att-834016 | svc_hi_dsdv_svc_rs__t5_att | 2_1_floorplan | 0.6 | repair_Viol best 4031 last 4031 rows 1081 | YOUNG: stage 0.3 h < 1 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-3797706 | svc_hi_dsdv_svc_rs__t6 | 2_1_floorplan | 0.8 | last meaningful line 0.0 h ago (1509/1509 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-3518010 | svc_hi_dsdv_svc_rs__t6_rs | 3_5_place_dp | 4.7 | last meaningful line 3.5 h ago (47/47 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-2120699 | kv3_pc_v1 | 3_4_place_resized | 1.8 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-1002302 | col_h10_r1__t1 | 4_2_tapbal_grt | 1.4 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-1176519 | col_h10_r2__t1 | tt_setup_repair | 1.3 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc2 | dpkit-col_h10_r2__t1__cl99efd374__pv4c1f67ff-4078732 | col_h10_r2__t1 | pregrt_ff_hold | 2.3 |  | KEEP: col_h10_r2__t1__cl99efd374__pv4c1f67ff	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-1442973 | col_h9_r1__t1 | 2_1_floorplan | 0.1 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel1 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-126789 | col_h9_r1__t1 | tt_setup_repair | 2.6 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel1 | dpkit-col_h9_r2__t1__cl774acf45__pvea45273b-2195599 | col_h9_r2__t1 | 4_1_cts | 0.6 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel1 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv45d0c698-1865416 | col_h9_r2__t1 | 4_1_cts | 0.7 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pv8d57997d-1753044 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.7 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-405166 | ot_s81sl_leaf__t24 | 5_2_route | 12.6 | drt_violations best 64 last 69 rows 19 | before-window best 126848, window best 64 | PROGRESS: drt_violations improved 99.9 % in window |  |
| epyc10 | dpkit-serdes__t13-1899710 | serdes__t13 | 4_1_cts | 0.6 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3390276 | col_h10_r2__t1 | 5_2_route | 12.5 | drt_violations best 4 last 4 rows 43 | before-window best 93708, window best 4 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2691948 | col_h9_r1__t1 | 5_1_grt | 12.9 | grt_overflow best 0 last 24 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc13 | dpkit-slw_su_l1__cla2a78701-985414 | slw_su_l1 | 5_2_route | 10.9 | drt_violations best 1 last 1 rows 53 | before-window best 134995, window best 1 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-1179345 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.3 | repair_Violations best 0 last 0 rows 15 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv88891f20-2323515 | col_h9_r1__t1 | 4_1_cts | 0.4 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-2363237 | col_h9_r1__t1 | 4_1_cts | 0.4 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2751217 | slw_fe_v1 | tt_setup_repair_grt | 15.2 | repair_Violations best 6 last 24 rows 86 | before-window best 194, window best 6 | PROGRESS: repair_Violations improved 96.9 % in window |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9a5bd576-1306659 | col_h9_r1__t1 | 4_1_cts | 0.2 | repair_Violations best 0 last 0 rows 27 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-serdes__t3-3302972 | serdes__t3 | 5_1_grt | 9.9 | repair_TNS best 0 last 0 rows 13 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-2520160 | sle_st_a_v2 | 5_2_route | 13.0 | drt_violations best 407 last 2217 rows 26 | before-window best 1496, window best 407 | PROGRESS: drt_violations improved 72.8 % in window |  |
| epyc7 | dpkit-sle_su_l1__cl5ea486db-2050807 | sle_su_l1 | 5_2_route | 13.2 | drt_violations best 1556 last 1875 rows 24 | before-window best 2973, window best 1556 | PROGRESS: drt_violations improved 47.7 % in window |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-138317 | col_h10_r0_p1__t1 | pregrt_ff_hold | 8.0 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-col_h9_r2__t1__clb8d86cd5__pv6a2b031b-174862 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.6 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-sle_st_a_v1__cl67389ecd-3469483 | sle_st_a_v1 | 5_2_route | 15.1 | drt_violations best 1 last 1 rows 50 | before-window best 74061, window best 1 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv47efee8f-2401857 | col_h9_r1__t1 | 4_1_cts | 0.4 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf0595d0f-2703529 | col_h9_r2__t1 | 4_1_cts | 0.2 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-3920551 | sle_ctl | 4_1_cts | 6.4 | last meaningful line 0.5 h ago (16297/16297 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-sle_st_a_v2__pv4242de79-569615 | sle_st_a_v2 | 5_2_route | 12.7 | drt_violations best 92 last 92 rows 31 | before-window best 1555, window best 92 | PROGRESS: drt_violations improved 94.1 % in window |  |
| epyc9 | dpkit-slw_su_l1__clcc9d0155-2238445 | slw_su_l1 | 5_2_route | 11.4 | drt_violations best 3 last 3 rows 50 | before-window best 132412, window best 3 | PROGRESS: drt_violations improved 100.0 % in window |  |
| intel1 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-1929478 | col_h10_r1__t1 | 4_1_cts | 0.7 | repair_Violations best 0 last 0 rows 9 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv637e5d47-2435655 | col_h9_r1__t1 | 4_1_cts | 0.4 | repair_Violations best 0 last 0 rows 12 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-sle_fw_v1__cl9d029624-1144535 | sle_fw_v1 | 5_1_grt | 11.9 | repair_TNS best 0 last 0 rows 16 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel1 | dpkit-sle_st_a_v1__cl67389ecd-2483051 | sle_st_a_v1 | 5_2_route | 13.6 | drt_violations best 1 last 1 rows 35 | before-window best 74061, window best 1 | PROGRESS: drt_violations improved 100.0 % in window |  |
| intel1 | dpkit-slice_station__t52-3789341 | slice_station__t52 | 5_2_route | 12.8 | drt_violations best 58 last 58 rows 4 | before-window best 27506, window best 58 | PROGRESS: drt_violations improved 99.8 % in window |  |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | STATUS | 12.7 | last meaningful line 3.6 h ago (9/9 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4-2905121 | col_h9_r2__t1 | 4_2_tapbal_grt | 1.0 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-345626 | sle_st_b_v1 | 5_1_grt | 7.5 | repair_TNS best 0 last 0 rows 48 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
