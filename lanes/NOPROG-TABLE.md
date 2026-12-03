# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-03 04:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 25, 'UNSIGNABLE': 1, 'GRT-LABEL': 9, 'YOUNG': 192, 'NO-DATA': 8, 'KEEP': 5, 'PROGRESS': 47}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-259888 | col_h9_r1__t1 | pregrt_ff_hold | 5.3 | repair_TNS best 233196 last 233196 rows 1 | before-window best 233196, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc10 | dpkit-kv3_pv_v8e-2011357 | kv3_pv_v8e | tt_setup_repair_grt | 15.2 | repair_Violations best 46 last 60 rows 91 | before-window best 46, window best - | NO-PROGRESS: no new repair_Violations row in 6 h | REPORTED (cancel next pass) |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2cabd9a9-93697 | col_h9_r1__t1 | pregrt_ff_hold | 5.7 | repair_TNS best 179482 last 179482 rows 1 | before-window best 179482, window best 179482 | NO-PROGRESS: repair_TNS best 179482 vs 179482 before window: < 2 % in 2 h | CANCELLED |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv7b8853b5-413426 | col_h9_r2__t1 | pregrt_ff_hold | 4.5 | repair_TNS best 43223.4 last 43223.4 rows 1 | before-window best 43223.4, window best 43223.4 | NO-PROGRESS: repair_TNS best 43223.4 vs 43223.4 before window: < 2 % in 2 h | REPORTED (cancel next pass) |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv9e92407b-951937 | col_h9_r2__t1 | pregrt_ff_hold | 4.3 | repair_TNS best 33848 last 33848 rows 1 | before-window best 33848, window best 33848 | NO-PROGRESS: repair_TNS best 33848 vs 33848 before window: < 2 % in 2 h | REPORTED (cancel next pass) |
| epyc2 | dpkit-serdes__t14-1208863 | serdes__t14 | 5_2_route | 43.2 | drt_violations best 1377 last 2260 rows 30 | before-window best 1377, window best 2260 | NO-PROGRESS: drt_violations best 2260 vs 1377 before window: < 2 % in 6 h | CANCELLED |
| epyc7 | drdfull_u1_kv_c0d7_drt | drdfull_u1_kv_c0d7_drt | drt | 32.7 | last meaningful line 20.0 h ago (1421/1421 lines) | NO-PROGRESS: no new non-iteration log line for 20.0 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-138317 | col_h10_r0_p1__t1 | 5_1_grt | 46.0 | grt rounds 8 overflow 15:8129 -> 20:7563 -> 25:7290 -> 30:4352 -> 35:4047 -> 40:4454 | UNSIGNABLE: GRT overflow flat: overflow 4047 at iteration 35 -> 4454 at iteration 40: flat f | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 42.3 | drt_violations best 5 last 5 rows 42 | before-window best 5, window best 5 | NO-PROGRESS: drt_violations best 5 vs 5 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-COLROUTE-HOPS decid |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4108910d-244647 | col_h9_r1__t1 | pregrt_ff_hold | 5.3 | repair_TNS best 179482 last 179482 rows 1 | before-window best 179482, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv7466df46-3734712 | col_h9_r1__t1 | pregrt_ff_hold | 5.6 | repair_TNS best 185946 last 185946 rows 1 | before-window best 185946, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | CANCELLED |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvebe696ff-2375807 | col_h9_r1__t1 | pregrt_ff_hold | 6.1 | repair_TNS best 263529 last 263529 rows 1 | before-window best 263529, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4-217515 | svc_hi_dsdv_svc_rs__t4 | 3_5_place_dp | 11.5 | last meaningful line 10.0 h ago (70/70 lines) | NO-PROGRESS: no new non-iteration log line for 10.0 h | REPORT-ONLY: lane-own kit (S10-SVC decides; never  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4-3423524 | svc_hi_dsdv_svc_rs__t4 | 3_5_place_dp | 11.9 | last meaningful line 10.3 h ago (69/69 lines) | NO-PROGRESS: no new non-iteration log line for 10.3 h | REPORT-ONLY: lane-own kit (S10-SVC decides; never  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t5-1192050 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 11.0 | last meaningful line 9.5 h ago (70/70 lines) | NO-PROGRESS: no new non-iteration log line for 9.5 h | REPORT-ONLY: lane-own kit (S10-SVC decides; never  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl31d0dc4b-2495202 | col_h9_r0_p3__t1 | pregrt_ff_hold | 6.2 | repair_TNS best 5779.16 last 5779.16 rows 1 | before-window best 5779.16, window best 5779.16 | NO-PROGRESS: repair_TNS best 5779.16 vs 5779.16 before window: < 2 % in 2 h | REPORTED (cancel next pass) |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-2797197 | col_h9_r1__t1 | pregrt_ff_hold | 6.0 | repair_TNS best 263529 last 263529 rows 1 | before-window best 263529, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 32.7 | last meaningful line 8.1 h ago (1516/1516 lines) | NO-PROGRESS: no new non-iteration log line for 8.1 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel1 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvcf44b14c-635841 | col_h9_r2__t1 | pregrt_ff_hold | 5.2 | repair_TNS best 161870 last 161870 rows 1 | before-window best 161870, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | CANCELLED |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | STATUS | 51.0 | last meaningful line 23.4 h ago (9/9 lines) | NO-PROGRESS: no new non-iteration log line for 23.4 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel2 | dpkit-serdes__t15__cla3d02796-1974965 | serdes__t15 | 5_1_grt | 36.2 | last meaningful line 10.0 h ago (288/1343 lines) | NO-PROGRESS: no new non-iteration log line for 10.0 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 36.2 | last meaningful line 31.1 h ago (281/1361 lines) | NO-PROGRESS: no new non-iteration log line for 31.1 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t3-2029422 | serdes__t3 | 5_1_grt | 36.2 | last meaningful line 21.0 h ago (287/1368 lines) | NO-PROGRESS: no new non-iteration log line for 21.0 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 36.1 | last meaningful line 30.4 h ago (282/1346 lines) | NO-PROGRESS: no new non-iteration log line for 30.4 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-3121679 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 39.2 | last meaningful line 20.3 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.3 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-3797706 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 39.1 | last meaningful line 20.3 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.3 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-kv3_pv_v5ne-2045778 | kv3_pv_v5ne | 5_1_grt | 15.1 | grt rounds 2 overflow 5:63495 -> 10:43361 | GRT-LABEL: DESIGN-FAIL: overflow 43361 at round 10 > 1000 |  |
| epyc13 | dpkit-kv3_pv_v5n-517696 | kv3_pv_v5n | 5_1_grt | 22.0 | grt rounds 2 overflow 5:73582 -> 10:59929 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc2 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-2310915 | col_h9_r0_p3__t1 | 5_1_grt | 13.8 | grt rounds 4 overflow 5:109062 -> 10:8010 -> 15:6250 -> 20:5918 | GRT-LABEL: DESIGN-FAIL: overflow 8010 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hgi_v1__cl141fc26e-669045 | kv3_hgi_v1 | 5_1_grt | 4.4 | grt rounds 2 overflow 5:90144 -> 10:76888 | GRT-LABEL: DESIGN-FAIL: overflow 76888 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hgi_v6-475768 | kv3_hgi_v6 | 5_1_grt | 13.1 | grt rounds 2 overflow 5:44863 -> 10:35774 | GRT-LABEL: DESIGN-FAIL: overflow 35774 at round 10 > 1000 |  |
| epyc2 | dpkit-serdes__t13-1541515 | serdes__t13 | 5_1_grt | 42.8 | grt rounds 10 overflow 25:6642 -> 30:3444 -> 35:2699 -> 40:2867 -> 45:2466 -> 50:2367 | GRT-LABEL: DESIGN-FAIL: overflow 13274 at round 10 > 1000 |  |
| epyc7 | dpkit-kv3_pv_v1-325025 | kv3_pv_v1 | 5_1_grt | 22.2 | grt rounds 2 overflow 5:38083 -> 10:38036 | GRT-LABEL: DESIGN-FAIL: overflow 38036 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg-813878 | kv3_hg | 5_1_grt | 20.5 | grt rounds 2 overflow 5:53021 -> 10:42659 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| intel1 | dpkit-kv3_pv_v4ne-3138367 | kv3_pv_v4ne | 5_1_grt | 18.8 | grt rounds 2 overflow 5:56353 -> 10:34684 | GRT-LABEL: DESIGN-FAIL: overflow 34684 at round 10 > 1000 |  |
| epyc10 | dpkit-col_h10_r0_p4__t1__pvd11cc58b-2358479 | col_h10_r0_p4__t1 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (3747/3748 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pve28d14fa-2421791 | col_h10_r1__t1 | pregrt_ff_hold | 6.8 | repair_TNS best 131017 last 131017 rows 1 | YOUNG: evidence 1.6 h < 2.5 h |  |
| epyc10 | dpkit-col_h10_r2__t1__cl99efd374__pv7a8a5452-3977076 | col_h10_r2__t1 | pregrt_ff_hold | 2.3 | repair_TNS best 134020 last 134020 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc10 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-428657 | col_h9_r0_p1__t1 | pregrt_ff_hold | 5.1 | repair_TNS best 120562 last 120562 rows 1 | YOUNG: stage 1.0 h < 1 h |  |
| epyc10 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-215154 | col_h9_r0_p2__t1 | pregrt_ff_hold | 5.3 | repair_TNS best 5666.71 last 5666.71 rows 1 | YOUNG: evidence 1.9 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvc11684b5-2943905 | col_h9_r0_p3__t1 | tt_setup_measure | 3.1 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-2877654 | col_h9_r0_p4__t1 | tt_setup_repair | 3.2 | repair_TNS best 695.21 last 695.21 rows 20 | YOUNG: stage 0.9 h < 1 h |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pv8995e794-1982231 | col_h9_r0_p5__t1 | pregrt_ff_hold | 3.9 | repair_TNS best 181105 last 181105 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvb22875c0-2014260 | col_h9_r0_p5__t1 | pregrt_ff_hold | 3.9 | repair_TNS best 151394 last 151394 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvf71da13a-276014 | col_h9_r0_p5__t1 | pregrt_ff_hold | 5.3 | repair_TNS best 170803 last 170803 rows 1 | YOUNG: evidence 2.1 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pv0012ba28-1139652 | col_h9_r0_p6__t1 | 5_1_grt | 7.6 | last meaningful line 0.2 h ago (1282/2289 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2f96c04f-3472259 | col_h9_r1__t1 | pregrt_ff_hold | 2.7 | repair_TNS best 88159 last 88159 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv534ef85e-726349 | col_h9_r1__t1 | tt_setup_repair | 1.5 | repair_TNS best 83981.2 last 83981.2 rows 143 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pva2370bfd-3978831 | col_h9_r1__t1 | pregrt_ff_hold | 2.3 | repair_TNS best 103338 last 103338 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc22584f3-726936 | col_h9_r1__t1 | tt_setup_repair | 1.5 | repair_TNS best 101641 last 101641 rows 102 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-col_h9_r2__t1__cl774acf45__pv11b6518d-2845010 | col_h9_r2__t1 | pregrt_ff_hold | 3.2 | repair_TNS best 12671.1 last 12671.1 rows 1 | YOUNG: evidence 1.7 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf0595d0f-805643 | col_h9_r2__t1 | pregrt_ff_hold | 1.5 | repair_TNS best 79315.8 last 79315.8 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf1445dce-705704 | col_h9_r2__t1 | pregrt_ff_hold | 1.5 | repair_TNS best 106942 last 106942 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf1445dce-781830 | col_h9_r2__t1 | pregrt_ff_hold | 1.5 | repair_TNS best 106942 last 106942 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv22267ca0-3344736 | col_h9_r2__t1 | pregrt_ff_hold | 2.8 | repair_TNS best 177514 last 177514 rows 1 | YOUNG: evidence 1.0 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv2833ee2b-1157907 | col_h9_r2__t1 | tt_setup_repair | 1.2 | repair_TNS best 7888.99 last 7888.99 rows 382 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv31e47bd5-735550 | col_h9_r2__t1 | pregrt_ff_hold | 1.5 | repair_TNS best 108008 last 108008 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv9a22736e-304921 | col_h9_r2__t1 | 5_1_grt | 5.2 | last meaningful line 0.0 h ago (3611/3636 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pvb11188eb-2893838 | col_h9_r2__t1 | tt_setup_repair_grt | 6.5 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepe_mu_LP__t2-2895204 | dsdv_slice_lepe_mu_LP__t2 | 5_1_grt | 6.5 | grt_hold_TNS best 2493.5 last 2493.5 rows 2 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hg_v1p3__r81da466fe-585628 | kv3_hg_v1p3__r81da466fe | 5_1_grt | 5.0 | last meaningful line 0.8 h ago (318/1324 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc__cl5a95b461__r85c02c25c-1605944 | kv3_pc | 3_3_place_gp | 0.8 | overflow best 0.658 last 0.658 rows 24 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r817e6c402-3614102 | kv3_pc_v1 | 3_5_place_dp | 2.5 | last meaningful line 0.8 h ago (66/66 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v12e-1729927 | kv3_pv_v12e | 3_3_place_gp | 0.8 | last meaningful line 0.0 h ago (228/228 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v4-1189914 | kv3_pv_v4 | 4_1_cts | 1.2 | last meaningful line 0.1 h ago (8385/8385 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t32-3005439 | ot_s81sl_leaf__t32 | 3_3_place_gp | 3.1 | overflow best 0.2991 last 0.4973 rows 882 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t25-3414621 | slice_station__t25 | 5_1_grt | 2.7 | last meaningful line 0.1 h ago (148/148 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t29__cl2e5c855a-2460117 | slice_station__t29 | 3_3_place_gp | 0.3 | overflow best 0.2766 last 0.2766 rows 39 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-slice_station__t38-1213267 | slice_station__t38 | abstract_exact | 7.6 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t50__cl39451317-1698191 | slice_station__t50 | 5_2_route | 7.3 | drt_violations best 1834 last 1834 rows 3 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t4-1828110 | svc_lo_dsdv_svc_rs__t4 | 2_1_floorplan | 0.7 | repair_Viol best 4032 last 4032 rows 414 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-3257054 | col_h10_r0_p1__t1 | 3_3_place_gp | 0.7 | last meaningful line 0.0 h ago (314/314 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-547734 | col_h10_r0_p4__t1 | 5_1_grt | 5.3 | last meaningful line 0.5 h ago (1286/2293 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-924979 | col_h10_r1__t1 | pregrt_ff_hold | 5.1 | repair_TNS best 92066.4 last 92066.4 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3835901 | col_h10_r2__t1 | postcts_gate_TT | 6.0 | last meaningful line -0.0 h ago (24532/24532 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv16277ca6-4191755 | col_h10_r2__t1 | 5_1_grt | 5.7 | last meaningful line 0.1 h ago (3500/3532 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-549994 | col_h10_r2__t1 | 5_1_grt | 5.3 | last meaningful line 0.2 h ago (3538/3570 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r2__t1__cl8b686b3e-3654981 | col_h10_r2__t1 | hold_after_tt | 6.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r2__t1__cl99efd374__pv7a8a5452-82252 | col_h10_r2__t1 | 5_1_grt | 5.7 | last meaningful line 0.1 h ago (1282/2290 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pva2e3974f-1976070 | col_h9_r0_p1__t1 | 5_1_grt | 23.4 | last meaningful line 3.3 h ago (1289/2336 lines) | YOUNG: evidence 3.7 h < 6 h |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pvb49c16c8-553621 | col_h9_r0_p1__t1 | pregrt_ff_hold | 5.3 | repair_TNS best 287452 last 287452 rows 1 | YOUNG: evidence 1.0 h < 2.5 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2864163 | col_h9_r0_p2__t1 | 5_2_route | 23.0 | last meaningful line 0.1 h ago (1289/1290 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b-155180 | col_h9_r0_p3__t1 | 2_1_floorplan | 0.2 | repair_Viol best 3023 last 3023 rows 1150 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv1489a898-647573 | col_h9_r0_p3__t1 | pregrt_ff_hold | 5.3 | repair_TNS best 18391.4 last 18391.4 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv625eef47-706766 | col_h9_r0_p3__t1 | pregrt_ff_hold | 5.2 | repair_TNS best 88275.5 last 88275.5 rows 1 | YOUNG: evidence 1.3 h < 2.5 h |  |
| epyc13 | dpkit-col_h9_r0_p5__t1__pvc1b82625-647303 | col_h9_r0_p5__t1 | pregrt_ff_hold | 5.3 | repair_TNS best 242536 last 242536 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pva2370bfd-3708754 | col_h9_r1__t1 | pregrt_ff_hold | 2.8 | repair_TNS best 103338 last 103338 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvf079625b-1107180 | col_h9_r2__t1 | 5_2_route | 7.4 | last meaningful line 0.0 h ago (1274/1274 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pv843b0fff-3979373 | col_h9_r2__t1 | 3_4_place_resized | 0.4 | last meaningful line 0.0 h ago (167/167 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pv9cc104a8-230055 | col_h9_r2__t1 | 5_2_route | 10.0 | last meaningful line 0.1 h ago (1291/1292 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pvb6ec679e-2373318 | col_h9_r2__t1 | 5_2_route | 6.8 | last meaningful line 0.0 h ago (1267/1267 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pvb7e88dd2-4077328 | col_h9_r2__t1 | 5_1_grt | 5.8 | last meaningful line 0.0 h ago (3477/3492 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-3765839 | col_h9_r2__t1 | 5_1_grt | 6.0 | last meaningful line 0.0 h ago (3464/3490 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-coll_core-2391529 | coll_core | postcts_gate_FF | 17.9 | last meaningful line -0.0 h ago (56680/56680 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hgi_v2__cle0015330-4189682 | kv3_hgi_v2 | hat_gate_after_FF | 5.7 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_io_cor-3913409 | kv3_io_cor | 5_2_route | 5.9 | last meaningful line 0.1 h ago (274/275 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v2-860280 | kv3_pv_v2 | postcts_gate_TT | 26.7 | last meaningful line 0.0 h ago (62/62 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-3123819 | ot_s81sl_leaf__t24 | 5_3_fillcell | 22.9 | last meaningful line 0.1 h ago (42/42 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t68-2261745 | ot_s81sl_leaf__t68 | 5_2_route | 11.8 | drt_violations best 4950 last 4950 rows 13 | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t22-2699946 | slice_station__t22 | generate_abstract | 6.6 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-442276-18803 | 442276 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | so_308157_ff_79563 | so_308157_ff_79563 | signoff | 0.1 |  | NO-DATA: empty log |  |
| epyc13 | so_308157_tt_79563 | so_308157_tt_79563 | signoff | 0.1 |  | NO-DATA: empty log |  |
| epyc2 | dpkit-col_h10_r0_p4__t1__pv07945c1e-3245025 | col_h10_r0_p4__t1 | pregrt_ff_hold | 3.3 | repair_TNS best 59430.3 last 59430.3 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-2412301 | col_h10_r1__t1 | 5_2_route | 25.5 | drt_violations best 160544 last 160544 rows 1 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvec003743-1622926 | col_h10_r2__t1 | 5_2_route | 7.5 | last meaningful line 0.2 h ago (1291/1292 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r2__t1__cl99efd374__pv9ae398c2-2272479 | col_h10_r2__t1 | 5_2_route | 7.3 | drt_violations best 66078 last 66078 rows 1 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv8d734760-49315 | col_h9_r0_p3__t1 | 4_2_tapbal_grt | 1.7 | last meaningful line 0.3 h ago (72/77 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvd2159f4a-520430 | col_h9_r0_p3__t1 | pregrt_ff_hold | 4.4 | repair_TNS best 119388 last 119388 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc2 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pv3544fb31-534707 | col_h9_r0_p4__t1 | pregrt_ff_hold | 4.4 | repair_TNS best 43234.2 last 43234.2 rows 1 | YOUNG: evidence 2.0 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r0_p5__t1__pvbca8d846-559741 | col_h9_r0_p5__t1 | pregrt_ff_hold | 4.4 | repair_TNS best 184584 last 184584 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc2 | dpkit-col_h9_r0_p5__t1__pvee6f8140-1207167 | col_h9_r0_p5__t1 | 4_2_tapbal_grt | 1.5 | last meaningful line 0.0 h ago (72/74 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r0_p6__t1__pv0012ba28-11421 | col_h9_r0_p6__t1 | tt_setup_repair | 1.7 | repair_TNS best 7283.2 last 7283.2 rows 187 | YOUNG: stage 0.4 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv047ea3b3-866011 | col_h9_r1__t1 | pregrt_ff_hold | 4.3 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: evidence 1.2 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11c696bc-392561 | col_h9_r1__t1 | pregrt_ff_hold | 4.5 | repair_TNS best 247487 last 247487 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-2427730 | col_h9_r1__t1 | 5_2_route | 13.7 | drt_violations best 37118 last 37118 rows 3 | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b-694455 | col_h9_r1__t1 | pregrt_ff_hold | 4.4 | repair_TNS best 233196 last 233196 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv637e5d47-733991 | col_h9_r1__t1 | tt_setup_repair | 1.6 | repair_TNS best 145843 last 145843 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadb6c679-417389 | col_h9_r1__t1 | pregrt_ff_hold | 4.5 | repair_TNS best 263529 last 263529 rows 1 | YOUNG: evidence 1.0 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__cl87f3ff59-2860547 | col_h9_r2__t1 | 5_2_route | 7.0 | last meaningful line 0.2 h ago (1287/1288 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-23327 | col_h9_r2__t1 | pregrt_ff_hold | 1.7 | repair_TNS best 118327 last 118327 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvf390b1f5-1633411 | col_h9_r2__t1 | 5_2_route | 7.5 | last meaningful line 0.2 h ago (1286/1287 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hg_v1p3__r838481cd7-873146 | kv3_hg_v1p3__r838481cd7 | 4_1_cts | 1.6 | last meaningful line 0.1 h ago (7067/7067 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hg_v1p6-892572 | kv3_hg_v1p6 | 4_1_cts | 1.6 | last meaningful line 0.1 h ago (8367/8367 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hgi_v7-998573 | kv3_hgi_v7 | 4_1_cts | 1.6 | last meaningful line 0.0 h ago (6645/6645 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pc_v1__cl4ea58a5c__r8afe1e027-3178137 | kv3_pc_v1 | 3_5_place_dp | 3.3 | last meaningful line 0.0 h ago (105/105 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v3n-671435 | kv3_pv_v3n | 4_1_cts | 4.4 | last meaningful line 0.0 h ago (9933/9934 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v6n-61764 | kv3_pv_v6n | 4_1_cts | 1.7 | last meaningful line 0.0 h ago (7925/7925 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v7e-3962801 | kv3_pv_v7e | 4_1_cts | 1.8 | last meaningful line 0.0 h ago (11086/11086 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc2 | dpkit-serdes__t1__clfe1f0815-460888 | serdes__t1 | tt_setup_measure_grt | 4.5 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t27-3146436 | slice_station__t27 | 5_2_route | 6.9 | drt_violations best 19619 last 19619 rows 1 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t43-3137237 | slice_station__t43 | 5_2_route | 6.9 | last meaningful line 0.2 h ago (291/292 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t49-3307646 | slice_station__t49 | 5_2_route | 6.9 | drt_violations best 17501 last 17501 rows 1 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc2 | otc-1404739-8979 | 1404739 | signoff | 2.2 | last meaningful line 2.1 h ago (2/2 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-1466872 | col_h10_r2__t1 | reg_fanout | 0.0 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-2071424 | col_h9_r0_p2__t1 | merged_gds_drc | 24.5 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-kv3_pv_v1e-675670 | kv3_pv_v1e | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (7377/7377 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t13-2494580 | serdes__t13 | 5_2_route | 13.3 | drt_violations best 155620 last 155620 rows 1 | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc7 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-3721067 | slw_hc3 | 5_2_route | 8.9 | drt_violations best 5325 last 5325 rows 2 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t2-2980200 | svc_hi_dsdv_svc_rs__t2 | 3_4_place_resized | 1.1 | last meaningful line 0.0 h ago (59/59 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv67036687-1265896 | col_h10_r0_p1__t1 | tt_setup_repair | 4.9 | repair_TNS best 18975 last 18975 rows 194 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | dpkit-col_h10_r0_p4__t1__pvc9270d09-1498225 | col_h10_r0_p4__t1 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (4106/4106 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p1__t1__pva2e3974f-614508 | col_h9_r0_p1__t1 | pregrt_ff_hold | 5.1 | repair_TNS best 14040.2 last 14040.2 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r0_p1__t1__pvf9acce4c-262771 | col_h9_r0_p1__t1 | 5_2_route | 22.6 | last meaningful line 0.1 h ago (1165/1165 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv622a6f97-250234 | col_h9_r0_p2__t1 | tt_setup_repair | 3.9 | repair_TNS best 118307 last 118307 rows 38 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv6882e5ea-3854995 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 2.4 | last meaningful line 0.5 h ago (72/81 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2222048 | col_h9_r0_p2__t1 | pregrt_ff_hold | 6.1 | repair_TNS best 13486.6 last 13486.6 rows 1 | YOUNG: evidence 1.8 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv2744f675-3848288 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 2.4 | last meaningful line 0.8 h ago (72/86 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv110cabb8-293311 | col_h9_r0_p3__t1 | pregrt_ff_hold | 3.9 | repair_TNS best 68102 last 68102 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv4cfde03b-2974658 | col_h9_r0_p3__t1 | reg_fanout | 0.0 |  | NO-DATA: empty log |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvf731e6ec-1181800 | col_h9_r0_p5__t1 | pregrt_ff_hold | 4.9 | repair_TNS best 55289.6 last 55289.6 rows 1 | YOUNG: evidence 1.2 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4593e8e5-201407 | col_h9_r1__t1 | pregrt_ff_hold | 5.3 | repair_TNS best 226068 last 226068 rows 1 | YOUNG: evidence 1.8 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4ef1b59c-1340825 | col_h9_r1__t1 | hold_gate | 3.5 | last meaningful line -0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv637e5d47-835135 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.7 | last meaningful line 0.0 h ago (71/77 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvac06e607-3388959 | col_h9_r1__t1 | tt_setup_repair | 2.7 | repair_TNS best 10032.6 last 10032.6 rows 64 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-1022488 | col_h9_r1__t1 | pregrt_ff_hold | 3.6 | repair_TNS best 81233.5 last 81233.5 rows 1 | YOUNG: evidence 1.2 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pv3b9ba75c-516771 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.9 | last meaningful line 0.3 h ago (71/92 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-710483 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.8 | last meaningful line 0.1 h ago (71/83 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-52288 | col_h9_r2__t1 | tt_setup_repair | 1.0 | repair_TNS best 2365.15 last 2365.15 rows 84 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvb3258867-372932 | col_h9_r2__t1 | 5_1_grt | 5.2 | last meaningful line 0.2 h ago (1279/2289 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_LP__t2-2873171 | dsdv_slice_lepw_mus_LP__t2 | postcts_gate_TT | 10.3 | last meaningful line 0.0 h ago (116/116 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi-2069734 | kv3_hgi | 5_2_route | 10.6 | drt_violations best 124237 last 124237 rows 3 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_kv_leaf__t5-1453127 | ot_s81sl_kv_leaf__t5 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (264/264 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t6-3704568 | ot_s81sl_leaf__t6 | 3_5_place_dp | 4.1 | last meaningful line 0.0 h ago (133/133 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t1__clb45db5be-1903491 | serdes__t1 | 4_1_cts | 0.4 | last meaningful line -0.0 h ago (12536/12536 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t28-1389829 | slice_station__t28 | pregrt_ff_hold | 0.6 | last meaningful line 0.0 h ago (70/70 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| epyc8 | dpkit-slice_station__t29__clc7772371-2934690 | slice_station__t29 | 2_1_floorplan | 0.0 | last meaningful line 0.0 h ago (103/103 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-1832427 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_3_place_gp | 1.9 | overflow best 0.641 last 0.641 rows 28 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t2-3629723 | svc_hi_dsdv_svc_rs__t2 | 3_5_place_dp | 2.5 | last meaningful line 0.0 h ago (107/107 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-1654668 | svc_hi_dsdv_svc_rs__t6_rs | 3_5_place_dp | 1.9 | last meaningful line 0.5 h ago (70/70 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | otc-2970019-18999 | 2970019 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv13474472-2753939 | col_h9_r0_p3__t1 | 4_2_tapbal_grt | 3.3 | last meaningful line 0.1 h ago (72/75 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv89bf360c-2277395 | col_h9_r0_p4__t1 | 4_2_tapbal_grt | 0.9 | last meaningful line 0.0 h ago (72/73 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p5__t1__pv35382794-3749611 | col_h9_r0_p5__t1 | tt_setup_repair | 2.5 | repair_TNS best 150368 last 150368 rows 22 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv70f04488-3979769 | col_h9_r1__t1 | pregrt_ff_hold | 5.3 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: evidence 2.0 h < 2.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv88891f20-851635 | col_h9_r1__t1 | pregrt_ff_hold | 4.6 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: evidence 1.4 h < 2.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__cl774acf45__pve3ab90e7-3534535 | col_h9_r2__t1 | 6_report | 10.4 | last meaningful line 0.0 h ago (126/126 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv6827937d-3351293 | col_h9_r2__t1 | tt_setup_measure_grt | 5.7 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv7c30fd4e-3665319 | col_h9_r2__t1 | 5_1_grt | 5.5 | last meaningful line 0.2 h ago (3361/3415 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_nh_mus_LP__t1-1778379 | dsdv_slice_lepe_nh_mus_LP__t1 | abstract_exact | 14.5 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_Ei-3063846 | kv3_hub_Ei | 5_1_grt | 5.9 | last meaningful line 0.5 h ago (1318/1980 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl4ea58a5c__r84d0332e1-3387745 | kv3_pc_v1 | 3_5_place_dp | 2.8 | last meaningful line 0.1 h ago (78/78 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r8d9b5d53e-1423816 | kv3_pc_v1 | 3_5_place_dp | 4.2 | last meaningful line 0.0 h ago (163/163 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r8e08b358d-3468761 | kv3_pc_v1 | 3_1_place_gp_skip_io | 0.2 | overflow best 0.716 last 0.716 rows 27 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v4e-3184690 | kv3_pv_v4e | tt_setup_repair | 2.9 | repair_TNS best 2825.14 last 2825.14 rows 104 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t55-1896440 | ot_s81sl_leaf__t55 | 5_2_route | 14.5 | drt_violations best 127358 last 127358 rows 3 | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t12-1091660 | serdes__t12 | 3_3_place_gp | 1.6 | overflow best 0.4064 last 0.4372 rows 96 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-serdes__t15__cla2127225-2234095 | serdes__t15 | 2_4_floorplan_pdn | 0.9 | last meaningful line 0.0 h ago (102/102 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-slice_station__t14-3509792 | slice_station__t14 | 5_2_route | 5.6 | last meaningful line 0.1 h ago (281/282 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-slice_station__t40__clc8fb2c8c-2226152 | slice_station__t40 | 5_2_route | 6.4 | last meaningful line 0.1 h ago (269/270 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | otc-3756985-28618 | 3756985 | - | 0.0 |  | NO-DATA: no log found |  |
| intel1 | dpkit-col_h10_r1__t1__cl95b37463__pvf724da2a-3834196 | col_h10_r1__t1 | tt_setup_repair | 3.3 | last meaningful line 0.0 h ago (85/85 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-1401407 | col_h9_r0_p1__t1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (182/182 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p5__t1__pv5c8f2166-2154120 | col_h9_r0_p5__t1 | tt_setup_repair | 4.9 | repair_TNS best 6634.8 last 6634.8 rows 409 | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49f0ba38-1570849 | col_h9_r1__t1 | pregrt_ff_hold | 5.0 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4bd36c74-1105872 | col_h9_r1__t1 | tt_setup_repair | 2.4 | repair_TNS best 30075 last 30075 rows 142 | YOUNG: stage 0.5 h < 1 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv58f6356d-1269818 | col_h9_r1__t1 | pregrt_ff_hold | 5.1 | repair_TNS best 263529 last 263529 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8ea75ee5-3772798 | col_h9_r1__t1 | tt_setup_repair | 3.4 | repair_TNS best 16645.8 last 16645.8 rows 36 | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9c5966b7-1236695 | col_h9_r1__t1 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (127/127 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pvafa6f454-3828315 | col_h9_r1__t1 | tt_setup_repair | 3.3 | repair_TNS best 24096.9 last 24096.9 rows 500 | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc25aad1b-1437434 | col_h9_r1__t1 | pregrt_ff_hold | 5.1 | repair_TNS best 247487 last 247487 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-246923 | col_h9_r1__t1 | pregrt_ff_hold | 6.0 | repair_TNS best 233196 last 233196 rows 1 | YOUNG: evidence 1.8 h < 2.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4-3940874 | col_h9_r2__t1 | pregrt_ff_hold | 3.3 | repair_TNS best 101264 last 101264 rows 1 | YOUNG: evidence 1.2 h < 2.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv06a1adf6-3691040 | col_h9_r2__t1 | pregrt_ff_hold | 3.4 | repair_TNS best 226737 last 226737 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv37074264-1879318 | col_h9_r2__t1 | pregrt_ff_hold | 5.0 | repair_TNS best 213821 last 213821 rows 1 | YOUNG: evidence 1.7 h < 2.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv40e9fb5a-3839941 | col_h9_r2__t1 | pregrt_ff_hold | 3.3 | repair_TNS best 62626.8 last 62626.8 rows 1 | YOUNG: evidence 1.6 h < 2.5 h |  |
| intel1 | dpkit-dsdv_slice_lepw_mu_LP__t2-3560904 | dsdv_slice_lepw_mu_LP__t2 | 5_1_grt | 6.1 | repair_Remaining best 93364 last 93364 rows 213 | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel1 | dpkit-kv3_hub_Wi-2961196 | kv3_hub_Wi | 3_4_place_resized | 5.5 | last meaningful line 0.0 h ago (52/52 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-kv3_pc_v1__cl4ea58a5c__r877307f5d-153879 | kv3_pc_v1 | 3_5_place_dp | 3.0 | last meaningful line 0.3 h ago (67/67 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | dpkit-kv3_pc_v1__cl4ea58a5c__r884969661-3531835 | kv3_pc_v1 | 3_5_place_dp | 3.5 | last meaningful line 1.0 h ago (67/67 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v6ne-2905601 | kv3_pv_v6ne | postcts_gate_FF | 17.8 | last meaningful line 0.0 h ago (53/53 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-4039536 | ot_s81sl_leaf__t24 | abstract_exact | 23.6 | last meaningful line 1.4 h ago (9/9 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-4036357 | sle_hc2 | postcts_gate_FF | 8.9 | last meaningful line 0.0 h ago (771/771 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t21-3753629 | slice_station__t21 | 5_3_fillcell | 3.4 | last meaningful line 0.0 h ago (24/24 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t44-1566110 | slice_station__t44 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (97/97 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3228909 | slw_fe_v1 | 5_2_route | 34.7 | last meaningful line 0.2 h ago (291/292 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel1 | dpkit-svc_hi_dsdv_svc_rs__t2-1226049 | svc_hi_dsdv_svc_rs__t2 | 2_1_floorplan | 0.2 | last meaningful line 0.0 h ago (100/100 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-svc_hi_dsdv_svc_rs__t3-1184006 | svc_hi_dsdv_svc_rs__t3 | 1_2_yosys | 0.2 | last meaningful line 0.0 h ago (392/392 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-1543812 | svc_hi_dsdv_svc_rs__t3_rs | synth_odb_v | 0.2 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-svc_lo_dsdv_svc_rs__t3-912764 | svc_lo_dsdv_svc_rs__t3 | 1_2_yosys | 0.3 | last meaningful line 0.0 h ago (410/410 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-svc_lo_dsdv_svc_rs__t6-907765 | svc_lo_dsdv_svc_rs__t6 | 1_2_yosys | 0.3 | last meaningful line 0.0 h ago (447/447 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pve28d14fa-674836 | col_h10_r1__t1 | 3_5_place_dp | 0.5 | repair_Violations best 664361 last 664361 rows 5 | YOUNG: stage 0.0 h < 1 h |  |
| intel2 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pvcb7f0079-4078992 | col_h9_r0_p3__t1 | 3_3_place_gp | 0.9 | overflow best 0.2429 last 0.2429 rows 38 | YOUNG: stage 0.3 h < 1 h |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pv8995e794-667596 | col_h9_r0_p5__t1 | 3_1_place_gp_skip_io | 0.5 | overflow best 0.2958 last 0.2958 rows 35 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49636389-1335907 | col_h9_r1__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (101/101 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-2707875 | col_h9_r1__t1 | tt_setup_repair | 1.9 | repair_TNS best 162290 last 162290 rows 85 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-2708382 | col_h9_r2__t1 | pregrt_ff_hold | 1.9 | repair_TNS best 7441.61 last 7441.61 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| intel2 | dpkit-col_h9_r2__t1__clce45cab5__pv1aac64f0-19886 | col_h9_r2__t1 | 5_2_route | 6.9 | last meaningful line 0.0 h ago (1155/1155 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r2__t1__clce45cab5__pvd60e699f-4182615 | col_h9_r2__t1 | postcts_gate_FF | 7.0 | last meaningful line 0.0 h ago (24/24 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r2__t1__clce45cab5__pve0486b40-2826 | col_h9_r2__t1 | 5_2_route | 6.9 | last meaningful line 0.2 h ago (1286/1287 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1__r88f4bfb40-4084287 | kv3_hg_v1__r88f4bfb40 | 3_3_place_gp | 0.9 | overflow best 0.1973 last 0.2482 rows 37 | YOUNG: stage 0.3 h < 1 h |  |
| intel2 | dpkit-kv3_hgi_v8-3101758 | kv3_hgi_v8 | 5_1_grt | 21.4 | last meaningful line 2.0 h ago (318/1327 lines) | YOUNG: evidence 2.4 h < 6 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t4-4080296 | svc_hi_dsdv_svc_rs__t4 | 3_3_place_gp | 0.9 | overflow best 0.4709 last 0.4709 rows 34 | YOUNG: stage 0.4 h < 1 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t5-4079504 | svc_hi_dsdv_svc_rs__t5 | 3_3_place_gp | 0.9 | overflow best 0.432 last 0.432 rows 36 | YOUNG: stage 0.5 h < 1 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-4088185 | svc_hi_dsdv_svc_rs__t6 | 3_1_place_gp_skip_io | 0.9 | overflow best 0.9349 last 0.9349 rows 20 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-327959 | col_h9_r1__t1 | 5_2_route | 29.1 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc2 | dpkit-col_h9_r2__t1__cl774acf45__pvea45273b-686590 | col_h9_r2__t1 | pregrt_ff_hold | 4.4 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pvb2cd22a7-2279455 | col_h9_r2__t1 | 5_2_route | 7.3 |  | KEEP: col_h9_r2__t1__clb8d86cd5__pvb2cd22a7	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv2f87774f-960170 | col_h9_r2__t1 | pregrt_ff_hold | 4.2 |  | KEEP: col_h9_r2__t1__clce45cab5__pv2f87774f	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-4188146 | col_h10_r2__t1 | 5_2_route | 7.0 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv86f5e3b9-315955 | col_h10_r1__t1 | 5_1_grt | 16.3 | last meaningful line 2.0 h ago (2359/3524 lines) | PROGRESS: log still growing |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pvf724da2a-2006177 | col_h10_r1__t1 | 4_1_cts | 0.6 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv775e5cef-228911 | col_h9_r0_p4__t1 | pregrt_ff_hold | 5.3 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2700257 | col_h9_r1__t1 | 5_1_grt | 49.2 | repair_TNS best 16759.5 last 16759.5 rows 93 | before-window best 18265.2, window best 16759.5 | PROGRESS: repair_TNS improved 8.2 % in window |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bab1162-1700419 | col_h9_r1__t1 | 4_1_cts | 0.8 | repair_Violations best 0 last 0 rows 13 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-4096960 | col_h9_r1__t1 | 5_2_route | 16.5 | drt_violations best 9904 last 9904 rows 11 | before-window best 189239, window best 9904 | PROGRESS: drt_violations improved 94.8 % in window |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-2123486 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.5 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvfef7c177-261825 | col_h9_r2__t1 | 5_1_grt | 5.3 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc10 | dpkit-serdes__t15__cla3d02796-1200350 | serdes__t15 | 5_1_grt | 15.7 | repair_TNS best 0.898 last 0.898 rows 4 | before-window best 53.311, window best 0.898 | PROGRESS: repair_TNS improved 98.3 % in window |  |
| epyc13 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pvec137455-818837 | col_h9_r0_p4__t1 | pregrt_ff_hold | 5.1 | repair_Violations best 0 last 0 rows 22 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9a5bd576-3626116 | col_h9_r1__t1 | 3_5_place_dp | 0.6 | repair_Violations best 0 last 0 rows 22 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pve0bffaf8-3684663 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.6 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t2-1474718 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 26.2 | last meaningful line 3.3 h ago (1407/1407 lines) | PROGRESS: log still growing |  |
| epyc13 | dpkit-ot_s81sl_leaf__t24__cl2456157b-2978985 | ot_s81sl_leaf__t24 | 5_2_route | 22.9 | drt_violations best 480 last 2956 rows 42 | before-window best 523, window best 480 | PROGRESS: drt_violations improved 8.2 % in window |  |
| epyc13 | dpkit-serdes__t1__clfe1f0815-41240 | serdes__t1 | 4_1_cts | 7.9 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-410332 | slw_st_a_v1 | 5_2_route | 22.1 | drt_violations best 3 last 3 rows 51 | before-window best 44, window best 3 | PROGRESS: drt_violations improved 93.2 % in window |  |
| epyc2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvcd889288-315699 | col_h10_r2__t1 | pregrt_ff_hold | 4.5 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv7a260fc0-944462 | col_h9_r2__t1 | pregrt_ff_hold | 4.3 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc2 | dpkit-kv3_hgi_v3-1528628 | kv3_hgi_v3 | 5_2_route | 18.2 | drt_violations best 170537 last 170537 rows 2 | before-window best 328017, window best 170537 | PROGRESS: drt_violations improved 48.0 % in window |  |
| epyc2 | dpkit-kv3_sys_c-936385 | kv3_sys_c | 5_2_route | 12.9 | drt_violations best 9 last 9 rows 26 | before-window best 69438, window best 9 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pva4376595-3414344 | col_h9_r0_p2__t1 | 5_2_route | 23.2 | drt_violations best 225 last 225 rows 14 | before-window best 164122, window best 225 | PROGRESS: drt_violations improved 99.9 % in window |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-220561 | col_h9_r0_p2__t1 | 5_2_route | 22.3 | drt_violations best 21777 last 21777 rows 2 | before-window best 124294, window best 21777 | PROGRESS: drt_violations improved 82.5 % in window |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvb2dac3cf-724507 | col_h9_r1__t1 | 3_5_place_dp | 0.5 | repair_Violations best 0 last 0 rows 22 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-kv3_sys_c-97107 | kv3_sys_c | 5_2_route | 22.4 | drt_violations best 3 last 3 rows 51 | before-window best 2668, window best 3 | PROGRESS: drt_violations improved 99.9 % in window |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl911743eb-1770141 | col_h10_r0_p1__t1 | 4_2_tapbal_grt | 6.3 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h10_r0_p4__t1__pv5b623e07-271904 | col_h10_r0_p4__t1 | pregrt_ff_hold | 5.3 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv6a7ae122-1002037 | col_h10_r1__t1 | 4_1_cts | 0.7 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvc93af856-961007 | col_h9_r0_p5__t1 | pregrt_ff_hold | 5.0 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pvee46d7b8-1192153 | col_h9_r1__t1 | 4_1_cts | 0.6 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r2__t1__cl774acf45__pvf8d9f9e5-1329830 | col_h9_r2__t1 | 5_1_grt | 4.9 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc8 | dpkit-col_h9_r2__t1__clb8d86cd5__pv6a2b031b-3905112 | col_h9_r2__t1 | 5_1_grt | 5.5 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv4937edd4-2380261 | col_h9_r2__t1 | tt_setup_repair_grt | 6.1 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvd2454d1a-1083820 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.6 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-ot_s81sl_leaf__t30-1303136 | ot_s81sl_leaf__t30 | 4_1_cts | 0.6 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-serdes__t2-3571862 | serdes__t2 | 5_1_grt | 2.6 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pv697f40c9-3678335 | col_h9_r0_p1__t1 | 4_2_tapbal_grt | 2.6 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2475521 | col_h9_r0_p2__t1 | 5_2_route | 42.1 | drt_violations best 19229 last 19229 rows 10 | before-window best 48031, window best 19229 | PROGRESS: drt_violations improved 60.0 % in window |  |
| epyc9 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf0595d0f-3258688 | col_h9_r2__t1 | 4_1_cts | 0.3 | repair_Violations best 0 last 0 rows 6 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv14626557-2424244 | col_h9_r2__t1 | tt_setup_repair_grt | 6.3 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-ot_s81sl_leaf__t11-3275341 | ot_s81sl_leaf__t11 | 5_2_route | 13.6 | drt_violations best 7952 last 7952 rows 13 | before-window best 191206, window best 7952 | PROGRESS: drt_violations improved 95.8 % in window |  |
| intel1 | dpkit-cbf_q01_s2-2685215 | cbf_q01_s2 | 5_2_route | 25.0 | drt_violations best 1 last 1 rows 48 | before-window best 3, window best 1 | PROGRESS: drt_violations improved 66.7 % in window |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pve183b536-967542 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 4.5 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-4131195 | sle_st_a_v2 | 5_2_route | 21.7 | drt_violations best 4704 last 4704 rows 14 | before-window best 12459, window best 4704 | PROGRESS: drt_violations improved 62.2 % in window |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv6c1e320a-909328 | col_h9_r1__t1 | 4_1_cts | 0.4 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-809572 | col_h9_r1__t1 | 4_1_cts | 0.4 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-kv3_pv_v7-1642431 | kv3_pv_v7 | 5_2_route | 25.9 | drt_violations best 593441 last 593441 rows 1 | before-window best 593441, window best 593441 | PROGRESS: drt_violations: active iteration at 424158 < best completed total 593441 (in-ite |  |
| intel2 | dpkit-serdes__t12-1999825 | serdes__t12 | 5_2_route | 36.2 | drt_violations best 4307 last 17043 rows 18 | before-window best 5033, window best 4307 | PROGRESS: drt_violations improved 14.4 % in window |  |
