# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-01 12:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 4, 'UNSIGNABLE': 2, 'GRT-LABEL': 23, 'YOUNG': 211, 'NO-DATA': 7, 'EXCLUDED': 2, 'KEEP': 4, 'PROGRESS': 15}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2700257 | col_h9_r1__t1 | pregrt_ff_hold | 8.7 | repair_TNS best 2081.55 last 2081.55 rows 1 | before-window best 2081.55, window best 2081.55 | NO-PROGRESS: repair_TNS best 2081.55 vs 2081.55 before window: < 2 % in 2 h | REPORT-ONLY: lane-own kit (S81-COLROUTE-CONG decid |
| epyc10 | drdfull_full5_qc_7b32_drt | drdfull_full5_qc_7b32_drt | drt | 9.2 | last meaningful line 8.8 h ago (1436/1436 lines) | NO-PROGRESS: no new non-iteration log line for 8.8 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| epyc2 | dpkit-serdes__t12-3391114 | serdes__t12 | tt_setup_repair_grt | 12.5 | last meaningful line 0.0 h ago (21/21 lines) | UNSIGNABLE: tt_setup_repair_grt.log latest setup WNS -523.62 ps (< -300, gate TT >= -42); jo | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc8 | dpkit-cbx_q10__cl89936551_h-2049729 | cbx_q10 | 5_1_grt | 10.4 | repair_TNS best 391861 last 391861 rows 5 | before-window best 396324, window best 391861 | NO-PROGRESS: repair_TNS best 391861 vs 396324 before window: < 2 % in 6 h | REPORTED (cancel next pass) |
| intel2 | dpkit-kv3_pv_v2n-4105874 | kv3_pv_v2n | pregrt_ff_hold | 10.3 | repair_TNS best 144996 last 144996 rows 1 | before-window best 144996, window best 144996 | NO-PROGRESS: repair_TNS best 144996 vs 144996 before window: < 2 % in 2 h | REPORTED (cancel next pass) |
| intel2 | dpkit-kv3_pv_v7-3406547 | kv3_pv_v7 | tt_setup_repair | 3.2 | repair_TNS best 212707 last 212707 rows 35 | UNSIGNABLE: tt_setup_repair.log latest setup WNS -517.52 ps (< -300, gate TT >= -42); job ag | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc10 | dpkit-kv3_pv_v2ne-2539065 | kv3_pv_v2ne | 5_1_grt | 8.7 | grt rounds 2 overflow 5:59949 -> 10:37334 | GRT-LABEL: DESIGN-FAIL: overflow 37334 at round 10 > 1000 |  |
| epyc10 | dpkit-ot_s81sl_leaf__t52-1841373 | ot_s81sl_leaf__t52 | 5_1_grt | 6.3 | grt rounds 2 overflow 5:65482 -> 10:45308 | GRT-LABEL: DESIGN-FAIL: overflow 45308 at round 10 > 1000 |  |
| epyc13 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-3270137 | col_h10_r1__t1 | 5_1_grt | 10.3 | grt rounds 3 overflow 5:24473 -> 10:17586 -> 15:15675 | GRT-LABEL: DESIGN-FAIL: overflow 17586 at round 10 > 1000 |  |
| epyc13 | dpkit-hd_lep0N-701141 | hd_lep0N | 5_1_grt | 12.2 | grt rounds 1 overflow 5:50228 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc13 | dpkit-ot_s81sl_leaf__t13-3894753 | ot_s81sl_leaf__t13 | 5_1_grt | 3.9 | grt rounds 2 overflow 5:14218 -> 10:9892 | GRT-LABEL: DESIGN-FAIL: overflow 9892 at round 10 > 1000 |  |
| epyc2 | dpkit-cbn_q01__cld9ff4c40-978174 | cbn_q01 | 5_1_grt | 11.0 | grt rounds 2 overflow 5:1235 -> 10:1138 | GRT-LABEL: DESIGN-FAIL: overflow 1138 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hgi_v6-3609559 | kv3_hgi_v6 | 5_1_grt | 4.5 | grt rounds 2 overflow 5:47474 -> 10:35975 | GRT-LABEL: DESIGN-FAIL: overflow 35975 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_pv_v4-1135541 | kv3_pv_v4 | 5_1_grt | 10.8 | grt rounds 2 overflow 5:40405 -> 10:39218 | GRT-LABEL: DESIGN-FAIL: overflow 39218 at round 10 > 1000 |  |
| epyc7 | dpkit-cbf_q00__cl1b5a6458-4009098 | cbf_q00 | 5_1_grt | 12.1 | grt rounds 2 overflow 5:19155 -> 10:1237 | GRT-LABEL: DESIGN-FAIL: overflow 1237 at round 10 > 1000 |  |
| epyc7 | dpkit-cbf_q00_s2-2059161 | cbf_q00_s2 | 5_1_grt | 11.0 | grt rounds 2 overflow 5:92429 -> 10:38922 | GRT-LABEL: DESIGN-FAIL: overflow 38922 at round 10 > 1000 |  |
| epyc7 | dpkit-cbf_q11-492500 | cbf_q11 | 5_1_grt | 11.8 | grt rounds 2 overflow 5:10912 -> 10:3118 | GRT-LABEL: DESIGN-FAIL: overflow 3118 at round 10 > 1000 |  |
| epyc7 | dpkit-serdes__t13-2563980 | serdes__t13 | 5_1_grt | 8.1 | grt rounds 6 overflow 5:28464 -> 10:23057 -> 15:18392 -> 20:15455 -> 25:12814 -> 30:6989 | GRT-LABEL: DESIGN-FAIL: overflow 23057 at round 10 > 1000 |  |
| epyc7 | dpkit-serdes__t14-2622961 | serdes__t14 | 5_1_grt | 8.1 | grt rounds 6 overflow 5:13904 -> 10:6479 -> 15:3356 -> 20:2552 -> 25:1784 -> 30:912 | GRT-LABEL: DESIGN-FAIL: overflow 6479 at round 10 > 1000 |  |
| epyc7 | dpkit-serdes__t15__cla3d02796-910600 | serdes__t15 | 5_1_grt | 0.8 | grt rounds 5 overflow 5:29931 -> 10:8269 -> 15:4268 -> 20:3507 -> 25:3990 | GRT-LABEL: DESIGN-FAIL: overflow 8269 at round 10 > 1000 |  |
| epyc7 | dpkit-serdes__t4-2810476 | serdes__t4 | 5_1_grt | 8.0 | grt rounds 6 overflow 5:23660 -> 10:9011 -> 15:5992 -> 20:4497 -> 25:2651 -> 30:704 | GRT-LABEL: DESIGN-FAIL: overflow 9011 at round 10 > 1000 |  |
| epyc9 | dpkit-cbn_q11__cl5cc92dfe-1662867 | cbn_q11 | 5_1_grt | 12.2 | grt rounds 2 overflow 5:3980 -> 10:1418 | GRT-LABEL: DESIGN-FAIL: overflow 1418 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hg_v1p3__r838481cd7-3131396 | kv3_hg_v1p3__r838481cd7 | 5_1_grt | 11.5 | grt rounds 2 overflow 5:71256 -> 10:50100 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-kv3_hgi_v2__cl2862d491-2558076 | kv3_hgi_v2 | 5_1_grt | 5.3 | grt rounds 2 overflow 5:20748 -> 10:14643 | GRT-LABEL: DESIGN-FAIL: overflow 14643 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v4-3782081 | kv3_hgi_v4 | 5_1_grt | 4.2 | grt rounds 2 overflow 5:27273 -> 10:17536 | GRT-LABEL: DESIGN-FAIL: overflow 17536 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v7-3674681 | kv3_hgi_v7 | 5_1_grt | 4.3 | grt rounds 1 overflow 5:47073 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-kv3_pv_v6e-76847 | kv3_pv_v6e | 5_1_grt | 7.1 | grt rounds 2 overflow 5:58887 -> 10:45596 | GRT-LABEL: DESIGN-FAIL: overflow 45596 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_pv_v6ne-2580796 | kv3_pv_v6ne | 5_1_grt | 9.1 | grt rounds 2 overflow 5:77102 -> 10:41145 | GRT-LABEL: DESIGN-FAIL: overflow 41145 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_pv_v8-3662875 | kv3_pv_v8 | 5_1_grt | 8.4 | grt rounds 2 overflow 5:55716 -> 10:38318 | GRT-LABEL: DESIGN-FAIL: overflow 38318 at round 10 > 1000 |  |
| epyc10 | dpkit-cbf_q01-3164917 | cbf_q01 | 5_2_route | 8.4 | drt_violations best 65679 last 65679 rows 1 | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc10 | dpkit-cbf_q01_s2-1831865 | cbf_q01_s2 | 5_2_route | 9.3 | last meaningful line 0.2 h ago (291/292 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc10 | dpkit-cbf_q01_s2-916898 | cbf_q01_s2 | 5_2_route | 7.0 | last meaningful line 0.2 h ago (277/278 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q01__cldd6ea846-749974 | cbn_q01 | 5_2_route | 10.2 | last meaningful line 0.2 h ago (293/294 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q11__cl49ae4555-3097030 | cbn_q11 | 5_2_route | 8.4 | drt_violations best 162601 last 162601 rows 1 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv6c1e320a-2486274 | col_h9_r1__t1 | 3_5_place_dp | 0.4 | repair_Violations best 224214 last 224214 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t1-2082364 | dsdv_slice_c1x_C__t1 | 2_1_floorplan | 2.9 | last meaningful line 0.0 h ago (101/101 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t10-1713821 | dsdv_slice_c1x_C__t10 | 3_1_place_gp_skip_io | 3.2 | overflow best 0.7622 last 0.7622 rows 25 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t3-2483184 | dsdv_slice_c1x_C__t3 | synth_odb_v | 2.7 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t4-2960211 | dsdv_slice_c1x_C__t4 | 1_1_yosys_canonicalize | 2.3 | last meaningful line 1.0 h ago (128/128 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t5-2484344 | dsdv_slice_c1x_C__t5 | 1_2_yosys | 2.7 | last meaningful line 0.1 h ago (411/411 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t6-2683532 | dsdv_slice_c1x_C__t6 | sdc_lint | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t7-2252237 | dsdv_slice_c1x_C__t7 | 3_1_place_gp_skip_io | 2.8 | overflow best 0.9655 last 0.9655 rows 2 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t8-2963856 | dsdv_slice_c1x_C__t8 | 1_1_yosys_canonicalize | 2.3 | last meaningful line 1.0 h ago (130/130 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t9-2252328 | dsdv_slice_c1x_C__t9 | synth_odb_v | 2.8 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c3x_C__t1-918321 | dsdv_slice_c3x_C__t1 | 3_3_place_gp | 3.8 | overflow best 0.5845 last 0.7389 rows 50 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_kv512_C__t1-288203 | dsdv_slice_kv512_C__t1 | 3_5_place_dp | 4.3 | last meaningful line 2.0 h ago (46/46 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepe_mu_C__t1-2401923 | dsdv_slice_lepe_mu_C__t1 | sdc_lint | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-1712908 | dsdv_slice_lepe_nh_mus_C__t1 | 3_2_place_iop | 3.2 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mu_C__t1-1824105 | dsdv_slice_lepw_mu_C__t1 | 3_3_place_gp | 3.1 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mus_C__t1-1464717 | dsdv_slice_lepw_mus_C__t1 | 3_1_place_gp_skip_io | 3.3 | overflow best 0.7162 last 0.7162 rows 29 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-405166 | ot_s81sl_leaf__t24 | 5_2_route | 10.4 | drt_violations best 126848 last 126848 rows 1 | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t44__clf4ea6d4b-1241315 | ot_s81sl_leaf__t44 | tt_setup_repair_grt | 6.8 | last meaningful line 0.0 h ago (467/467 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-3104691 | sle_hc0 | postcts_gate_TT | 8.4 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-127165 | sle_hc2 | postcts_gate_FF | 10.6 | last meaningful line -0.0 h ago (60488/60488 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t51-353325 | slice_station__t51 | 5_2_route | 10.4 | drt_violations best 83488 last 83488 rows 1 | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-374123 | slw_fe_v2 | 5_1_grt | 10.4 | last meaningful line 0.0 h ago (2116/2116 lines) | YOUNG: evidence 1.8 h < 6 h |  |
| epyc13 | dpkit-cbf_q01-2184719 | cbf_q01 | 5_2_route | 2.3 | last meaningful line 0.2 h ago (291/292 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3390276 | col_h10_r2__t1 | 5_2_route | 10.3 | drt_violations best 6 last 6 rows 23 | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2691948 | col_h9_r1__t1 | 5_1_grt | 10.7 | last meaningful line 3.2 h ago (1282/2323 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r2__t1__cl774acf45__pv11b6518d-501177 | col_h9_r2__t1 | 5_2_route | 0.7 | last meaningful line 0.0 h ago (1272/1272 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-coll_core-3320511 | coll_core | 5_1_grt | 4.2 | last meaningful line 0.3 h ago (277/1283 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-coll_core-3405214 | coll_core | 4_1_cts | 1.5 | last meaningful line 0.0 h ago (11931/11931 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v1e-874553 | kv3_pv_v1e | 3_3_place_gp | 0.4 | overflow best 0.7643 last 0.7643 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | dpkit-kv3_pv_v3e-1118560 | kv3_pv_v3e | pregrt_ff_hold | 8.5 | repair_TNS best 119591 last 119591 rows 1 | YOUNG: evidence 1.4 h < 2.5 h |  |
| epyc13 | dpkit-kv3_pv_v4n-886636 | kv3_pv_v4n | 3_3_place_gp | 0.4 | last meaningful line -0.0 h ago (18/18 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v4ne-1118323 | kv3_pv_v4ne | 5_1_grt | 8.5 | last meaningful line 0.8 h ago (284/1290 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v5-3688609 | kv3_pv_v5 | 3_5_place_dp | 1.3 | last meaningful line 0.0 h ago (173/173 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t12-2219523 | ot_s81sl_leaf__t12 | tt_setup_repair | 2.3 | repair_TNS best 3410.53 last 3410.53 rows 630 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t17-2237731 | ot_s81sl_leaf__t17 | pregrt_ff_hold | 2.3 | repair_TNS best 635176 last 635176 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t2-1868698 | ot_s81sl_leaf__t2 | pregrt_ff_hold | 2.6 | repair_TNS best 745325 last 745325 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t22-3304307 | ot_s81sl_leaf__t22 | 5_1_grt | 4.3 | last meaningful line 0.8 h ago (282/1291 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t23-1239201 | ot_s81sl_leaf__t23 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (136/136 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t24__cl2456157b-1222554 | ot_s81sl_leaf__t24 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (184/184 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t26-3516501 | ot_s81sl_leaf__t26 | pregrt_ff_hold | 1.5 | repair_TNS best 702882 last 702882 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t3-3224614 | ot_s81sl_leaf__t3 | pregrt_ff_hold | 4.3 | repair_TNS best 1.07881e+06 last 1.07881e+06 rows 1 | YOUNG: evidence 1.0 h < 2.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t41-2402158 | ot_s81sl_leaf__t41 | 5_1_grt | 2.2 | last meaningful line 0.0 h ago (154/154 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t42-3003862 | ot_s81sl_leaf__t42 | tt_setup_repair_grt | 4.5 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t44__clf6cf8492-3949043 | ot_s81sl_leaf__t44 | 5_1_grt | 3.9 | last meaningful line 0.5 h ago (282/1289 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t47-3911188 | ot_s81sl_leaf__t47 | 5_1_grt | 3.9 | last meaningful line 0.2 h ago (283/1288 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t5-1075919 | ot_s81sl_leaf__t5 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (345/345 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t50-2956027 | ot_s81sl_leaf__t50 | pregrt_ff_hold | 1.8 | repair_Violations best 1466 last 1466 rows 14 | YOUNG: stage 0.5 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t54__cl706d9749-2317378 | ot_s81sl_leaf__t54 | 5_1_grt | 2.2 | last meaningful line 0.5 h ago (277/1285 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t56-2871617 | ot_s81sl_leaf__t56 | 4_1_cts | 1.9 | last meaningful line 0.0 h ago (9908/9908 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t61-1124277 | ot_s81sl_leaf__t61 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (209/209 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t65-3277649 | ot_s81sl_leaf__t65 | 4_1_cts | 1.6 | last meaningful line 0.0 h ago (8843/8843 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t71-2860207 | ot_s81sl_leaf__t71 | pregrt_ff_hold | 1.9 | repair_TNS best 680037 last 680037 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-1419669 | slw_hc3 | postplace_setup | 0.0 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_l1__cla2a78701-985414 | slw_su_l1 | 5_2_route | 8.7 | drt_violations best 1 last 1 rows 49 | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc13 | drdfull_drt_s81_v2_drt | drdfull_drt_s81_v2_drt | drt | 3.7 | last meaningful line 3.5 h ago (2508/2508 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv6a7ae122-4075228 | col_h10_r1__t1 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvcd889288-4077441 | col_h10_r2__t1 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-4080361 | col_h9_r1__t1 | postplace_setup | 0.0 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-3912693 | col_h9_r1__t1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (719/719 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pva2370bfd-3913298 | col_h9_r1__t1 | 4_1_cts | 0.2 | repair_Viol best 1 last 1 rows 2 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-3914126 | col_h9_r1__t1 | 4_1_cts | 0.2 | repair_Violations best 147 last 189 rows 23 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvfd79e8b6-3915587 | col_h9_r2__t1 | 4_1_cts | 0.2 | repair_Violations best 2700 last 2700 rows 11 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-coll_core-40999 | coll_core | 5_1_grt | 7.9 | last meaningful line 0.5 h ago (279/1287 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc2 | dpkit-hd_mesh-3644787 | hd_mesh | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (6694/6694 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hgi_v2__cle0015330-3132492 | kv3_hgi_v2 | 5_2_route | 5.0 | last meaningful line 0.2 h ago (275/276 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc2 | dpkit-ot_s81sl_kv_leaf__t5-4081900 | ot_s81sl_kv_leaf__t5 | postplace_setup | 0.0 | last meaningful line 0.0 h ago (24/24 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-4091062 | ot_s81sl_leaf__t24 | port_bind | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-serdes__t13-1541219 | serdes__t13 | tt_setup_repair | 2.3 | repair_Viol best 45 last 45 rows 56 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc2 | dpkit-serdes__t14-1208863 | serdes__t14 | 5_1_grt | 2.7 | last meaningful line 0.0 h ago (1999/1999 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc2 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-1644111 | sle_hc0 | postcts_gate_TT | 6.4 | last meaningful line 0.0 h ago (807/807 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | dpkit-sle_st_a_v1__cl989804f6__cl18eece69-3650382 | sle_st_a_v1 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (7137/7137 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-1570651 | sle_st_a_v2 | postcts_gate_TT | 2.3 | last meaningful line 0.0 h ago (947/947 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2751217 | slw_fe_v1 | tt_setup_repair_grt | 13.0 | repair_Violations best 6 last 24 rows 86 | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc2 | dpkit-slw_fw_v3-2843977 | slw_fw_v3 | 5_2_route | 12.9 | drt_violations best 16814 last 16814 rows 2 | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc2 | otc-3623340-4027 | 3623340 | signoff | 0.4 | last meaningful line 0.3 h ago (3/3 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | tiles_tiles_head_T2_t17_19 | tiles_tiles_head_T2_t17_19 | drt | 0.0 | last meaningful line 0.0 h ago (200/200 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | tiles_tiles_head_T2_t19_22 | tiles_tiles_head_T2_t19_22 | drt | 0.1 | last meaningful line 0.0 h ago (263/263 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_head_T2_t19_9 | tiles_tiles_head_T2_t19_9 | drt | 0.0 | last meaningful line 0.0 h ago (200/200 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | tiles_tiles_head_T2_t21_15 | tiles_tiles_head_T2_t21_15 | drt | 0.1 | last meaningful line 0.0 h ago (202/202 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_head_T2_t21_24 | tiles_tiles_head_T2_t21_24 | drt | 0.0 | last meaningful line 0.0 h ago (198/198 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | tiles_tiles_head_T2_t21_27 | tiles_tiles_head_T2_t21_27 | drt | 0.1 | last meaningful line 0.0 h ago (202/202 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_head_T2_t23_15 | tiles_tiles_head_T2_t23_15 | drt | 0.1 | last meaningful line 0.0 h ago (206/206 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_head_T2_t23_17 | tiles_tiles_head_T2_t23_17 | drt | 0.1 | last meaningful line 0.0 h ago (256/256 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_head_T2_t23_9 | tiles_tiles_head_T2_t23_9 | drt | 0.0 | last meaningful line 0.0 h ago (202/202 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | tiles_tiles_head_T2_t27_19 | tiles_tiles_head_T2_t27_19 | drt | 0.0 | last meaningful line 0.0 h ago (196/196 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | tiles_tiles_head_T2_t8_17 | tiles_tiles_head_T2_t8_17 | drt | 0.0 | last meaningful line 0.0 h ago (192/192 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | tiles_tiles_head_T2_t8_24 | tiles_tiles_head_T2_t8_24 | drt | 0.0 | last meaningful line 0.0 h ago (200/200 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v4e-2393748 | kv3_pv_v4e | 5_1_grt | 8.2 | last meaningful line 0.8 h ago (283/1291 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v8e-3165056 | kv3_pv_v8e | tt_setup_repair_grt | 12.5 | repair_Violations best 113 last 139 rows 151 | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t15-3467508 | ot_s81sl_leaf__t15 | tt_setup_repair_grt | 2.1 | repair_Viol best 7 last 7 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t21-3470808 | ot_s81sl_leaf__t21 | 5_1_grt | 2.1 | last meaningful line 0.3 h ago (278/1285 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t38-1286694 | ot_s81sl_leaf__t38 | 5_1_grt | 3.5 | last meaningful line 0.1 h ago (170/170 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t40__cl86ea32b3__sid5S-90375 | ot_s81sl_leaf__t40 | 5_2_route | 4.3 | last meaningful line 0.1 h ago (277/278 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t66-1104465 | ot_s81sl_leaf__t66 | 5_1_grt | 3.6 | last meaningful line 0.7 h ago (285/1294 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t73-1106000 | ot_s81sl_leaf__t73 | 5_1_grt | 3.6 | last meaningful line 0.5 h ago (280/1290 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t9-3468845 | ot_s81sl_leaf__t9 | pregrt_ff_hold | 2.1 | repair_TNS best 855000 last 855000 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-serdes__t1__clfe1f0815-2810353 | serdes__t1 | 5_1_grt | 8.0 | last meaningful line 5.5 h ago (282/1320 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t3-3302972 | serdes__t3 | 5_1_grt | 7.6 | last meaningful line 4.5 h ago (284/1331 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_hc0__cl05696ed1-1684369 | sle_hc0 | 5_2_route | 11.2 | drt_violations best 11687 last 11687 rows 3 | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc7 | dpkit-slw_su_l1__cla2a78701-3872349 | slw_su_l1 | generate_abstract | 12.2 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1735873-15160 | 1735873 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | tiles_tiles_head_T2_t21_14 | tiles_tiles_head_T2_t21_14 | drt | 0.1 | last meaningful line 0.0 h ago (260/260 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_tiles_head_T2_t27_14 | tiles_tiles_head_T2_t27_14 | drt | 0.1 | last meaningful line 0.0 h ago (265/265 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_tiles_head_T2_t27_17 | tiles_tiles_head_T2_t27_17 | drt | 0.0 | last meaningful line 0.0 h ago (188/188 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | tiles_tiles_head_T2_t2_7 | tiles_tiles_head_T2_t2_7 | drt | 0.0 | last meaningful line 0.0 h ago (206/206 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-138317 | col_h10_r0_p1__t1 | pregrt_ff_hold | 5.5 | repair_TNS best 92321.5 last 92321.5 rows 1 | YOUNG: stage 1.0 h < 1 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-3843331 | col_h10_r1__t1 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (228/228 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-3752328 | col_h10_r1__t1 | 4_2_tapbal_grt | 1.8 | last meaningful line 1.0 h ago (70/105 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-3863174 | col_h10_r1__t1 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (273/273 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-3864077 | col_h10_r1__t1 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (100/100 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pve28d14fa-3721672 | col_h10_r1__t1 | 2_1_floorplan | 0.1 | repair_Viol best 3559 last 3559 rows 231 | YOUNG: stage 0.0 h < 1 h |  |
| epyc8 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv16277ca6-2858697 | col_h10_r2__t1 | 3_5_place_dp | 0.4 | repair_Violations best 125 last 125 rows 23 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | tt_setup_repair | 1.8 | repair_TNS best 56921.1 last 56921.1 rows 200 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11dcdcd2-2870430 | col_h9_r1__t1 | 3_4_place_resized | 0.4 | last meaningful line 0.0 h ago (59/59 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8aaf8508-2893581 | col_h9_r1__t1 | 3_3_place_gp | 0.4 | overflow best 0.225 last 0.225 rows 35 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-kv3_hg_v1__r889141819-2391842 | kv3_hg_v1__r889141819 | tt_setup_repair | 2.5 | repair_Viol best 1121 last 1121 rows 76 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-kv3_hg_v1__r8dffc461a-2072083 | kv3_hg_v1__r8dffc461a | tt_setup_repair | 2.6 | repair_Violations best 5370 last 5370 rows 94 | YOUNG: stage 0.8 h < 1 h |  |
| epyc8 | dpkit-kv3_hg_v1p3__r81da466fe-2379230 | kv3_hg_v1p3__r81da466fe | tt_setup_repair | 2.5 | repair_Violations best 19274 last 19274 rows 26 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-kv3_hg_v1p3__r838481cd7-2675988 | kv3_hg_v1p3__r838481cd7 | tt_setup_repair | 2.3 | repair_Violations best 56369 last 56369 rows 11 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-kv3_hg_v1p5-2398632 | kv3_hg_v1p5 | tt_setup_repair | 2.4 | repair_Violations best 28152 last 28152 rows 14 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-kv3_hg_v1p6-2401073 | kv3_hg_v1p6 | tt_setup_repair | 2.4 | repair_Viol best 1277 last 1277 rows 60 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-kv3_hub_Eo-1873031 | kv3_hub_Eo | 4_1_cts | 0.8 | last meaningful line 0.3 h ago (9783/9783 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hub_Wo-1725772 | kv3_hub_Wo | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (255/255 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v12e-2502632 | kv3_pv_v12e | 3_1_place_gp_skip_io | 0.5 | overflow best 0.8311 last 0.8311 rows 7 | YOUNG: stage 0.0 h < 1 h |  |
| epyc8 | dpkit-kv3_pv_v4e-2835659 | kv3_pv_v4e | pregrt_ff_hold | 6.2 | repair_TNS best 35306.8 last 35306.8 rows 1 | YOUNG: stage 1.0 h < 1 h |  |
| epyc8 | dpkit-seqhost__t1-566811 | seqhost__t1 | 5_2_route | 9.3 | last meaningful line 0.3 h ago (283/284 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t13-1729507 | serdes__t13 | 3_1_place_gp_skip_io | 0.9 | overflow best 0.8518 last 0.8518 rows 26 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-sle_st_a_v1__cl67389ecd-3469483 | sle_st_a_v1 | 5_2_route | 12.6 | drt_violations best 1 last 1 rows 50 | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2091321 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_4_place_resized | 2.6 | repair_Remaining best 448242 last 448242 rows 90 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t3-2048145 | svc_hi_dsdv_svc_rs__t3 | 3_5_place_dp | 2.6 | last meaningful line 0.3 h ago (49/49 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2904017 | svc_lo_dsdv_svc_rs_w__t1 | 3_3_place_gp | 2.2 | overflow best 0.6366 last 0.6366 rows 28 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | eco2-base-2392827 | eco2-base | signoff | 0.6 | last meaningful line 0.5 h ago (3/3 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | so_3343890_ff_85544 | so_3343890_ff_85544 | signoff | 0.2 |  | NO-DATA: empty log |  |
| epyc8 | so_3343890_tt_85544 | so_3343890_tt_85544 | signoff | 0.2 |  | NO-DATA: empty log |  |
| epyc8 | tiles_tiles_head_T2_t5_19 | tiles_tiles_head_T2_t5_19 | drt | 0.1 | last meaningful line 0.0 h ago (206/206 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2475521 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 1.6 | last meaningful line 0.0 h ago (72/74 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg-820898 | kv3_hg | 5_1_grt | 3.2 | last meaningful line 0.1 h ago (310/312 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1__r88f4bfb40-3736150 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 4.3 | last meaningful line 0.1 h ago (182/182 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p3__r838481cd7-2835277 | kv3_hg_v1p3__r838481cd7 | 3_5_place_dp | 1.4 | last meaningful line 0.1 h ago (140/140 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi-4183315 | kv3_hgi | tt_setup_repair_grt | 3.9 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v3-3786661 | kv3_hgi_v3 | 5_1_grt | 4.2 | last meaningful line 1.5 h ago (304/1314 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_C-1659075 | kv3_hub_C | 3_5_place_dp | 12.2 | last meaningful line 1.0 h ago (59/59 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v12-3127959 | kv3_pv_v12 | 4_1_cts | 1.2 | last meaningful line 0.1 h ago (7634/7634 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v2-1975976 | kv3_pv_v2 | pregrt_ff_hold | 9.4 | repair_TNS best 125913 last 125913 rows 1 | YOUNG: evidence 1.6 h < 2.5 h |  |
| epyc9 | dpkit-kv3_pv_v8e-3464342 | kv3_pv_v8e | tt_setup_repair_grt | 11.3 | repair_Violations best 113 last 139 rows 151 | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc9 | dpkit-native59-1032838 | native59 | 5_2_route | 10.2 | last meaningful line 0.1 h ago (139/139 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-3920551 | sle_ctl | 4_1_cts | 4.1 | last meaningful line 0.3 h ago (16235/16235 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc9 | dpkit-sle_fw_v2__cl69f5e854-361840 | sle_fw_v2 | 5_1_grt | 10.6 | repair_TNS best 152700 last 152700 rows 5 | YOUNG: evidence 6.0 h < 7.5 h |  |
| epyc9 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-3275677 | sle_hc0 | 5_2_route | 11.5 | last meaningful line 0.2 h ago (299/300 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-98755 | sle_hc2 | 5_2_route | 10.8 | drt_violations best 10076 last 10076 rows 2 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc9 | dpkit-sle_sc_v1__cl115da35f-3391247 | sle_sc_v1 | 5_2_route | 11.4 | drt_violations best 107990 last 107990 rows 1 | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc9 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2543606 | slw_fe_v1 | tt_setup_repair_grt | 11.8 | repair_Violations best 6 last 24 rows 86 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-345438 | slw_fw_v1 | postcts_gate_TT | 10.6 | last meaningful line -0.0 h ago (83538/83538 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-slw_hc2__cla3497502__cl16607c7a-4053792 | slw_hc2 | 4_1_cts | 4.0 | last meaningful line 0.2 h ago (5484/5484 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_hc2__cla3497502__cldc737267-4105921 | slw_hc2 | 2_1_floorplan | 0.3 | last meaningful line 0.0 h ago (105/105 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-124233 | slw_st_b_v1 | 5_2_route | 12.8 | drt_violations best 92408 last 92408 rows 1 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-2623449 | slw_st_b_v1 | 5_2_route | 11.7 | last meaningful line 0.1 h ago (278/278 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_l1__clcc9d0155-2238445 | slw_su_l1 | 5_2_route | 9.2 | drt_violations best 3 last 3 rows 45 | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc9 | eco2-base-2901236 | eco2-base | - | 1.4 |  | NO-DATA: no log found |  |
| epyc9 | otc-56541-6329 | 56541 | signoff | 0.2 | last meaningful line 0.2 h ago (3/3 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_3968462_ff_79625 | so_3968462_ff_79625 | signoff | 0.4 |  | NO-DATA: empty log |  |
| epyc9 | so_3968462_tt_79625 | so_3968462_tt_79625 | signoff | 0.4 |  | NO-DATA: empty log |  |
| epyc9 | tiles_tiles_head_T2_t17_7 | tiles_tiles_head_T2_t17_7 | drt | 0.1 | last meaningful line 0.0 h ago (206/206 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | tiles_tiles_head_T2_t21_9 | tiles_tiles_head_T2_t21_9 | drt | 0.0 | last meaningful line 0.0 h ago (190/190 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-cbx_q10__cl94a12200_h-554421 | cbx_q10 | hat_gate_before_FF | 0.3 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv-664116 | kv3_pv | tt_setup_repair | 0.3 | repair_Violations best 1128 last 1207 rows 29 | YOUNG: stage 0.3 h < 1 h |  |
| intel1 | dpkit-kv3_pve-854008 | kv3_pve | tt_setup_repair | 0.3 | repair_Viol best 695 last 695 rows 15 | YOUNG: stage 0.3 h < 1 h |  |
| intel1 | dpkit-sle_fw_v1__cl9d029624-1144535 | sle_fw_v1 | 5_1_grt | 9.7 | last meaningful line 0.5 h ago (333/1944 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel1 | dpkit-sle_hc0__cl05696ed1-1959611 | sle_hc0 | postcts_gate_FF | 12.9 | last meaningful line 0.1 h ago (810/810 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-460611 | sle_hc2 | hat_gate_before_TT | 0.3 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-sle_st_a_v1__cl67389ecd-2483051 | sle_st_a_v1 | 5_2_route | 11.4 | drt_violations best 2543 last 2543 rows 4 | YOUNG: evidence 4.8 h < 7.5 h |  |
| intel1 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-716230 | sle_st_a_v1 | hat_gate_before_FF | 0.3 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-sle_stm_v1__cl27746664-2485754 | sle_stm_v1 | 5_2_route | 11.4 | last meaningful line 0.0 h ago (21/21 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-sle_stm_v1__cl27746664-760455 | sle_stm_v1 | hat_gate_before_TT | 0.3 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-sle_su_c-862048 | sle_su_c | tt_setup_repair | 0.3 | repair_TNS best 12529.8 last 12529.8 rows 130 | YOUNG: stage 0.3 h < 1 h |  |
| intel1 | dpkit-slice_station__t52-3789341 | slice_station__t52 | 5_2_route | 10.6 | drt_violations best 27506 last 27506 rows 1 | YOUNG: evidence 3.9 h < 7.5 h |  |
| intel1 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-603473 | slw_fe_v1 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (99/99 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-795807 | slw_st_a_v1 | hat_gate_before_FF | 0.3 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-slw_st_a_v2__clf4365a62-540939 | slw_st_a_v2 | postcts_gate_TT | 0.3 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-cbn_q01__clab6e67f2-3327436 | cbn_q01 | 5_1_grt | 6.1 | last meaningful line 0.1 h ago (160/160 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-cbn_q01__clab6e67f2-3446169 | cbn_q01 | hat_gate_after_TT | 9.7 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-col_h10_r2__t1__cl99efd374__pv7a8a5452-1722571 | col_h10_r2__t1 | 2_1_floorplan | 0.1 | repair_Viol best 2204 last 2204 rows 1050 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11c696bc-1878195 | col_h9_r1__t1 | synth_odb_v | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-1617693 | col_h9_r1__t1 | 2_1_floorplan | 0.1 | repair_Viol best 3589 last 3589 rows 1286 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4108910d-1735549 | col_h9_r1__t1 | 2_1_floorplan | 0.1 | repair_Viol best 3589 last 3589 rows 590 | YOUNG: stage 0.0 h < 1 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49636389-1843559 | col_h9_r1__t1 | 2_1_floorplan | 0.1 | repair_Viol best 3589 last 3589 rows 32 | YOUNG: stage 0.0 h < 1 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49f0ba38-1738594 | col_h9_r1__t1 | 2_1_floorplan | 0.1 | repair_Viol best 3589 last 3589 rows 596 | YOUNG: stage 0.0 h < 1 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b-1863769 | col_h9_r1__t1 | 2_1_floorplan | 0.0 | last meaningful line 0.0 h ago (22/22 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv637e5d47-1867963 | col_h9_r1__t1 | 2_1_floorplan | 0.0 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_lepe_mu_LP__t2-4130762 | dsdv_slice_lepe_mu_LP__t2 | 3_4_place_resized | 0.9 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_hgi_v8-693418 | kv3_hgi_v8 | 5_1_grt | 5.1 | last meaningful line 2.5 h ago (313/1323 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_hub_Wi-279109 | kv3_hub_Wi | 3_3_place_gp | 3.0 | overflow best 0.6564 last 0.6564 rows 19 | YOUNG: stage 0.8 h < 1 h |  |
| intel2 | dpkit-kv3_pc_v1__cl23f6a148-993800 | kv3_pc_v1 | 3_5_place_dp | 3.6 | last meaningful line 1.3 h ago (66/66 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v4n-136608 | kv3_pv_v4n | 3_3_place_gp | 0.8 | overflow best 0.4893 last 0.4893 rows 23 | YOUNG: stage 0.3 h < 1 h |  |
| intel2 | dpkit-kv3_pv_v6n-1662989 | kv3_pv_v6n | 4_1_cts | 2.0 | last meaningful line 0.0 h ago (7802/7803 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_sys_c-1658254 | kv3_sys_c | 4_1_cts | 2.0 | last meaningful line 0.1 h ago (6323/6323 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t6-547706 | ot_s81sl_leaf__t6 | 3_3_place_gp | 0.7 | overflow best 0.6363 last 0.6366 rows 10 | YOUNG: stage 0.3 h < 1 h |  |
| intel2 | dpkit-serdes__t16-3953498 | serdes__t16 | 3_1_place_gp_skip_io | 1.0 | overflow best 0.9315 last 0.9428 rows 15 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-sle_fw_v1__clf58b4dfb-2042900 | sle_fw_v1 | 5_1_grt | 10.0 | last meaningful line 0.1 h ago (2032/2038 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel2 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-345626 | sle_st_b_v1 | pregrt_ff_hold | 5.3 | repair_TNS best 14922.2 last 14922.2 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| intel2 | dpkit-slw_st_a_v1__clb036e152-2991832 | slw_st_a_v1 | 6_report | 10.5 | last meaningful line 0.0 h ago (148/148 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-2783471 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_5_place_dp | 2.6 | last meaningful line 1.0 h ago (46/46 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-816491 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.0 h ago (33/33 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-2622556 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_5_place_dp | 2.6 | last meaningful line 0.8 h ago (45/45 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-829605 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.0 h ago (32/32 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1_rs-2824801 | svc_hi_dsdv_svc_rs__t1_rs | 3_5_place_dp | 1.5 | last meaningful line 0.0 h ago (98/98 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t2_att-2837788 | svc_hi_dsdv_svc_rs__t2_att | 3_4_place_resized | 1.5 | last meaningful line -0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-2656843 | svc_hi_dsdv_svc_rs__t3_rs | 3_5_place_dp | 2.6 | last meaningful line 1.8 h ago (47/47 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t4-2778084 | svc_hi_dsdv_svc_rs__t4 | 3_5_place_dp | 2.6 | last meaningful line 1.3 h ago (46/46 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t4_att-2630763 | svc_hi_dsdv_svc_rs__t4_att | 3_4_place_resized | 1.6 | repair_Remaining best 228250 last 228250 rows 95 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t5-2646902 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 2.6 | last meaningful line 1.3 h ago (47/47 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-3518010 | svc_hi_dsdv_svc_rs__t6_rs | 3_5_place_dp | 2.5 | last meaningful line 1.3 h ago (47/47 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel2 | otc-1579996-29955 | 1579996 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-kv3_pc_v1__cl4ea58a5c__r8afe1e027-1754335 | kv3_pc_v1 | 3_5_place_dp | 2.6 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-2504408 | kv3_pc_v1 | 3_5_place_dp | 2.1 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc2 | dpkit-col_h10_r2__t1__cl99efd374__pv4c1f67ff-4078732 | col_h10_r2__t1 | 4_1_cts | 0.0 |  | KEEP: col_h10_r2__t1__cl99efd374__pv4c1f67ff	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-3576094 | col_h10_r1__t1 | 2_1_floorplan | 0.1 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| intel1 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-126789 | col_h9_r1__t1 | 4_1_cts | 0.4 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-1883651 | col_h10_r2__t1 | lec | 0.0 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-ot_s81sl_leaf__t16-1244302 | ot_s81sl_leaf__t16 | 5_1_grt | 6.8 | repair_TNS best 0 last 0 rows 21 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc2 | dpkit-serdes__t13-1541515 | serdes__t13 | 4_1_cts | 2.3 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-1287332 | ot_s81sl_leaf__t24 | 5_1_grt | 3.5 | repair_TNS best 0 last 0 rows 5 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | dpkit-serdes__t12-2022557 | serdes__t12 | 5_1_grt | 8.4 | last meaningful line 0.1 h ago (2169/2195 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-serdes__t1__clb45db5be-2332171 | serdes__t1 | 5_1_grt | 8.2 | last meaningful line 5.7 h ago (280/1314 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-serdes__t2-2020346 | serdes__t2 | 5_1_grt | 8.4 | repair_Remaining best 149336 last 149336 rows 230 | before-window best 378336, window best 149336 | PROGRESS: repair_Remaining improved 60.5 % in window |  |
| epyc7 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-2520160 | sle_st_a_v2 | 5_2_route | 10.7 | drt_violations best 407 last 481 rows 21 | before-window best 74638, window best 407 | PROGRESS: drt_violations improved 99.5 % in window |  |
| epyc7 | dpkit-sle_su_l1__cl5ea486db-2050807 | sle_su_l1 | 5_2_route | 11.0 | drt_violations best 1556 last 2474 rows 20 | before-window best 106676, window best 1556 | PROGRESS: drt_violations improved 98.5 % in window |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv1a6ec9c2-2360602 | col_h10_r1__t1 | 3_5_place_dp | 0.6 | repair_Violations best 0 last 0 rows 32 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-2528883 | col_h9_r0_p4__t1 | pregrt_ff_hold | 6.4 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-1391503 | sle_st_a_v1 | 5_2_route | 10.7 | drt_violations best 0 last 0 rows 28 | PROGRESS: drt_violations reached 0 |  |
| epyc9 | dpkit-sle_st_a_v2__pv4242de79-569615 | sle_st_a_v2 | 5_2_route | 10.5 | drt_violations best 123 last 123 rows 25 | before-window best 69538, window best 123 | PROGRESS: drt_violations improved 99.8 % in window |  |
| epyc9 | dpkit-slw_su_l1__cla2a78701-4108710 | slw_su_l1 | 5_2_route | 12.9 | drt_violations best 38 last 38 rows 54 | before-window best 131, window best 38 | PROGRESS: drt_violations improved 71.0 % in window |  |
| intel1 | dpkit-col_h9_r1__t1__clf32cde8d__pvee46d7b8-133168 | col_h9_r1__t1 | 4_1_cts | 0.4 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | STATUS | 10.5 | last meaningful line 1.4 h ago (9/9 lines) | PROGRESS: log still growing |  |
