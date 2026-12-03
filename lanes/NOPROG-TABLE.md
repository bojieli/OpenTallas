# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-03 04:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 20, 'UNSIGNABLE': 1, 'GRT-LABEL': 11, 'YOUNG': 201, 'NO-DATA': 7, 'KEEP': 6, 'PROGRESS': 43}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2cabd9a9-93697 | col_h9_r1__t1 | pregrt_ff_hold | 5.2 | repair_TNS best 179482 last 179482 rows 1 | before-window best 179482, window best 179482 | NO-PROGRESS: repair_TNS best 179482 vs 179482 before window: < 2 % in 2 h | REPORTED (cancel next pass) |
| epyc2 | dpkit-serdes__t14-1208863 | serdes__t14 | 5_2_route | 42.7 | drt_violations best 1377 last 2260 rows 30 | before-window best 1377, window best 2260 | NO-PROGRESS: drt_violations best 2260 vs 1377 before window: < 2 % in 6 h | REPORTED (cancel next pass) |
| epyc7 | drdfull_u1_kv_c0d7_drt | drdfull_u1_kv_c0d7_drt | drt | 32.1 | last meaningful line 20.0 h ago (1421/1421 lines) | NO-PROGRESS: no new non-iteration log line for 20.0 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-138317 | col_h10_r0_p1__t1 | 5_1_grt | 45.5 | grt rounds 8 overflow 15:8129 -> 20:7563 -> 25:7290 -> 30:4352 -> 35:4047 -> 40:4454 | UNSIGNABLE: GRT overflow flat: overflow 4047 at iteration 35 -> 4454 at iteration 40: flat f | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc8 | dpkit-col_h10_r0_p4__t1__pv5b623e07-271904 | col_h10_r0_p4__t1 | pregrt_ff_hold | 4.8 | repair_TNS best 106183 last 106183 rows 1 | before-window best 106183, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 41.8 | drt_violations best 5 last 5 rows 42 | before-window best 5, window best 5 | NO-PROGRESS: drt_violations best 5 vs 5 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-COLROUTE-HOPS decid |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv7466df46-3734712 | col_h9_r1__t1 | pregrt_ff_hold | 5.1 | repair_TNS best 185946 last 185946 rows 1 | before-window best 185946, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t1-1545837 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 8.7 | last meaningful line 6.3 h ago (85/85 lines) | NO-PROGRESS: no new non-iteration log line for 6.3 h | REPORTED (cancel next pass) |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4-217515 | svc_hi_dsdv_svc_rs__t4 | 3_5_place_dp | 11.0 | last meaningful line 9.5 h ago (70/70 lines) | NO-PROGRESS: no new non-iteration log line for 9.5 h | REPORT-ONLY: lane-own kit (S10-SVC decides; never  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4-3423524 | svc_hi_dsdv_svc_rs__t4 | 3_5_place_dp | 11.4 | last meaningful line 9.8 h ago (69/69 lines) | NO-PROGRESS: no new non-iteration log line for 9.8 h | REPORT-ONLY: lane-own kit (S10-SVC decides; never  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t5-1192050 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 10.5 | last meaningful line 9.0 h ago (70/70 lines) | NO-PROGRESS: no new non-iteration log line for 9.0 h | REPORT-ONLY: lane-own kit (S10-SVC decides; never  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv87d52780-3253576 | col_h9_r1__t1 | pregrt_ff_hold | 5.3 | repair_TNS best 102895 last 102895 rows 1 | before-window best 102895, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 32.2 | last meaningful line 7.6 h ago (1516/1516 lines) | NO-PROGRESS: no new non-iteration log line for 7.6 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel1 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvcf44b14c-635841 | col_h9_r2__t1 | pregrt_ff_hold | 4.7 | repair_TNS best 161870 last 161870 rows 1 | before-window best 161870, window best 161870 | NO-PROGRESS: repair_TNS best 161870 vs 161870 before window: < 2 % in 2 h | REPORTED (cancel next pass) |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | STATUS | 50.5 | last meaningful line 23.4 h ago (9/9 lines) | NO-PROGRESS: no new non-iteration log line for 23.4 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel2 | dpkit-serdes__t15__cla3d02796-1974965 | serdes__t15 | 5_1_grt | 35.7 | last meaningful line 9.5 h ago (288/1342 lines) | NO-PROGRESS: no new non-iteration log line for 9.5 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 35.7 | last meaningful line 30.7 h ago (281/1360 lines) | NO-PROGRESS: no new non-iteration log line for 30.7 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t3-2029422 | serdes__t3 | 5_1_grt | 35.7 | last meaningful line 20.6 h ago (287/1367 lines) | NO-PROGRESS: no new non-iteration log line for 20.6 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 35.6 | last meaningful line 30.0 h ago (282/1345 lines) | NO-PROGRESS: no new non-iteration log line for 30.0 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-3121679 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 38.7 | last meaningful line 20.3 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.3 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-3797706 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 38.6 | last meaningful line 20.3 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.3 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-kv3_pv_v5ne-2045778 | kv3_pv_v5ne | 5_1_grt | 14.6 | grt rounds 2 overflow 5:63495 -> 10:43361 | GRT-LABEL: DESIGN-FAIL: overflow 43361 at round 10 > 1000 |  |
| epyc13 | dpkit-kv3_hgi_v2__cle0015330-4189682 | kv3_hgi_v2 | 5_1_grt | 5.2 | grt rounds 2 overflow 5:17494 -> 10:16537 | GRT-LABEL: DESIGN-FAIL: overflow 16537 at round 10 > 1000 |  |
| epyc13 | dpkit-kv3_pv_v2-860280 | kv3_pv_v2 | 5_1_grt | 26.2 | grt rounds 2 overflow 5:14064 -> 10:11756 | GRT-LABEL: DESIGN-FAIL: overflow 11756 at round 10 > 1000 |  |
| epyc13 | dpkit-kv3_pv_v5n-517696 | kv3_pv_v5n | 5_1_grt | 21.5 | grt rounds 2 overflow 5:73582 -> 10:59929 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc2 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-2310915 | col_h9_r0_p3__t1 | 5_1_grt | 13.3 | grt rounds 4 overflow 5:109062 -> 10:8010 -> 15:6250 -> 20:5918 | GRT-LABEL: DESIGN-FAIL: overflow 8010 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hgi_v1__cl141fc26e-669045 | kv3_hgi_v1 | 5_1_grt | 3.9 | grt rounds 2 overflow 5:90144 -> 10:76888 | GRT-LABEL: DESIGN-FAIL: overflow 76888 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hgi_v6-475768 | kv3_hgi_v6 | 5_1_grt | 12.6 | grt rounds 2 overflow 5:44863 -> 10:35774 | GRT-LABEL: DESIGN-FAIL: overflow 35774 at round 10 > 1000 |  |
| epyc2 | dpkit-serdes__t13-1541515 | serdes__t13 | 5_1_grt | 42.3 | grt rounds 9 overflow 20:8070 -> 25:6642 -> 30:3444 -> 35:2699 -> 40:2867 -> 45:2466 | GRT-LABEL: DESIGN-FAIL: overflow 13274 at round 10 > 1000 |  |
| epyc7 | dpkit-kv3_pv_v1-325025 | kv3_pv_v1 | 5_1_grt | 21.7 | grt rounds 2 overflow 5:38083 -> 10:38036 | GRT-LABEL: DESIGN-FAIL: overflow 38036 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg-813878 | kv3_hg | 5_1_grt | 20.0 | grt rounds 2 overflow 5:53021 -> 10:42659 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| intel1 | dpkit-kv3_pv_v4ne-3138367 | kv3_pv_v4ne | 5_1_grt | 18.3 | grt rounds 2 overflow 5:56353 -> 10:34684 | GRT-LABEL: DESIGN-FAIL: overflow 34684 at round 10 > 1000 |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pve28d14fa-2421791 | col_h10_r1__t1 | pregrt_ff_hold | 6.3 | repair_TNS best 131017 last 131017 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pvf724da2a-2006177 | col_h10_r1__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (136/136 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r2__t1__cl99efd374__pv7a8a5452-3977076 | col_h10_r2__t1 | pregrt_ff_hold | 1.8 | repair_TNS best 134020 last 134020 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-428657 | col_h9_r0_p1__t1 | pregrt_ff_hold | 4.6 | repair_TNS best 120562 last 120562 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-215154 | col_h9_r0_p2__t1 | pregrt_ff_hold | 4.8 | repair_TNS best 5666.71 last 5666.71 rows 1 | YOUNG: evidence 1.4 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvc11684b5-2943905 | col_h9_r0_p3__t1 | tt_setup_repair | 2.6 | repair_TNS best 20162.8 last 20162.8 rows 152 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-2877654 | col_h9_r0_p4__t1 | tt_setup_repair | 2.7 | repair_TNS best 32017.1 last 32017.1 rows 213 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pv8995e794-1982231 | col_h9_r0_p5__t1 | tt_setup_repair | 3.4 | repair_Violations best 28 last 45 rows 17 | YOUNG: stage 1.0 h < 1 h |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvb22875c0-2014260 | col_h9_r0_p5__t1 | pregrt_ff_hold | 3.4 | repair_TNS best 151394 last 151394 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvf71da13a-276014 | col_h9_r0_p5__t1 | pregrt_ff_hold | 4.8 | repair_TNS best 170803 last 170803 rows 1 | YOUNG: evidence 1.6 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pv0012ba28-1139652 | col_h9_r0_p6__t1 | hat_gate_before_FF | 7.1 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2f96c04f-3472259 | col_h9_r1__t1 | pregrt_ff_hold | 2.2 | repair_TNS best 88159 last 88159 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pva2370bfd-3978831 | col_h9_r1__t1 | tt_setup_repair | 1.8 | repair_TNS best 8575.72 last 8575.72 rows 285 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-259888 | col_h9_r1__t1 | pregrt_ff_hold | 4.8 | repair_TNS best 233196 last 233196 rows 1 | YOUNG: evidence 1.8 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-1695042 | col_h9_r1__t1 | 3_3_place_gp | 0.3 | overflow best 0.3764 last 0.3764 rows 30 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-col_h9_r2__t1__cl774acf45__pv11b6518d-2845010 | col_h9_r2__t1 | pregrt_ff_hold | 2.7 | repair_TNS best 113221 last 113221 rows 1 | YOUNG: evidence 1.2 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-2123486 | col_h9_r2__t1 | postplace_setup | 0.0 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf0595d0f-805643 | col_h9_r2__t1 | tt_setup_repair | 1.0 | repair_TNS best 6029.62 last 6029.62 rows 197 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf1445dce-705704 | col_h9_r2__t1 | tt_setup_repair | 1.0 | repair_TNS best 9445.03 last 9445.03 rows 278 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf1445dce-781830 | col_h9_r2__t1 | tt_setup_repair | 1.0 | repair_TNS best 13809.4 last 13809.4 rows 225 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvfef7c177-261825 | col_h9_r2__t1 | 5_1_grt | 4.8 | last meaningful line 0.1 h ago (3479/3504 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv22267ca0-3344736 | col_h9_r2__t1 | pregrt_ff_hold | 2.3 | repair_TNS best 177514 last 177514 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv2833ee2b-1157907 | col_h9_r2__t1 | tt_setup_repair | 0.7 | last meaningful line 0.0 h ago (226/226 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv31e47bd5-735550 | col_h9_r2__t1 | tt_setup_repair | 1.0 | repair_TNS best 9653.65 last 9653.65 rows 249 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv9a22736e-304921 | col_h9_r2__t1 | 5_1_grt | 4.7 | last meaningful line 0.2 h ago (1279/2291 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pva8c07948-2032637 | col_h9_r2__t1 | 2_1_floorplan | 0.1 | repair_Viol best 2770 last 2770 rows 266 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pvb11188eb-2893838 | col_h9_r2__t1 | 5_1_grt | 6.0 | last meaningful line 0.2 h ago (2318/3349 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepe_mu_LP__t2-2895204 | dsdv_slice_lepe_mu_LP__t2 | 5_1_grt | 6.0 | repair_TNS best 3677.55 last 3677.55 rows 2 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hg_v1p3__r81da466fe-585628 | kv3_hg_v1p3__r81da466fe | 5_1_grt | 4.5 | last meaningful line 0.3 h ago (318/1322 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc__cl5a95b461__r85c02c25c-1605944 | kv3_pc | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (71/71 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r817e6c402-3614102 | kv3_pc_v1 | 3_5_place_dp | 2.0 | last meaningful line 0.3 h ago (66/66 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v12e-1729927 | kv3_pv_v12e | 2_1_floorplan | 0.3 | last meaningful line 0.1 h ago (254/254 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v4-1189914 | kv3_pv_v4 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (8257/8257 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v8e-2011357 | kv3_pv_v8e | tt_setup_repair_grt | 14.7 | repair_Violations best 46 last 60 rows 91 | YOUNG: evidence 6.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t32-3005439 | ot_s81sl_leaf__t32 | 3_3_place_gp | 2.6 | overflow best 0.2996 last 0.4848 rows 722 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t25-3414621 | slice_station__t25 | tt_setup_repair_grt | 2.2 | last meaningful line 0.0 h ago (49/49 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t38-1213267 | slice_station__t38 | generate_abstract | 7.1 | last meaningful line 0.0 h ago (49/49 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t50__cl39451317-1698191 | slice_station__t50 | 5_2_route | 6.8 | drt_violations best 18140 last 18140 rows 1 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t4-1828110 | svc_lo_dsdv_svc_rs__t4 | 1_2_yosys | 0.2 | last meaningful line 0.0 h ago (431/431 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-2140943-29614 | 2140943 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | ap-ageom-kw-svc-hi-dsdv-svc-rs--t4-att-dump-3778493 | svc-hi-dsdv-svc-rs--t4-att-dump | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-3257054 | col_h10_r0_p1__t1 | 2_1_floorplan | 0.2 | repair_Viol best 3306 last 3306 rows 1012 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-547734 | col_h10_r0_p4__t1 | 5_1_grt | 4.8 | last meaningful line 0.0 h ago (1175/1175 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r1__t1__cl95b37463__pva3a8bfd1-3364332 | col_h10_r1__t1 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (138/138 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-924979 | col_h10_r1__t1 | pregrt_ff_hold | 4.6 | repair_TNS best 92066.4 last 92066.4 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3390276 | col_h10_r2__t1 | merged_gds_drc | 50.3 |  | NO-DATA: empty log |  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-549994 | col_h10_r2__t1 | 5_1_grt | 4.8 | last meaningful line 0.2 h ago (2317/3406 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r2__t1__cl99efd374__pv7a8a5452-82252 | col_h10_r2__t1 | tt_setup_repair_grt | 5.2 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pva2e3974f-1976070 | col_h9_r0_p1__t1 | 5_1_grt | 22.9 | last meaningful line 2.8 h ago (1289/2333 lines) | YOUNG: evidence 3.2 h < 6 h |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pvb49c16c8-553621 | col_h9_r0_p1__t1 | pregrt_ff_hold | 4.8 | repair_TNS best 287452 last 287452 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2864163 | col_h9_r0_p2__t1 | 5_2_route | 22.5 | last meaningful line 0.0 h ago (1153/1153 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv1489a898-647573 | col_h9_r0_p3__t1 | pregrt_ff_hold | 4.8 | repair_TNS best 18391.4 last 18391.4 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv625eef47-706766 | col_h9_r0_p3__t1 | pregrt_ff_hold | 4.7 | repair_TNS best 88275.5 last 88275.5 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| epyc13 | dpkit-col_h9_r0_p5__t1__pvc1b82625-647303 | col_h9_r0_p5__t1 | pregrt_ff_hold | 4.8 | repair_TNS best 242536 last 242536 rows 1 | YOUNG: stage 1.0 h < 1 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11dcdcd2-3061387 | col_h9_r1__t1 | 3_3_place_gp | 0.3 | overflow best 0.4306 last 0.4306 rows 23 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9a5bd576-3626116 | col_h9_r1__t1 | 2_1_floorplan | 0.1 | repair_Viol best 3589 last 3589 rows 811 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pva2370bfd-3708754 | col_h9_r1__t1 | tt_setup_repair | 2.3 | last meaningful line 0.0 h ago (743/743 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pvbb600efe-3500734 | col_h9_r1__t1 | 2_1_floorplan | 0.1 | repair_Viol best 3589 last 3589 rows 1338 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvf079625b-1107180 | col_h9_r2__t1 | postcts_gate_FF | 6.9 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pv4754d912-3508284 | col_h9_r2__t1 | 2_2_floorplan_macro | 0.1 | last meaningful line -0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pv9cc104a8-230055 | col_h9_r2__t1 | 5_2_route | 9.5 | last meaningful line 0.1 h ago (1283/1284 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pvb6ec679e-2373318 | col_h9_r2__t1 | postcts_gate_TT | 6.3 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pvb7e88dd2-4077328 | col_h9_r2__t1 | 5_1_grt | 5.3 | last meaningful line -0.0 h ago (1150/1150 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-3765839 | col_h9_r2__t1 | 5_1_grt | 5.5 | last meaningful line 0.0 h ago (1165/1165 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pve0bffaf8-3684663 | col_h9_r2__t1 | 4_1_cts | 0.1 | last meaningful line -0.0 h ago (131/131 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-coll_core-2391529 | coll_core | postcts_gate_FF | 17.4 | last meaningful line 0.0 h ago (2697/2697 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-kv3_io_cor-3913409 | kv3_io_cor | 5_2_route | 5.4 | last meaningful line 0.0 h ago (143/143 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t68-2261745 | ot_s81sl_leaf__t68 | 5_2_route | 11.3 | drt_violations best 5163 last 5163 rows 12 | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc13 | dpkit-serdes__t1__clfe1f0815-41240 | serdes__t1 | 4_1_cts | 7.4 | repair_Violations best 8 last 8 rows 14 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-slice_station__t22-2699946 | slice_station__t22 | 5_3_fillcell | 6.1 | last meaningful line 0.1 h ago (44/44 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3710472-18655 | 3710472 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-3788838-27442 | 3788838 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc2 | dpkit-col_h10_r0_p4__t1__pv07945c1e-3245025 | col_h10_r0_p4__t1 | pregrt_ff_hold | 2.8 | repair_TNS best 59430.3 last 59430.3 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-2412301 | col_h10_r1__t1 | 5_2_route | 25.0 | drt_violations best 160544 last 160544 rows 1 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvcd889288-315699 | col_h10_r2__t1 | pregrt_ff_hold | 4.0 | repair_TNS best 21888.1 last 21888.1 rows 1 | YOUNG: evidence 2.2 h < 2.5 h |  |
| epyc2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvec003743-1622926 | col_h10_r2__t1 | 5_2_route | 7.0 | last meaningful line 0.1 h ago (1287/1288 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r2__t1__cl99efd374__pv9ae398c2-2272479 | col_h10_r2__t1 | 5_2_route | 6.8 | last meaningful line 0.2 h ago (1292/1293 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv8d734760-49315 | col_h9_r0_p3__t1 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (6569/6569 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvd2159f4a-520430 | col_h9_r0_p3__t1 | pregrt_ff_hold | 3.9 | repair_TNS best 119388 last 119388 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc2 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pv3544fb31-534707 | col_h9_r0_p4__t1 | pregrt_ff_hold | 3.9 | repair_TNS best 43234.2 last 43234.2 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r0_p5__t1__pvbca8d846-559741 | col_h9_r0_p5__t1 | pregrt_ff_hold | 3.9 | last meaningful line 0.0 h ago (85/85 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r0_p5__t1__pvee6f8140-1207167 | col_h9_r0_p5__t1 | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (6854/6854 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv047ea3b3-866011 | col_h9_r1__t1 | pregrt_ff_hold | 3.8 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11c696bc-392561 | col_h9_r1__t1 | pregrt_ff_hold | 4.0 | repair_TNS best 247487 last 247487 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-2427730 | col_h9_r1__t1 | 5_2_route | 13.2 | drt_violations best 51764 last 51764 rows 2 | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b-694455 | col_h9_r1__t1 | pregrt_ff_hold | 3.9 | repair_TNS best 233196 last 233196 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv637e5d47-733991 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.1 | last meaningful line 0.3 h ago (71/95 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadb6c679-417389 | col_h9_r1__t1 | pregrt_ff_hold | 4.0 | repair_TNS best 263529 last 263529 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__cl87f3ff59-2860547 | col_h9_r2__t1 | 5_2_route | 6.5 | last meaningful line 0.2 h ago (1281/1282 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv7a260fc0-944462 | col_h9_r2__t1 | pregrt_ff_hold | 3.8 | repair_TNS best 19853.2 last 19853.2 rows 1 | YOUNG: evidence 2.2 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv7b8853b5-413426 | col_h9_r2__t1 | pregrt_ff_hold | 4.0 | repair_TNS best 161055 last 161055 rows 1 | YOUNG: evidence 2.0 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv9e92407b-951937 | col_h9_r2__t1 | pregrt_ff_hold | 3.8 | repair_TNS best 162002 last 162002 rows 1 | YOUNG: evidence 1.9 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-23327 | col_h9_r2__t1 | tt_setup_repair | 1.2 | repair_TNS best 14986 last 14986 rows 259 | YOUNG: stage 0.4 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvf390b1f5-1633411 | col_h9_r2__t1 | 5_2_route | 7.0 | last meaningful line 0.2 h ago (1280/1281 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hg_v1p3__r838481cd7-873146 | kv3_hg_v1p3__r838481cd7 | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (6987/6987 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hg_v1p6-892572 | kv3_hg_v1p6 | 4_1_cts | 1.1 | last meaningful line 0.1 h ago (8283/8283 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hgi_v7-998573 | kv3_hgi_v7 | 4_1_cts | 1.1 | last meaningful line 0.1 h ago (6574/6574 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pc_v1__cl4ea58a5c__r8afe1e027-3178137 | kv3_pc_v1 | 3_5_place_dp | 2.8 | last meaningful line 1.0 h ago (66/66 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v3n-671435 | kv3_pv_v3n | 4_1_cts | 3.9 | last meaningful line 0.1 h ago (9637/9637 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v6n-61764 | kv3_pv_v6n | 4_1_cts | 1.2 | repair_Viol best 3240 last 3240 rows 906 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v7e-3962801 | kv3_pv_v7e | 4_1_cts | 1.3 | last meaningful line 0.0 h ago (10705/10705 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc2 | dpkit-serdes__t16-3265053 | serdes__t16 | 5_1_grt | 2.8 | last meaningful line 0.2 h ago (282/1289 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc2 | dpkit-serdes__t1__clfe1f0815-460888 | serdes__t1 | tt_setup_repair_grt | 4.0 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t27-3146436 | slice_station__t27 | 5_2_route | 6.4 | drt_violations best 19619 last 19619 rows 1 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t43-3137237 | slice_station__t43 | 5_2_route | 6.4 | last meaningful line 0.2 h ago (285/286 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t49-3307646 | slice_station__t49 | 5_2_route | 6.4 | drt_violations best 17501 last 17501 rows 1 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc2 | otc-1404739-8979 | 1404739 | signoff | 1.7 | last meaningful line 1.6 h ago (2/2 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-220561 | col_h9_r0_p2__t1 | 5_2_route | 21.8 | drt_violations best 124294 last 124294 rows 1 | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-2071424 | col_h9_r0_p2__t1 | abstract_exact | 24.0 | last meaningful line 0.3 h ago (6/6 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv15cef3f7-376872 | col_h9_r1__t1 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (127/127 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-507833 | col_h9_r1__t1 | 2_1_floorplan | 0.1 | repair_Viol best 3589 last 3589 rows 1023 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pva119e808-507838 | col_h9_r2__t1 | 2_1_floorplan | 0.1 | repair_Viol best 2770 last 2770 rows 1377 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-serdes__t13-2494580 | serdes__t13 | 5_2_route | 12.8 | drt_violations best 155620 last 155620 rows 1 | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc7 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-3721067 | slw_hc3 | 5_2_route | 8.4 | drt_violations best 65914 last 65914 rows 1 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t2-2980200 | svc_hi_dsdv_svc_rs__t2 | 3_3_place_gp | 0.6 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv67036687-1265896 | col_h10_r0_p1__t1 | tt_setup_repair | 4.4 | repair_TNS best 105688 last 105688 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-col_h10_r0_p4__t1__pvc9270d09-1498225 | col_h10_r0_p4__t1 | postplace_setup | 0.0 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv6a7ae122-1002037 | col_h10_r1__t1 | 4_1_cts | 0.2 | repair_Violations best 4657 last 4657 rows 11 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-col_h9_r0_p1__t1__pva2e3974f-614508 | col_h9_r0_p1__t1 | pregrt_ff_hold | 4.6 | repair_TNS best 14040.2 last 14040.2 rows 1 | YOUNG: stage 1.0 h < 1 h |  |
| epyc8 | dpkit-col_h9_r0_p1__t1__pvf9acce4c-262771 | col_h9_r0_p1__t1 | postcts_gate_FF | 22.1 | last meaningful line 0.0 h ago (62909/62909 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv622a6f97-250234 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 3.4 | repair_Violations best 86 last 86 rows 17 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv6882e5ea-3854995 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 1.9 | last meaningful line 0.1 h ago (72/75 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2222048 | col_h9_r0_p2__t1 | pregrt_ff_hold | 5.6 | repair_TNS best 13486.6 last 13486.6 rows 1 | YOUNG: evidence 1.3 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv2744f675-3848288 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 1.9 | last meaningful line 0.3 h ago (72/77 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv110cabb8-293311 | col_h9_r0_p3__t1 | pregrt_ff_hold | 3.4 | repair_TNS best 68102 last 68102 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvc93af856-961007 | col_h9_r0_p5__t1 | pregrt_ff_hold | 4.5 | repair_TNS best 28160.7 last 28160.7 rows 1 | YOUNG: evidence 1.7 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-4156451 | col_h9_r0_p5__t1 | 3_3_place_gp | 0.5 | overflow best 0.4245 last 0.4245 rows 20 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvf731e6ec-1181800 | col_h9_r0_p5__t1 | pregrt_ff_hold | 4.4 | repair_TNS best 55289.6 last 55289.6 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4108910d-244647 | col_h9_r1__t1 | pregrt_ff_hold | 4.8 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: evidence 1.8 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4593e8e5-201407 | col_h9_r1__t1 | pregrt_ff_hold | 4.8 | repair_TNS best 226068 last 226068 rows 1 | YOUNG: evidence 1.3 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4ef1b59c-1340825 | col_h9_r1__t1 | tt_setup_repair | 3.0 | repair_TNS best 38000.6 last 38000.6 rows 14 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvac06e607-3388959 | col_h9_r1__t1 | tt_setup_repair | 2.2 | repair_TNS best 31030.4 last 31030.4 rows 334 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvcb813ee7-784237 | col_h9_r1__t1 | 3_3_place_gp | 0.3 | overflow best 0.4565 last 0.4565 rows 4 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvebe696ff-2375807 | col_h9_r1__t1 | pregrt_ff_hold | 5.6 | repair_TNS best 263529 last 263529 rows 1 | YOUNG: evidence 2.2 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-1022488 | col_h9_r1__t1 | pregrt_ff_hold | 3.1 | repair_TNS best 81233.5 last 81233.5 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pv3b9ba75c-516771 | col_h9_r1__t1 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (5486/5486 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pvee46d7b8-1192153 | col_h9_r1__t1 | 4_1_cts | 0.1 | last meaningful line -0.0 h ago (4693/4693 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-52288 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.5 | last meaningful line 0.0 h ago (71/74 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvd2454d1a-1083820 | col_h9_r2__t1 | 4_1_cts | 0.1 | repair_Violations best 10 last 32 rows 14 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_LP__t2-2873171 | dsdv_slice_lepw_mus_LP__t2 | 5_1_grt | 9.8 | last meaningful line 0.1 h ago (2927/2959 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi-2069734 | kv3_hgi | 5_2_route | 10.1 | drt_violations best 144690 last 144690 rows 2 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_kv_leaf__t5-1453127 | ot_s81sl_kv_leaf__t5 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (77/77 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t2-3745394 | ot_s81sl_leaf__t2 | 3_4_place_resized | 3.6 | repair_Remaining best 16065 last 16065 rows 193 | YOUNG: stage 0.0 h < 1 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t30-1303136 | ot_s81sl_leaf__t30 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (136/136 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t6-3704568 | ot_s81sl_leaf__t6 | 3_3_place_gp | 3.6 | overflow best 0.2968 last 0.5131 rows 626 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t2-3571862 | serdes__t2 | pregrt_ff_hold | 2.1 | repair_TNS best 7348.11 last 7348.11 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-slice_station__t28-1389829 | slice_station__t28 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (83/83 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-1832427 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_3_place_gp | 1.4 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t2-3629723 | svc_hi_dsdv_svc_rs__t2 | 3_5_place_dp | 2.0 | last meaningful line 0.3 h ago (70/70 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-1654668 | svc_hi_dsdv_svc_rs__t6_rs | 3_5_place_dp | 1.4 | last meaningful line 0.2 h ago (70/70 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t7-2211991 | svc_lo_dsdv_svc_rs__t7 | 2_1_floorplan | 1.2 | last meaningful line 0.0 h ago (1518/1518 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | so_2885353_ff_49258 | so_2885353_ff_49258 | signoff | 1.0 |  | NO-DATA: empty log |  |
| epyc8 | so_2885353_tt_49258 | so_2885353_tt_49258 | signoff | 1.0 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv13474472-2753939 | col_h9_r0_p3__t1 | 4_1_cts | 2.8 | last meaningful line 0.0 h ago (7581/7581 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl31d0dc4b-2495202 | col_h9_r0_p3__t1 | pregrt_ff_hold | 5.7 | repair_TNS best 100685 last 100685 rows 1 | YOUNG: evidence 1.7 h < 2.5 h |  |
| epyc9 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv89bf360c-2277395 | col_h9_r0_p4__t1 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (6067/6067 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv70f04488-3979769 | col_h9_r1__t1 | pregrt_ff_hold | 4.8 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv88891f20-851635 | col_h9_r1__t1 | pregrt_ff_hold | 4.1 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-2797197 | col_h9_r1__t1 | pregrt_ff_hold | 5.5 | repair_TNS best 263529 last 263529 rows 1 | YOUNG: evidence 2.0 h < 2.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__cl774acf45__pve3ab90e7-3534535 | col_h9_r2__t1 | 6_report | 9.9 | last meaningful line 0.2 h ago (47/47 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv14626557-2424244 | col_h9_r2__t1 | 5_1_grt | 5.8 | last meaningful line 0.1 h ago (3612/3638 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv6827937d-3351293 | col_h9_r2__t1 | 5_1_grt | 5.2 | last meaningful line 0.3 h ago (3463/3489 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_nh_mus_LP__t1-1778379 | dsdv_slice_lepe_nh_mus_LP__t1 | generate_abstract | 14.0 | last meaningful line 0.2 h ago (59/59 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl4ea58a5c__r84d0332e1-3387745 | kv3_pc_v1 | 3_3_place_gp | 2.3 | overflow best 0.099 last 0.099 rows 46 | YOUNG: stage 0.6 h < 1 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r8d9b5d53e-1423816 | kv3_pc_v1 | 3_5_place_dp | 3.7 | last meaningful line 1.0 h ago (66/66 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3-2016028 | kv3_pv_v3 | postcts_gate_TT | 25.1 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3-3283433 | kv3_pv_v3 | 3_4_place_resized | 2.4 | last meaningful line 0.0 h ago (435/435 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v4e-3184690 | kv3_pv_v4e | 4_1_cts | 2.4 | last meaningful line 0.2 h ago (7988/7988 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pve-799458 | kv3_pve | 3_3_place_gp | 1.2 | overflow best 0.1987 last 0.1987 rows 35 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t55-1896440 | ot_s81sl_leaf__t55 | 5_2_route | 14.0 | drt_violations best 145190 last 145190 rows 2 | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t12-1091660 | serdes__t12 | 3_1_place_gp_skip_io | 1.1 | last meaningful line 0.0 h ago (32/32 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t15__cla2127225-2234095 | serdes__t15 | 1_2_yosys | 0.4 | last meaningful line 0.1 h ago (356/356 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-slice_station__t14-3509792 | slice_station__t14 | 5_2_route | 5.1 | last meaningful line 0.0 h ago (269/270 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-slice_station__t40__clc8fb2c8c-2226152 | slice_station__t40 | postcts_gate_FF | 5.9 | last meaningful line 0.2 h ago (41507/41507 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | otc-2652026-8615 | 2652026 | gen_lint_yosys | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p5__t1__pv5c8f2166-2154120 | col_h9_r0_p5__t1 | tt_setup_repair | 4.4 | repair_TNS best 28024.1 last 28024.1 rows 239 | YOUNG: stage 0.9 h < 1 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49f0ba38-1570849 | col_h9_r1__t1 | pregrt_ff_hold | 4.5 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4bd36c74-1105872 | col_h9_r1__t1 | tt_setup_repair | 1.9 | last meaningful line -0.0 h ago (72/72 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv58f6356d-1269818 | col_h9_r1__t1 | pregrt_ff_hold | 4.6 | repair_TNS best 263529 last 263529 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8ea75ee5-3772798 | col_h9_r1__t1 | tt_setup_repair | 2.9 | repair_TNS best 28550.3 last 28550.3 rows 399 | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pvafa6f454-3828315 | col_h9_r1__t1 | tt_setup_repair | 2.9 | repair_TNS best 36807.9 last 36807.9 rows 286 | YOUNG: stage 0.9 h < 1 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc25aad1b-1437434 | col_h9_r1__t1 | tt_setup_repair | 4.6 | repair_TNS best 14348.6 last 14348.6 rows 134 | YOUNG: evidence 2.4 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-246923 | col_h9_r1__t1 | pregrt_ff_hold | 5.5 | repair_TNS best 233196 last 233196 rows 1 | YOUNG: evidence 1.3 h < 2.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4-3940874 | col_h9_r2__t1 | pregrt_ff_hold | 2.8 | repair_TNS best 101264 last 101264 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv06a1adf6-3691040 | col_h9_r2__t1 | pregrt_ff_hold | 2.9 | repair_TNS best 226737 last 226737 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv37074264-1879318 | col_h9_r2__t1 | pregrt_ff_hold | 4.5 | repair_TNS best 213821 last 213821 rows 1 | YOUNG: evidence 1.2 h < 2.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv40e9fb5a-3839941 | col_h9_r2__t1 | pregrt_ff_hold | 2.8 | repair_TNS best 62626.8 last 62626.8 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| intel1 | dpkit-dsdv_slice_lepw_mu_LP__t2-3560904 | dsdv_slice_lepw_mu_LP__t2 | 5_1_grt | 5.6 | last meaningful line 0.5 h ago (272/1279 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel1 | dpkit-kv3_hub_Wi-2961196 | kv3_hub_Wi | 3_3_place_gp | 5.0 | overflow best 0.099 last 0.099 rows 48 | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel1 | dpkit-kv3_pc_v1__cl4ea58a5c__r877307f5d-153879 | kv3_pc_v1 | 3_4_place_resized | 2.5 | last meaningful line 0.2 h ago (381/381 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-kv3_pc_v1__cl4ea58a5c__r884969661-3531835 | kv3_pc_v1 | 3_5_place_dp | 3.0 | last meaningful line 0.5 h ago (67/67 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v6ne-2905601 | kv3_pv_v6ne | hat_gate_after_TT | 17.3 | last meaningful line 0.2 h ago (43/43 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-4039536 | ot_s81sl_leaf__t24 | abstract_exact | 23.1 | last meaningful line 0.9 h ago (9/9 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-4036357 | sle_hc2 | postcts_gate_FF | 8.4 | last meaningful line 0.1 h ago (23/23 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t21-3753629 | slice_station__t21 | 5_2_route | 2.9 | drt_violations best 9046 last 9046 rows 1 | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel1 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3228909 | slw_fe_v1 | 5_2_route | 34.2 | last meaningful line 0.5 h ago (159/159 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pve28d14fa-674836 | col_h10_r1__t1 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (63/63 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pvcb7f0079-4078992 | col_h9_r0_p3__t1 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.8972 last 0.9001 rows 10 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pv8995e794-667596 | col_h9_r0_p5__t1 | 1_2_yosys | 0.0 | last meaningful line -0.0 h ago (30/30 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-4089690 | col_h9_r1__t1 | 3_4_place_resized | 0.4 | repair_Remaining best 66727 last 66727 rows 38 | YOUNG: stage 0.0 h < 1 h |  |
| intel2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-2708382 | col_h9_r2__t1 | tt_setup_repair | 1.4 | repair_TNS best 9928.66 last 9928.66 rows 29 | YOUNG: stage 0.6 h < 1 h |  |
| intel2 | dpkit-col_h9_r2__t1__clce45cab5__pv1aac64f0-19886 | col_h9_r2__t1 | hat_gate_after_FF | 6.4 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r2__t1__clce45cab5__pve0486b40-2826 | col_h9_r2__t1 | 5_2_route | 6.4 | last meaningful line 0.2 h ago (1282/1283 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1__r88f4bfb40-4084287 | kv3_hg_v1__r88f4bfb40 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.7458 last 0.7656 rows 8 | YOUNG: stage 0.0 h < 1 h |  |
| intel2 | dpkit-kv3_hgi_v8-3101758 | kv3_hgi_v8 | 5_1_grt | 20.9 | last meaningful line 1.5 h ago (318/1326 lines) | YOUNG: evidence 1.9 h < 6 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t4-4080296 | svc_hi_dsdv_svc_rs__t4 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.7438 last 0.7568 rows 25 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t5-4079504 | svc_hi_dsdv_svc_rs__t5 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.472 last 0.472 rows 33 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-4088185 | svc_hi_dsdv_svc_rs__t6 | 2_1_floorplan | 0.4 | repair_Viol best 4777 last 4777 rows 239 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv45d0c698-2928513 | col_h9_r2__t1 | 3_3_place_gp | 0.4 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-327959 | col_h9_r1__t1 | 5_2_route | 28.6 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc2 | dpkit-col_h9_r2__t1__cl774acf45__pvea45273b-686590 | col_h9_r2__t1 | pregrt_ff_hold | 3.9 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pvb2cd22a7-2279455 | col_h9_r2__t1 | 5_2_route | 6.8 |  | KEEP: col_h9_r2__t1__clb8d86cd5__pvb2cd22a7	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv2f87774f-960170 | col_h9_r2__t1 | pregrt_ff_hold | 3.7 |  | KEEP: col_h9_r2__t1__clce45cab5__pv2f87774f	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-4188146 | col_h10_r2__t1 | 5_2_route | 6.5 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv86f5e3b9-315955 | col_h10_r1__t1 | 5_1_grt | 15.8 | repair_Remaining best 27885 last 27885 rows 184 | before-window best 210885, window best 27885 | PROGRESS: repair_Remaining improved 86.8 % in window |  |
| epyc10 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv775e5cef-228911 | col_h9_r0_p4__t1 | pregrt_ff_hold | 4.8 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2700257 | col_h9_r1__t1 | 5_1_grt | 48.7 | repair_TNS best 17211.8 last 17211.8 rows 86 | before-window best 18265.2, window best 17211.8 | PROGRESS: repair_TNS improved 5.8 % in window |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bab1162-1700419 | col_h9_r1__t1 | 3_5_place_dp | 0.3 | repair_Violations best 0 last 0 rows 22 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv534ef85e-726349 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.0 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc22584f3-726936 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.0 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-4096960 | col_h9_r1__t1 | 5_2_route | 16.0 | drt_violations best 11446 last 11446 rows 10 | before-window best 189239, window best 11446 | PROGRESS: drt_violations improved 94.0 % in window |  |
| epyc10 | dpkit-serdes__t15__cla3d02796-1200350 | serdes__t15 | 5_1_grt | 15.2 | repair_Remaining best 129001 last 129001 rows 402 | before-window best 530001, window best 129001 | PROGRESS: repair_Remaining improved 75.7 % in window |  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3835901 | col_h10_r2__t1 | 5_1_grt | 5.5 | repair_TNS best 0 last 0 rows 9 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv16277ca6-4191755 | col_h10_r2__t1 | 5_1_grt | 5.2 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc13 | dpkit-col_h10_r2__t1__cl8b686b3e-3654981 | col_h10_r2__t1 | 5_1_grt | 5.6 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc13 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pvec137455-818837 | col_h9_r0_p4__t1 | pregrt_ff_hold | 4.6 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t2-1474718 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 25.7 | last meaningful line 2.8 h ago (1407/1407 lines) | PROGRESS: log still growing |  |
| epyc13 | dpkit-ot_s81sl_leaf__t24__cl2456157b-2978985 | ot_s81sl_leaf__t24 | 5_2_route | 22.4 | drt_violations best 480 last 538 rows 40 | before-window best 687, window best 480 | PROGRESS: drt_violations improved 30.1 % in window |  |
| epyc13 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-3123819 | ot_s81sl_leaf__t24 | 5_2_route | 22.4 | drt_violations best 71 last 71 rows 60 | before-window best 110, window best 71 | PROGRESS: drt_violations improved 35.5 % in window |  |
| epyc13 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-410332 | slw_st_a_v1 | 5_2_route | 21.6 | drt_violations best 3 last 3 rows 51 | before-window best 44, window best 3 | PROGRESS: drt_violations improved 93.2 % in window |  |
| epyc2 | dpkit-col_h9_r0_p6__t1__pv0012ba28-11421 | col_h9_r0_p6__t1 | 4_2_tapbal_grt | 1.2 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-kv3_hgi_v3-1528628 | kv3_hgi_v3 | 5_2_route | 17.7 | drt_violations best 170537 last 170537 rows 2 | before-window best 328017, window best 170537 | PROGRESS: drt_violations improved 48.0 % in window |  |
| epyc2 | dpkit-kv3_sys_c-936385 | kv3_sys_c | 5_2_route | 12.4 | drt_violations best 10 last 10 rows 23 | before-window best 239535, window best 10 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pva4376595-3414344 | col_h9_r0_p2__t1 | 5_2_route | 22.7 | drt_violations best 1349 last 1349 rows 11 | before-window best 164122, window best 1349 | PROGRESS: drt_violations improved 99.2 % in window |  |
| epyc7 | dpkit-kv3_sys_c-97107 | kv3_sys_c | 5_2_route | 21.9 | drt_violations best 3 last 3 rows 51 | before-window best 3907, window best 3 | PROGRESS: drt_violations improved 99.9 % in window |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl911743eb-1770141 | col_h10_r0_p1__t1 | 4_2_tapbal_grt | 5.8 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv637e5d47-835135 | col_h9_r1__t1 | 4_1_cts | 0.2 | repair_Violations best 0 last 0 rows 12 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-710483 | col_h9_r1__t1 | 4_1_cts | 0.3 | repair_Violations best 0 last 0 rows 10 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r2__t1__cl774acf45__pvf8d9f9e5-1329830 | col_h9_r2__t1 | pregrt_ff_hold | 4.4 | repair_Violations best 52633 last 52643 rows 19 | before-window best 404630, window best 52633 | PROGRESS: repair_Violations improved 87.0 % in window |  |
| epyc8 | dpkit-col_h9_r2__t1__clb8d86cd5__pv6a2b031b-3905112 | col_h9_r2__t1 | tt_setup_repair_grt | 5.0 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv4937edd4-2380261 | col_h9_r2__t1 | 5_1_grt | 5.6 | repair_TNS best 0 last 0 rows 4 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvb3258867-372932 | col_h9_r2__t1 | pregrt_ff_hold | 4.7 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pv697f40c9-3678335 | col_h9_r0_p1__t1 | 4_2_tapbal_grt | 2.1 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2475521 | col_h9_r0_p2__t1 | 5_2_route | 41.6 | drt_violations best 19229 last 19229 rows 10 | before-window best 131226, window best 19229 | PROGRESS: drt_violations improved 85.3 % in window |  |
| epyc9 | dpkit-col_h9_r0_p5__t1__pv35382794-3749611 | col_h9_r0_p5__t1 | 4_2_tapbal_grt | 2.0 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv7c30fd4e-3665319 | col_h9_r2__t1 | 5_1_grt | 5.0 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc9 | dpkit-kv3_hub_Ei-3063846 | kv3_hub_Ei | 5_1_grt | 5.4 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc9 | dpkit-ot_s81sl_leaf__t11-3275341 | ot_s81sl_leaf__t11 | 5_2_route | 13.1 | drt_violations best 9027 last 9027 rows 12 | before-window best 191206, window best 9027 | PROGRESS: drt_violations improved 95.3 % in window |  |
| epyc9 | dpkit-serdes__t2-2648167 | serdes__t2 | 3_5_place_dp | 2.9 | repair_Violations best 0 last 0 rows 12 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-cbf_q01_s2-2685215 | cbf_q01_s2 | 5_2_route | 24.5 | drt_violations best 1 last 1 rows 48 | before-window best 345, window best 1 | PROGRESS: drt_violations improved 99.7 % in window |  |
| intel1 | dpkit-col_h10_r1__t1__cl95b37463__pvf724da2a-3834196 | col_h10_r1__t1 | 4_2_tapbal_grt | 2.8 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pve183b536-967542 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 4.0 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-4131195 | sle_st_a_v2 | 5_2_route | 21.2 | drt_violations best 4704 last 4704 rows 14 | before-window best 12459, window best 4704 | PROGRESS: drt_violations improved 62.2 % in window |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-2707875 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.4 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-col_h9_r2__t1__clce45cab5__pvd60e699f-4182615 | col_h9_r2__t1 | 5_1_grt | 6.5 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| intel2 | dpkit-kv3_pv_v7-1642431 | kv3_pv_v7 | 5_2_route | 25.4 | drt_violations best 593441 last 593441 rows 1 | before-window best 593441, window best 593441 | PROGRESS: drt_violations: active iteration at 424158 < best completed total 593441 (in-ite |  |
| intel2 | dpkit-serdes__t12-1999825 | serdes__t12 | 5_2_route | 35.7 | drt_violations best 4307 last 17043 rows 18 | before-window best 5033, window best 4307 | PROGRESS: drt_violations improved 14.4 % in window |  |
