# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-01 13:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 6, 'UNSIGNABLE': 1, 'GRT-LABEL': 32, 'YOUNG': 205, 'NO-DATA': 6, 'EXCLUDED': 1, 'KEEP': 4, 'PROGRESS': 27}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | drdfull_full5_qc_7b32_drt | drdfull_full5_qc_7b32_drt | drt | 10.7 | last meaningful line 10.3 h ago (1436/1436 lines) | NO-PROGRESS: no new non-iteration log line for 10.3 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| epyc13 | dpkit-kv3_pv_v3e-1118560 | kv3_pv_v3e | pregrt_ff_hold | 9.8 | repair_TNS best 119591 last 119591 rows 1 | before-window best 119591, window best 119591 | NO-PROGRESS: repair_TNS best 119591 vs 119591 before window: < 2 % in 2 h | REPORTED (cancel next pass) |
| epyc7 | dpkit-kv3_pv_v8e-3165056 | kv3_pv_v8e | tt_setup_repair_grt | 14.0 | repair_Violations best 113 last 139 rows 151 | before-window best 113, window best - | NO-PROGRESS: no new repair_Violations row in 6 h | REPORTED (cancel next pass) |
| epyc7 | dpkit-serdes__t1__clb45db5be-2332171 | serdes__t1 | 5_1_grt | 9.7 | last meaningful line 7.2 h ago (280/1318 lines) | NO-PROGRESS: no new non-iteration log line for 7.2 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| epyc7 | dpkit-serdes__t1__clfe1f0815-2810353 | serdes__t1 | 5_1_grt | 9.5 | last meaningful line 7.0 h ago (282/1324 lines) | NO-PROGRESS: no new non-iteration log line for 7.0 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| epyc7 | dpkit-serdes__t2-2020346 | serdes__t2 | tt_setup_repair_grt | 9.9 | repair_Viol best 1828 last 1828 rows 23 | UNSIGNABLE: tt_setup_repair_grt.log latest setup WNS -343.91 ps (< -300, gate TT >= -42); jo | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-138317 | col_h10_r0_p1__t1 | pregrt_ff_hold | 7.2 | repair_TNS best 92321.5 last 92321.5 rows 1 | before-window best 92321.5, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORT-ONLY: lane-own kit (S81-COLROUTE-R0 decides |
| epyc10 | dpkit-kv3_pv_v2ne-2539065 | kv3_pv_v2ne | 5_1_grt | 10.2 | grt rounds 2 overflow 5:59949 -> 10:37334 | GRT-LABEL: DESIGN-FAIL: overflow 37334 at round 10 > 1000 |  |
| epyc13 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-3270137 | col_h10_r1__t1 | 5_1_grt | 11.6 | grt rounds 4 overflow 5:24473 -> 10:17586 -> 15:15675 -> 20:12652 | GRT-LABEL: DESIGN-FAIL: overflow 17586 at round 10 > 1000 |  |
| epyc13 | dpkit-coll_core-3320511 | coll_core | 5_1_grt | 5.5 | grt rounds 2 overflow 5:23111 -> 10:7248 | GRT-LABEL: DESIGN-FAIL: overflow 7248 at round 10 > 1000 |  |
| epyc13 | dpkit-hd_lep0N-701141 | hd_lep0N | 5_1_grt | 13.5 | grt rounds 2 overflow 5:50228 -> 10:48990 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc13 | dpkit-ot_s81sl_leaf__t42-3003862 | ot_s81sl_leaf__t42 | 5_1_grt | 5.7 | grt rounds 2 overflow 5:21279 -> 10:19375 | GRT-LABEL: DESIGN-FAIL: overflow 19375 at round 10 > 1000 |  |
| epyc2 | dpkit-cbn_q01__cld9ff4c40-978174 | cbn_q01 | 5_1_grt | 12.5 | grt rounds 2 overflow 5:1235 -> 10:1138 | GRT-LABEL: DESIGN-FAIL: overflow 1138 at round 10 > 1000 |  |
| epyc2 | dpkit-coll_core-40999 | coll_core | 5_1_grt | 9.4 | grt rounds 2 overflow 5:10681 -> 10:7211 | GRT-LABEL: DESIGN-FAIL: overflow 7211 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hgi_v6-3609559 | kv3_hgi_v6 | 5_1_grt | 6.0 | grt rounds 2 overflow 5:47474 -> 10:35975 | GRT-LABEL: DESIGN-FAIL: overflow 35975 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_pv_v4-1135541 | kv3_pv_v4 | 5_1_grt | 12.3 | grt rounds 2 overflow 5:40405 -> 10:39218 | GRT-LABEL: DESIGN-FAIL: overflow 39218 at round 10 > 1000 |  |
| epyc2 | dpkit-serdes__t13-1541219 | serdes__t13 | 5_1_grt | 3.8 | grt rounds 5 overflow 5:28464 -> 10:23057 -> 15:18392 -> 20:15455 -> 25:12814 | GRT-LABEL: DESIGN-FAIL: overflow 23057 at round 10 > 1000 |  |
| epyc2 | dpkit-serdes__t13-1541515 | serdes__t13 | 5_1_grt | 3.8 | grt rounds 5 overflow 5:28464 -> 10:23057 -> 15:18392 -> 20:15455 -> 25:12814 | GRT-LABEL: DESIGN-FAIL: overflow 23057 at round 10 > 1000 |  |
| epyc7 | dpkit-cbf_q00__cl1b5a6458-4009098 | cbf_q00 | 5_1_grt | 13.6 | grt rounds 2 overflow 5:19155 -> 10:1237 | GRT-LABEL: DESIGN-FAIL: overflow 1237 at round 10 > 1000 |  |
| epyc7 | dpkit-cbf_q00_s2-2059161 | cbf_q00_s2 | 5_1_grt | 12.5 | grt rounds 2 overflow 5:92429 -> 10:38922 | GRT-LABEL: DESIGN-FAIL: overflow 38922 at round 10 > 1000 |  |
| epyc7 | dpkit-cbf_q11-492500 | cbf_q11 | 5_1_grt | 13.3 | grt rounds 2 overflow 5:10912 -> 10:3118 | GRT-LABEL: DESIGN-FAIL: overflow 3118 at round 10 > 1000 |  |
| epyc7 | dpkit-kv3_pv_v4e-2393748 | kv3_pv_v4e | 5_1_grt | 9.7 | grt rounds 2 overflow 5:44871 -> 10:33638 | GRT-LABEL: DESIGN-FAIL: overflow 33638 at round 10 > 1000 |  |
| epyc7 | dpkit-serdes__t13-2563980 | serdes__t13 | 5_1_grt | 9.6 | grt rounds 7 overflow 10:23057 -> 15:18392 -> 20:15455 -> 25:12814 -> 30:6989 -> 35:5590 | GRT-LABEL: DESIGN-FAIL: overflow 23057 at round 10 > 1000 |  |
| epyc7 | dpkit-serdes__t14-2622961 | serdes__t14 | 5_1_grt | 9.6 | grt rounds 7 overflow 10:6479 -> 15:3356 -> 20:2552 -> 25:1784 -> 30:912 -> 35:690 | GRT-LABEL: DESIGN-FAIL: overflow 6479 at round 10 > 1000 |  |
| epyc7 | dpkit-serdes__t15__cla3d02796-910600 | serdes__t15 | 5_1_grt | 2.3 | grt rounds 3 overflow 5:30323 -> 10:8448 -> 15:4249 | GRT-LABEL: DESIGN-FAIL: overflow 8448 at round 10 > 1000 |  |
| epyc7 | dpkit-serdes__t4-2810476 | serdes__t4 | 5_1_grt | 9.5 | grt rounds 6 overflow 5:23660 -> 10:9011 -> 15:5992 -> 20:4497 -> 25:2651 -> 30:704 | GRT-LABEL: DESIGN-FAIL: overflow 9011 at round 10 > 1000 |  |
| epyc9 | dpkit-cbn_q11__cl5cc92dfe-1662867 | cbn_q11 | 5_1_grt | 13.7 | grt rounds 2 overflow 5:3980 -> 10:1418 | GRT-LABEL: DESIGN-FAIL: overflow 1418 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hg_v1p3__r838481cd7-3131396 | kv3_hg_v1p3__r838481cd7 | 5_1_grt | 13.0 | grt rounds 2 overflow 5:71256 -> 10:50100 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-kv3_hgi_v2__cl2862d491-2558076 | kv3_hgi_v2 | 5_1_grt | 6.8 | grt rounds 2 overflow 5:20748 -> 10:14643 | GRT-LABEL: DESIGN-FAIL: overflow 14643 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v3-3786661 | kv3_hgi_v3 | 5_1_grt | 5.7 | grt rounds 2 overflow 5:54753 -> 10:24649 | GRT-LABEL: DESIGN-FAIL: overflow 24649 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v4-3782081 | kv3_hgi_v4 | 5_1_grt | 5.7 | grt rounds 2 overflow 5:27273 -> 10:17536 | GRT-LABEL: DESIGN-FAIL: overflow 17536 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v7-3674681 | kv3_hgi_v7 | 5_1_grt | 5.8 | grt rounds 2 overflow 5:47073 -> 10:41220 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-kv3_pv_v6e-76847 | kv3_pv_v6e | 5_1_grt | 8.6 | grt rounds 2 overflow 5:58887 -> 10:45596 | GRT-LABEL: DESIGN-FAIL: overflow 45596 at round 10 > 1000 |  |
| intel1 | dpkit-kv3_pv-664116 | kv3_pv | 5_1_grt | 1.8 | grt rounds 2 overflow 5:63613 -> 10:54774 | GRT-LABEL: DESIGN-FAIL: overflow 54774 at round 10 > 1000 |  |
| intel1 | dpkit-kv3_pve-854008 | kv3_pve | 5_1_grt | 1.8 | grt rounds 2 overflow 5:85411 -> 10:50441 | GRT-LABEL: DESIGN-FAIL: overflow 50441 at round 10 > 1000 |  |
| intel2 | dpkit-cbn_q01__clab6e67f2-3327436 | cbn_q01 | 5_1_grt | 7.6 | grt rounds 2 overflow 5:2201 -> 10:1873 | GRT-LABEL: DESIGN-FAIL: overflow 1873 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_hgi_v8-693418 | kv3_hgi_v8 | 5_1_grt | 6.6 | grt rounds 2 overflow 5:60066 -> 10:42011 | GRT-LABEL: DESIGN-FAIL: overflow 42011 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_pv_v6ne-2580796 | kv3_pv_v6ne | 5_1_grt | 10.6 | grt rounds 2 overflow 5:77102 -> 10:41145 | GRT-LABEL: DESIGN-FAIL: overflow 41145 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_pv_v8-3662875 | kv3_pv_v8 | 5_1_grt | 9.9 | grt rounds 2 overflow 5:55716 -> 10:38318 | GRT-LABEL: DESIGN-FAIL: overflow 38318 at round 10 > 1000 |  |
| epyc10 | dpkit-cbf_q01_s2-916898 | cbf_q01_s2 | 5_2_route | 8.5 | last meaningful line 0.3 h ago (293/294 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t1-2082364 | dsdv_slice_c1x_C__t1 | 3_5_place_dp | 4.4 | last meaningful line 0.1 h ago (47/47 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t10-1713821 | dsdv_slice_c1x_C__t10 | 3_5_place_dp | 4.7 | last meaningful line 0.3 h ago (49/49 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t3-2483184 | dsdv_slice_c1x_C__t3 | 3_4_place_resized | 4.2 | last meaningful line 0.1 h ago (427/427 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t4-2960211 | dsdv_slice_c1x_C__t4 | 3_3_place_gp | 3.8 | overflow best 0.6369 last 0.6559 rows 54 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t5-2484344 | dsdv_slice_c1x_C__t5 | 3_4_place_resized | 4.2 | repair_Remaining best 190627 last 190627 rows 166 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t6-2683532 | dsdv_slice_c1x_C__t6 | 1_1_yosys_canonicalize | 1.9 | last meaningful line 0.5 h ago (134/134 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t7-2252237 | dsdv_slice_c1x_C__t7 | 3_3_place_gp | 4.3 | overflow best 0.1952 last 0.199 rows 83 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t8-2963856 | dsdv_slice_c1x_C__t8 | 3_3_place_gp | 3.8 | last meaningful line 0.1 h ago (61/61 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t9-2252328 | dsdv_slice_c1x_C__t9 | 3_3_place_gp | 4.3 | overflow best 0.1996 last 0.1998 rows 80 | YOUNG: stage 0.8 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_c3x_C__t1-918321 | dsdv_slice_c3x_C__t1 | 3_5_place_dp | 5.3 | last meaningful line 1.0 h ago (48/48 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepe_mu_C__t1-2401923 | dsdv_slice_lepe_mu_C__t1 | 1_1_yosys_canonicalize | 2.0 | last meaningful line 0.5 h ago (130/130 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mu_C__t1-1824105 | dsdv_slice_lepw_mu_C__t1 | 3_5_place_dp | 4.6 | last meaningful line 0.0 h ago (87/87 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mus_C__t1-1464717 | dsdv_slice_lepw_mus_C__t1 | 3_5_place_dp | 4.8 | last meaningful line 0.0 h ago (85/85 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-405166 | ot_s81sl_leaf__t24 | 5_2_route | 11.9 | drt_violations best 28920 last 28920 rows 2 | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t44__clf4ea6d4b-1241315 | ot_s81sl_leaf__t44 | 5_1_grt | 8.3 | last meaningful line 0.5 h ago (280/1289 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t67-605495 | ot_s81sl_leaf__t67 | 3_3_place_gp | 0.6 | overflow best 0.3446 last 0.3446 rows 36 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t74-657902 | ot_s81sl_leaf__t74 | 3_3_place_gp | 0.6 | last meaningful line 0.3 h ago (141/141 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-serdes__t2-1367671 | serdes__t2 | 1_2_yosys | 0.2 | last meaningful line 0.1 h ago (312/312 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-3104691 | sle_hc0 | postcts_gate_FF | 9.9 | last meaningful line 0.1 h ago (788/788 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-127165 | sle_hc2 | 5_2_route | 12.1 | last meaningful line 0.2 h ago (302/303 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t51-353325 | slice_station__t51 | 5_2_route | 11.9 | drt_violations best 83488 last 83488 rows 1 | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-374123 | slw_fe_v2 | postcts_gate_TT | 11.9 | last meaningful line 0.1 h ago (1721/1721 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t3-618106 | svc_lo_dsdv_svc_rs__t3 | synth_odb_v | 0.6 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t4-491665 | svc_lo_dsdv_svc_rs__t4 | 2_1_floorplan | 0.7 | repair_Viol best 4032 last 4032 rows 221 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t5-698609 | svc_lo_dsdv_svc_rs__t5 | synth_odb_v | 0.6 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t6-574446 | svc_lo_dsdv_svc_rs__t6 | 2_1_floorplan | 0.7 | repair_Viol best 4167 last 4167 rows 30 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | tiles_tiles_head_T2_t20_4 | tiles_tiles_head_T2_t20_4 | drt | 0.0 | last meaningful line 0.0 h ago (196/196 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | tiles_tiles_head_T2_t3_2 | tiles_tiles_head_T2_t3_2 | drt | 0.0 | last meaningful line 0.0 h ago (196/196 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | tiles_tiles_head_T2_t9_15 | tiles_tiles_head_T2_t9_15 | drt | 0.0 | last meaningful line 0.0 h ago (188/188 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-cbf_q01-2184719 | cbf_q01 | 5_2_route | 3.6 | drt_violations best 94243 last 94243 rows 1 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2691948 | col_h9_r1__t1 | 5_1_grt | 11.9 | last meaningful line 4.5 h ago (1282/2329 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r2__t1__cl774acf45__pv11b6518d-501177 | col_h9_r2__t1 | 5_2_route | 1.9 | last meaningful line 0.3 h ago (1290/1291 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | dpkit-coll_core-3405214 | coll_core | 4_1_cts | 2.8 | last meaningful line 0.0 h ago (12089/12089 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hub_Wi-1576005 | kv3_hub_Wi | 2_1_floorplan | 1.2 | last meaningful line 0.5 h ago (1414/1414 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hub_Wi-2707817 | kv3_hub_Wi | 2_1_floorplan | 0.4 | repair_Viol best 2734 last 2734 rows 562 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-kv3_pv_v1e-2040472 | kv3_pv_v1e | 3_5_place_dp | 0.9 | last meaningful line 0.0 h ago (12/12 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v4n-2031979 | kv3_pv_v4n | 3_4_place_resized | 0.9 | repair_Remaining best 127016 last 127016 rows 153 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | dpkit-kv3_pv_v4ne-1118323 | kv3_pv_v4ne | 5_1_grt | 9.8 | last meaningful line 2.0 h ago (284/1294 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pve-2012973 | kv3_pve | 3_5_place_dp | 0.9 | last meaningful line 0.0 h ago (107/107 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pve-3083260 | kv3_pve | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (84/84 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t12-2219523 | ot_s81sl_leaf__t12 | pregrt_ff_hold | 3.6 | repair_TNS best 1.04828e+06 last 1.04828e+06 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t17-2237731 | ot_s81sl_leaf__t17 | 5_1_grt | 3.5 | last meaningful line 0.8 h ago (281/1291 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t2-1868698 | ot_s81sl_leaf__t2 | 5_1_grt | 3.8 | last meaningful line 0.1 h ago (172/172 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t23-1239201 | ot_s81sl_leaf__t23 | 4_1_cts | 1.4 | last meaningful line 0.0 h ago (9258/9258 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t24__cl2456157b-1222554 | ot_s81sl_leaf__t24 | tt_setup_repair | 1.4 | repair_Viol best 21 last 21 rows 27 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t26-3516501 | ot_s81sl_leaf__t26 | 5_1_grt | 2.7 | last meaningful line 0.2 h ago (279/1284 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t41-2402158 | ot_s81sl_leaf__t41 | 5_1_grt | 3.4 | last meaningful line 1.0 h ago (279/1289 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t5-1075919 | ot_s81sl_leaf__t5 | pregrt_ff_hold | 1.5 | repair_TNS best 681504 last 681504 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t56-2871617 | ot_s81sl_leaf__t56 | pregrt_ff_hold | 3.1 | repair_TNS best 868742 last 868742 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t61-1124277 | ot_s81sl_leaf__t61 | 4_1_cts | 1.5 | last meaningful line 0.0 h ago (8295/8295 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t65-3277649 | ot_s81sl_leaf__t65 | tt_setup_repair | 2.9 | repair_TNS best 1137.42 last 1137.42 rows 1104 | YOUNG: stage 0.4 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t71-2860207 | ot_s81sl_leaf__t71 | 5_1_grt | 3.1 | last meaningful line 0.3 h ago (279/1285 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-1419669 | slw_hc3 | 4_1_cts | 1.3 | last meaningful line 0.0 h ago (6696/6696 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | tiles_tiles_head_T2_t15_6 | tiles_tiles_head_T2_t15_6 | drt | 0.2 | last meaningful line 0.0 h ago (257/257 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | tiles_tiles_head_T2_t16_17 | tiles_tiles_head_T2_t16_17 | drt | 0.0 | last meaningful line 0.0 h ago (190/190 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | tiles_tiles_head_T2_t3_10 | tiles_tiles_head_T2_t3_10 | drt | 0.1 | last meaningful line 0.0 h ago (262/262 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | tiles_tiles_head_T2_t3_17 | tiles_tiles_head_T2_t3_17 | drt | 0.0 | last meaningful line 0.0 h ago (192/192 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | tiles_tiles_s81_T_plan | tiles_tiles_s81_T_plan | plan | 1.0 | last meaningful line 1.0 h ago (10/10 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv6a7ae122-4075228 | col_h10_r1__t1 | 4_2_tapbal_grt | 1.5 | last meaningful line 0.5 h ago (70/84 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvcd889288-4077441 | col_h10_r2__t1 | tt_setup_repair | 1.5 | repair_TNS best 18074.4 last 18074.4 rows 446 | YOUNG: stage 0.8 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bab1162-304119 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.2 | last meaningful line 0.4 h ago (71/96 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-3912693 | col_h9_r1__t1 | tt_setup_repair | 1.7 | repair_TNS best 8707.26 last 8707.26 rows 46 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-1179345 | col_h9_r1__t1 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (5694/5694 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8ea75ee5-508641 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.1 | last meaningful line 0.3 h ago (71/89 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pva2370bfd-3913298 | col_h9_r1__t1 | tt_setup_repair | 1.7 | repair_TNS best 55738 last 55738 rows 40 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-3914126 | col_h9_r1__t1 | tt_setup_repair | 1.7 | repair_TNS best 162733 last 162733 rows 84 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf1445dce-1242559 | col_h9_r2__t1 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (5538/5538 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvfd79e8b6-3915587 | col_h9_r2__t1 | pregrt_ff_hold | 1.7 | repair_TNS best 83550.7 last 83550.7 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-dsdv_slice_lepe_mu_LP__t2-900981 | dsdv_slice_lepe_mu_LP__t2 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (5238/5238 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc2 | dpkit-dsdv_slice_lepe_nh_mus_LP__t1-206087 | dsdv_slice_lepe_nh_mus_LP__t1 | tt_setup_repair | 1.3 | repair_TNS best 20744.3 last 20744.3 rows 279 | YOUNG: stage 0.4 h < 1 h |  |
| epyc2 | dpkit-hd_mesh-3644787 | hd_mesh | tt_setup_repair | 1.9 | repair_TNS best 390689 last 390689 rows 239 | YOUNG: stage 0.8 h < 1 h |  |
| epyc2 | dpkit-kv3_hgi_v2__cle0015330-3132492 | kv3_hgi_v2 | 5_2_route | 6.5 | drt_violations best 194919 last 194919 rows 1 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc2 | dpkit-ot_s81sl_kv_leaf__t5-4081900 | ot_s81sl_kv_leaf__t5 | 4_1_cts | 1.5 | last meaningful line 0.0 h ago (5799/5799 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc2 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-4091062 | ot_s81sl_leaf__t24 | tt_setup_repair | 1.5 | last meaningful line 0.0 h ago (293/293 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-ot_s81sl_leaf__t32-137377 | ot_s81sl_leaf__t32 | 4_1_cts | 1.3 | last meaningful line 0.0 h ago (7508/7508 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc2 | dpkit-ot_s81sl_leaf__t6-1381965 | ot_s81sl_leaf__t6 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (203/203 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-serdes__t14-1208863 | serdes__t14 | 5_1_grt | 4.2 | last meaningful line 0.2 h ago (294/1298 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc2 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-1644111 | sle_hc0 | 5_2_route | 7.9 | last meaningful line 0.1 h ago (286/287 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc2 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-1570651 | sle_st_a_v2 | 5_2_route | 3.8 | last meaningful line 0.1 h ago (288/289 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2751217 | slw_fe_v1 | tt_setup_repair_grt | 14.5 | repair_Violations best 6 last 24 rows 86 | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc2 | dpkit-slw_fw_v3-2843977 | slw_fw_v3 | 6_report | 14.4 | last meaningful line 0.1 h ago (156/156 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | otc-3623340-4027 | 3623340 | signoff | 1.9 | last meaningful line 1.8 h ago (3/3 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc2 | tiles_tiles_head_T2_t0_16 | tiles_tiles_head_T2_t0_16 | drt | 0.1 | last meaningful line 0.0 h ago (206/206 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_head_T2_t11_4 | tiles_tiles_head_T2_t11_4 | drt | 0.0 | last meaningful line 0.0 h ago (192/192 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | tiles_tiles_head_T2_t13_18 | tiles_tiles_head_T2_t13_18 | drt | 0.0 | last meaningful line 0.0 h ago (192/192 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | tiles_tiles_head_T2_t13_8 | tiles_tiles_head_T2_t13_8 | drt | 0.0 | last meaningful line 0.0 h ago (194/194 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | tiles_tiles_head_T2_t15_11 | tiles_tiles_head_T2_t15_11 | drt | 0.1 | last meaningful line 0.0 h ago (202/202 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_head_T2_t15_8 | tiles_tiles_head_T2_t15_8 | drt | 0.2 | last meaningful line 0.0 h ago (472/472 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | tiles_tiles_head_T2_t18_4 | tiles_tiles_head_T2_t18_4 | drt | 0.0 | last meaningful line 0.0 h ago (200/200 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | tiles_tiles_head_T2_t24_4 | tiles_tiles_head_T2_t24_4 | drt | 0.0 | last meaningful line 0.0 h ago (206/206 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | tiles_tiles_head_T2_t26_1 | tiles_tiles_head_T2_t26_1 | drt | 0.1 | last meaningful line 0.0 h ago (202/202 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_head_T2_t27_4 | tiles_tiles_head_T2_t27_4 | drt | 0.0 | last meaningful line 0.0 h ago (192/192 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | tiles_tiles_head_T2_t5_4 | tiles_tiles_head_T2_t5_4 | drt | 0.1 | last meaningful line 0.0 h ago (263/263 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_head_T2_t6_20 | tiles_tiles_head_T2_t6_20 | drt | 0.0 | last meaningful line 0.0 h ago (204/204 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q01-2981440 | cbf_q01 | 3_5_place_dp | 0.8 | last meaningful line 0.0 h ago (97/97 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv6c1e320a-3027494 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.8 | last meaningful line 0.3 h ago (71/89 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-61406 | col_h9_r1__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (266/266 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv09b9967e-3962217 | col_h9_r2__t1 | 3_3_place_gp | 0.2 | overflow best 0.4688 last 0.4715 rows 7 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-4036110 | col_h9_r2__t1 | 3_3_place_gp | 0.2 | overflow best 0.5151 last 0.5151 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t15-3467508 | ot_s81sl_leaf__t15 | 5_2_route | 3.6 | last meaningful line 0.0 h ago (149/149 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-1287332 | ot_s81sl_leaf__t24 | 5_2_route | 5.0 | last meaningful line 0.2 h ago (281/282 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t38-1286694 | ot_s81sl_leaf__t38 | 5_2_route | 5.0 | last meaningful line 0.0 h ago (153/153 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t40__cl86ea32b3__sid5S-90375 | ot_s81sl_leaf__t40 | 5_2_route | 5.8 | drt_violations best 176797 last 176797 rows 1 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t9-3468845 | ot_s81sl_leaf__t9 | 5_1_grt | 3.6 | last meaningful line 0.7 h ago (280/1289 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t12-2022557 | serdes__t12 | 5_1_grt | 9.9 | last meaningful line 0.5 h ago (281/1300 lines) | YOUNG: evidence 0.8 h < 6 h |  |
| epyc7 | dpkit-serdes__t15__cla3d02796-4046220 | serdes__t15 | 1_2_yosys | 0.2 | last meaningful line 0.1 h ago (318/318 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-sle_hc0__cl05696ed1-1684369 | sle_hc0 | 5_2_route | 12.7 | drt_violations best 25 last 25 rows 21 | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t1-3370880 | svc_hi_dsdv_svc_rs__t1 | 3_1_place_gp_skip_io | 0.6 | overflow best 0.9848 last 0.9848 rows 5 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | tiles_tiles_head_T2_t13_27 | tiles_tiles_head_T2_t13_27 | drt | 0.1 | last meaningful line 0.0 h ago (256/256 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_tiles_head_T2_t15_4 | tiles_tiles_head_T2_t15_4 | drt | 0.1 | last meaningful line 0.0 h ago (260/260 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_tiles_head_T2_t8_4 | tiles_tiles_head_T2_t8_4 | drt | 0.1 | last meaningful line 0.0 h ago (259/259 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-1330423 | col_h10_r1__t1 | 4_2_tapbal_grt | 1.1 | last meaningful line 0.3 h ago (70/85 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-3752328 | col_h10_r1__t1 | 4_2_tapbal_grt | 3.5 | last meaningful line 2.8 h ago (70/108 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv86f5e3b9-470278 | col_h10_r1__t1 | 4_2_tapbal_grt | 1.4 | last meaningful line 0.6 h ago (70/85 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-680849 | col_h10_r2__t1 | pregrt_ff_hold | 1.3 | repair_TNS best 30404.8 last 30404.8 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc8 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-2528883 | col_h9_r0_p4__t1 | 5_1_grt | 8.1 | last meaningful line 0.7 h ago (1287/2305 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | pregrt_ff_hold | 3.5 | repair_TNS best 172512 last 172512 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pv3b9ba75c-4161688 | col_h9_r1__t1 | tt_setup_repair | 1.6 | repair_TNS best 40090.7 last 40090.7 rows 54 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_LP__t2-362848 | dsdv_slice_lepw_mus_LP__t2 | 4_1_cts | 1.5 | last meaningful line 0.0 h ago (7744/7744 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1__r889141819-2391842 | kv3_hg_v1__r889141819 | pregrt_ff_hold | 4.2 | repair_Violations best 3516 last 3521 rows 88 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | dpkit-kv3_hg_v1__r8dffc461a-2072083 | kv3_hg_v1__r8dffc461a | 5_1_grt | 4.3 | last meaningful line 0.0 h ago (198/198 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p3__r81da466fe-2379230 | kv3_hg_v1p3__r81da466fe | pregrt_ff_hold | 4.2 | repair_Violations best 2189 last 2234 rows 144 | YOUNG: stage 0.8 h < 1 h |  |
| epyc8 | dpkit-kv3_hg_v1p3__r838481cd7-2675988 | kv3_hg_v1p3__r838481cd7 | pregrt_ff_hold | 4.1 | repair_Violations best 2338 last 2338 rows 126 | YOUNG: stage 0.8 h < 1 h |  |
| epyc8 | dpkit-kv3_hg_v1p5-2398632 | kv3_hg_v1p5 | 5_1_grt | 4.2 | last meaningful line 0.1 h ago (318/319 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p6-2401073 | kv3_hg_v1p6 | pregrt_ff_hold | 4.2 | repair_Violations best 3034 last 3036 rows 75 | YOUNG: stage 0.7 h < 1 h |  |
| epyc8 | dpkit-kv3_hub_Eo-1873031 | kv3_hub_Eo | 4_1_cts | 2.5 | last meaningful line 0.2 h ago (10382/10382 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hub_Wo-1725772 | kv3_hub_Wo | 4_1_cts | 2.6 | last meaningful line 0.2 h ago (11658/11658 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v12e-2502632 | kv3_pv_v12e | 3_5_place_dp | 2.3 | last meaningful line 0.3 h ago (154/154 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v4e-2835659 | kv3_pv_v4e | 5_1_grt | 8.0 | last meaningful line 1.0 h ago (284/1292 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | dpkit-seqhost__t1-566811 | seqhost__t1 | 5_2_route | 11.1 | drt_violations best 186647 last 186647 rows 1 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2091321 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_5_place_dp | 4.3 | last meaningful line 1.5 h ago (49/49 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t3-2048145 | svc_hi_dsdv_svc_rs__t3 | 3_5_place_dp | 4.3 | last meaningful line 2.0 h ago (49/49 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2904017 | svc_lo_dsdv_svc_rs_w__t1 | 3_5_place_dp | 4.0 | last meaningful line 0.5 h ago (63/63 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | eco2-base-2392827 | eco2-base | signoff | 2.3 | last meaningful line 2.3 h ago (3/3 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc8 | eco2-base-4131340 | eco2-base | - | 1.7 |  | NO-DATA: no log found |  |
| epyc8 | so_3705500_ff_27397 | so_3705500_ff_27397 | signoff | 0.1 |  | NO-DATA: empty log |  |
| epyc8 | so_3705500_tt_27397 | so_3705500_tt_27397 | signoff | 0.1 |  | NO-DATA: empty log |  |
| epyc8 | tiles_tiles_head_T2_t6_18 | tiles_tiles_head_T2_t6_18 | drt | 0.0 | last meaningful line 0.0 h ago (190/190 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pvb2dac3cf-1420431 | col_h9_r1__t1 | 3_4_place_resized | 0.4 | last meaningful line 0.0 h ago (52/52 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg-820898 | kv3_hg | 5_1_grt | 4.7 | last meaningful line 1.5 h ago (310/1319 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1__r88f4bfb40-3736150 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 5.8 | last meaningful line 1.3 h ago (318/1326 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p3__r838481cd7-1516756 | kv3_hg_v1p3__r838481cd7 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (6544/6544 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p3__r8c662a835-1367745 | kv3_hg_v1p3__r8c662a835 | 4_1_cts | 0.5 | repair_Viol best 4348 last 4348 rows 123 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-kv3_hgi-4183315 | kv3_hgi | 5_1_grt | 5.4 | last meaningful line 0.8 h ago (302/1312 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v1__cl141fc26e-1313175 | kv3_hgi_v1 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (4154/4154 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v1__cl42bc8b12-706140 | kv3_hgi_v1 | 5_1_grt | 1.1 | last meaningful line 0.1 h ago (299/301 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_C-1659075 | kv3_hub_C | 3_5_place_dp | 13.7 | last meaningful line 2.5 h ago (59/59 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v8e-3464342 | kv3_pv_v8e | tt_setup_repair_grt | 12.8 | repair_Violations best 113 last 139 rows 151 | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc9 | dpkit-native59-1032838 | native59 | 5_2_route | 11.7 | drt_violations best 105682 last 105682 rows 1 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-3920551 | sle_ctl | 4_1_cts | 5.6 | last meaningful line 0.5 h ago (16295/16295 lines) | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc9 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-3275677 | sle_hc0 | 5_2_route | 13.0 | drt_violations best 8335 last 8335 rows 2 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc9 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-98755 | sle_hc2 | abstract_exact | 12.3 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-sle_sc_v1__cl115da35f-3391247 | sle_sc_v1 | 5_2_route | 12.9 | drt_violations best 18618 last 18618 rows 2 | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc9 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2543606 | slw_fe_v1 | tt_setup_repair_grt | 13.3 | repair_Violations best 6 last 24 rows 86 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc9 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-345438 | slw_fw_v1 | 5_2_route | 12.1 | last meaningful line 0.0 h ago (55/55 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_hc2__cla3497502__cl16607c7a-4053792 | slw_hc2 | 4_1_cts | 5.5 | last meaningful line 0.1 h ago (5730/5730 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc9 | dpkit-slw_hc2__cla3497502__cldc737267-4105921 | slw_hc2 | 3_5_place_dp | 1.8 | last meaningful line 0.0 h ago (146/146 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-124233 | slw_st_b_v1 | 5_2_route | 14.3 | drt_violations best 7939 last 7939 rows 3 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-2623449 | slw_st_b_v1 | 5_2_route | 13.2 | drt_violations best 92408 last 92408 rows 1 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc9 | eco-abs-1914429 | eco-abs | generate_abstract | 0.0 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | tiles_tiles_head_T2_t10_18 | tiles_tiles_head_T2_t10_18 | drt | 0.0 | last meaningful line 0.0 h ago (196/196 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | tiles_tiles_head_T2_t14_18 | tiles_tiles_head_T2_t14_18 | drt | 0.0 | last meaningful line 0.0 h ago (200/200 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-cbx_q10__cl94a12200_h-554421 | cbx_q10 | 5_2_route | 1.8 | last meaningful line 0.1 h ago (269/269 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r1__t1__cl95b37463__pva3a8bfd1-1729290 | col_h10_r1__t1 | 2_1_floorplan | 0.1 | repair_Viol best 3559 last 3559 rows 269 | YOUNG: stage 0.0 h < 1 h |  |
| intel1 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-1715164 | col_h10_r2__t1 | 2_1_floorplan | 0.1 | repair_Viol best 2204 last 2204 rows 767 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-col_h10_r2__t1__cl99efd374__pv7a8a5452-1817143 | col_h10_r2__t1 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11c696bc-1787443 | col_h9_r1__t1 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (87/87 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-2991586 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.4 | last meaningful line 0.3 h ago (71/86 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__clf32cde8d__pvee46d7b8-133168 | col_h9_r1__t1 | tt_setup_repair | 1.9 | repair_TNS best 81852.8 last 81852.8 rows 22 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv06a1adf6-1795633 | col_h9_r2__t1 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (79/79 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pvb3f647ea-1810171 | col_h9_r2__t1 | 1_synth | 0.0 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-sle_hc0__cl05696ed1-1959611 | sle_hc0 | 5_2_route | 14.4 | last meaningful line 0.1 h ago (289/290 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-460611 | sle_hc2 | postcts_gate_TT | 1.8 | last meaningful line 0.1 h ago (816/816 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel1 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-716230 | sle_st_a_v1 | postcts_gate_FF | 1.8 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-sle_stm_v1__cl27746664-2485754 | sle_stm_v1 | 5_2_route | 12.9 | last meaningful line 0.2 h ago (285/286 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel1 | dpkit-sle_stm_v1__cl27746664-760455 | sle_stm_v1 | postcts_gate_TT | 1.8 | last meaningful line 0.0 h ago (1722/1722 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel1 | dpkit-sle_su_c-862048 | sle_su_c | 5_1_grt | 1.8 | last meaningful line 0.2 h ago (172/172 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t52-3789341 | slice_station__t52 | 5_2_route | 12.1 | drt_violations best 27506 last 27506 rows 1 | YOUNG: evidence 5.4 h < 7.5 h |  |
| intel1 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-603473 | slw_fe_v1 | 4_1_cts | 1.8 | last meaningful line 0.0 h ago (131/131 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel1 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-795807 | slw_st_a_v1 | postcts_gate_FF | 1.8 | last meaningful line 0.1 h ago (536/536 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-slw_st_a_v2__clf4365a62-540939 | slw_st_a_v2 | postcts_gate_FF | 1.8 | last meaningful line 0.1 h ago (901/901 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pv1a6ec9c2-2266118 | col_h10_r1__t1 | 4_2_tapbal_grt | 1.4 | last meaningful line 0.1 h ago (70/73 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-2255376 | col_h10_r1__t1 | 4_2_tapbal_grt | 1.4 | last meaningful line 0.5 h ago (70/78 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv16277ca6-2269104 | col_h10_r2__t1 | tt_setup_repair | 1.4 | repair_TNS best 10714 last 10714 rows 157 | YOUNG: stage 0.3 h < 1 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv047ea3b3-2270089 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.4 | last meaningful line 0.5 h ago (71/92 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4-2905121 | col_h9_r2__t1 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (921/921 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-kv3_hub_Wi-279109 | kv3_hub_Wi | 3_3_place_gp | 4.5 | overflow best 0.0999 last 0.0999 rows 48 | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v6n-1662989 | kv3_pv_v6n | 4_1_cts | 3.5 | last meaningful line 0.2 h ago (8063/8063 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| intel2 | dpkit-kv3_sys_c-1658254 | kv3_sys_c | 5_1_grt | 3.5 | last meaningful line 0.0 h ago (2305/2343 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | dpkit-serdes__t13-3793654 | serdes__t13 | 1_2_yosys | 0.1 | last meaningful line -0.0 h ago (65/65 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-serdes__t14-1303136 | serdes__t14 | 2_1_floorplan | 0.5 | repair_Viol best 142 last 142 rows 44 | YOUNG: stage 0.0 h < 1 h |  |
| intel2 | dpkit-serdes__t15__cla2127225-3921093 | serdes__t15 | sdc_lint | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-serdes__t15__cla3d02796-3332444 | serdes__t15 | 3_1_place_gp_skip_io | 0.9 | overflow best 0.9852 last 0.9852 rows 2 | YOUNG: stage 0.0 h < 1 h |  |
| intel2 | dpkit-serdes__t2-1593847 | serdes__t2 | reg_fanout | 0.5 |  | NO-DATA: empty log |  |
| intel2 | dpkit-serdes__t3-1299456 | serdes__t3 | synth_odb_v | 0.5 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-sle_fw_v1__clf58b4dfb-2042900 | sle_fw_v1 | 5_2_route | 11.5 | last meaningful line 0.0 h ago (97/97 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-345626 | sle_st_b_v1 | 5_1_grt | 6.8 | last meaningful line 0.2 h ago (161/161 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-2783471 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_5_place_dp | 4.1 | last meaningful line 2.5 h ago (46/46 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-816491 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 2.0 | overflow best 0.2983 last 0.4586 rows 250 | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-2622556 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_5_place_dp | 4.1 | last meaningful line 2.3 h ago (45/45 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-3121679 | svc_hi_dsdv_svc_rs__t1 | 1_2_yosys | 0.2 | last meaningful line 0.1 h ago (381/381 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-2656843 | svc_hi_dsdv_svc_rs__t3_rs | 3_5_place_dp | 4.1 | last meaningful line 3.3 h ago (47/47 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t4-2778084 | svc_hi_dsdv_svc_rs__t4 | 3_5_place_dp | 4.1 | last meaningful line 2.8 h ago (46/46 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t4_att-2630763 | svc_hi_dsdv_svc_rs__t4_att | 3_5_place_dp | 3.1 | last meaningful line 1.3 h ago (49/49 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t4_att-3911446 | svc_hi_dsdv_svc_rs__t4_att | 1_1_yosys_canonicalize | 0.0 | last meaningful line 0.0 h ago (323/323 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t5-2646902 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 4.1 | last meaningful line 2.8 h ago (47/47 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-3797706 | svc_hi_dsdv_svc_rs__t6 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (184/184 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-3518010 | svc_hi_dsdv_svc_rs__t6_rs | 3_5_place_dp | 4.0 | last meaningful line 2.8 h ago (47/47 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| intel2 | so_1296848_ff_46444 | so_1296848_ff_46444 | signoff | 0.5 |  | NO-DATA: empty log |  |
| intel2 | so_1296848_tt_46444 | so_1296848_tt_46444 | signoff | 0.5 |  | NO-DATA: empty log |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-2120699 | kv3_pc_v1 | 3_1_place_gp_skip_io | 0.8 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-1002302 | col_h10_r1__t1 | 4_1_cts | 0.7 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-1176519 | col_h10_r2__t1 | 4_2_tapbal_grt | 0.6 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc2 | dpkit-col_h10_r2__t1__cl99efd374__pv4c1f67ff-4078732 | col_h10_r2__t1 | tt_setup_repair | 1.5 |  | KEEP: col_h10_r2__t1__cl99efd374__pv4c1f67ff	S81-COL-INHERIT	representative (COORD 11- |  |
| intel1 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-126789 | col_h9_r1__t1 | tt_setup_repair | 1.9 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2700257 | col_h9_r1__t1 | 4_1_cts | 10.2 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv1aac64f0-1135364 | col_h9_r2__t1 | 4_1_cts | 0.3 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3390276 | col_h10_r2__t1 | 5_2_route | 11.5 | drt_violations best 5 last 5 rows 34 | before-window best 93708, window best 5 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc13 | dpkit-ot_s81sl_leaf__t3-3224614 | ot_s81sl_leaf__t3 | pregrt_ff_hold | 5.6 | repair_Violations best 2340 last 2363 rows 140 | before-window best 121931, window best 2340 | PROGRESS: repair_Violations improved 98.1 % in window |  |
| epyc13 | dpkit-slw_su_l1__cla2a78701-985414 | slw_su_l1 | 5_2_route | 9.9 | drt_violations best 1 last 1 rows 49 | before-window best 134995, window best 1 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-1000392 | col_h10_r1__t1 | 4_1_cts | 0.7 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pvf724da2a-1174491 | col_h10_r1__t1 | 4_1_cts | 0.6 | repair_Violations best 0 last 0 rows 12 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv152ea348-302867 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.2 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-4080361 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.5 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49636389-1240733 | col_h9_r1__t1 | 4_1_cts | 0.5 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvf079625b-1311607 | col_h9_r2__t1 | 4_1_cts | 0.5 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-sle_st_a_v1__cl989804f6__cl18eece69-3650382 | sle_st_a_v1 | 5_1_grt | 1.9 | repair_TNS best 0 last 0 rows 9 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | dpkit-col_h10_r1__t1__cld01bb4ae-3526366 | col_h10_r1__t1 | 3_5_place_dp | 0.5 | repair_Violations best 0 last 0 rows 27 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv70f04488-3866701 | col_h9_r1__t1 | 4_1_cts | 0.3 | repair_Violations best 0 last 0 rows 12 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadb6c679-3995578 | col_h9_r1__t1 | 4_1_cts | 0.2 | repair_Violations best 0 last 0 rows 13 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-serdes__t3-3302972 | serdes__t3 | 5_1_grt | 9.1 | repair_TNS best 43.712 last 43.712 rows 7 | before-window best 715.666, window best 43.712 | PROGRESS: repair_TNS improved 93.9 % in window |  |
| epyc7 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-2520160 | sle_st_a_v2 | 5_2_route | 12.2 | drt_violations best 407 last 2217 rows 26 | before-window best 3110, window best 407 | PROGRESS: drt_violations improved 86.9 % in window |  |
| epyc7 | dpkit-sle_su_l1__cl5ea486db-2050807 | sle_su_l1 | 5_2_route | 12.5 | drt_violations best 1556 last 1875 rows 23 | before-window best 8037, window best 1556 | PROGRESS: drt_violations improved 80.6 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11dcdcd2-969697 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.2 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8aaf8508-996501 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.2 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-sle_st_a_v1__cl67389ecd-3469483 | sle_st_a_v1 | 5_2_route | 14.4 | drt_violations best 1 last 1 rows 50 | before-window best 74061, window best 1 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2475521 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 3.1 | repair_Violations best 0 last 0 rows 5 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-sle_st_a_v2__pv4242de79-569615 | sle_st_a_v2 | 5_2_route | 12.0 | drt_violations best 95 last 95 rows 30 | before-window best 10523, window best 95 | PROGRESS: drt_violations improved 99.1 % in window |  |
| epyc9 | dpkit-slw_su_l1__clcc9d0155-2238445 | slw_su_l1 | 5_2_route | 10.7 | drt_violations best 3 last 3 rows 50 | before-window best 132412, window best 3 | PROGRESS: drt_violations improved 100.0 % in window |  |
| intel1 | dpkit-sle_fw_v1__cl9d029624-1144535 | sle_fw_v1 | 5_1_grt | 11.2 | repair_TNS best 0 last 0 rows 7 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel1 | dpkit-sle_st_a_v1__cl67389ecd-2483051 | sle_st_a_v1 | 5_2_route | 12.9 | drt_violations best 11 last 11 rows 17 | before-window best 74061, window best 11 | PROGRESS: drt_violations improved 100.0 % in window |  |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | STATUS | 12.0 | last meaningful line 2.9 h ago (9/9 lines) | PROGRESS: log still growing |  |
