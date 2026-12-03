# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-03 06:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 14, 'UNSIGNABLE': 2, 'GRT-LABEL': 9, 'YOUNG': 157, 'NO-DATA': 10, 'KEEP': 7, 'PROGRESS': 34}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pva2370bfd-3978831 | col_h9_r1__t1 | pregrt_ff_hold | 4.3 | repair_TNS best 103338 last 103338 rows 1 | before-window best 103338, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc2 | dpkit-kv3_pv_v6n-61764 | kv3_pv_v6n | tt_setup_repair | 3.7 | repair_Viol best 3880 last 3880 rows 68 | UNSIGNABLE: tt_setup_repair.log latest setup WNS -334.97 ps (< -300, gate TT >= -42); job ag | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc7 | drdfull_u1_kv_c0d7_drt | drdfull_u1_kv_c0d7_drt | drt | 34.6 | last meaningful line 20.0 h ago (1421/1421 lines) | NO-PROGRESS: no new non-iteration log line for 20.0 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-138317 | col_h10_r0_p1__t1 | 5_1_grt | 48.2 | grt rounds 8 overflow 15:8129 -> 20:7563 -> 25:7290 -> 30:4352 -> 35:4047 -> 40:4454 | UNSIGNABLE: GRT overflow flat: overflow 4047 at iteration 35 -> 4454 at iteration 40: flat f | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 44.5 | drt_violations best 5 last 5 rows 42 | before-window best 5, window best - | NO-PROGRESS: no new drt_violations row in 6 h | REPORT-ONLY: lane-own kit (S81-COLROUTE-HOPS decid |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4-217515 | svc_hi_dsdv_svc_rs__t4 | 3_5_place_dp | 13.7 | last meaningful line 12.3 h ago (70/70 lines) | NO-PROGRESS: no new non-iteration log line for 12.3 h | REPORT-ONLY: lane-own kit (S10-SVC decides; never  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4-3423524 | svc_hi_dsdv_svc_rs__t4 | 3_5_place_dp | 14.1 | last meaningful line 12.5 h ago (69/69 lines) | NO-PROGRESS: no new non-iteration log line for 12.5 h | REPORT-ONLY: lane-own kit (S10-SVC decides; never  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t5-1192050 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 13.3 | last meaningful line 11.8 h ago (70/70 lines) | NO-PROGRESS: no new non-iteration log line for 11.8 h | REPORT-ONLY: lane-own kit (S10-SVC decides; never  |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 34.7 | last meaningful line 10.1 h ago (1516/1516 lines) | NO-PROGRESS: no new non-iteration log line for 10.1 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | STATUS | 53.0 | last meaningful line 23.7 h ago (9/9 lines) | NO-PROGRESS: no new non-iteration log line for 23.7 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel2 | dpkit-serdes__t15__cla3d02796-1974965 | serdes__t15 | 5_1_grt | 38.2 | last meaningful line 12.0 h ago (288/1348 lines) | NO-PROGRESS: no new non-iteration log line for 12.0 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 38.2 | last meaningful line 32.7 h ago (281/1362 lines) | NO-PROGRESS: no new non-iteration log line for 32.7 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t3-2029422 | serdes__t3 | 5_1_grt | 38.2 | grt_overflow best 0 last 8 rows 2 | before-window best 0, window best 8 | NO-PROGRESS: grt_overflow best 8 vs 0 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 38.1 | last meaningful line 32.0 h ago (282/1347 lines) | NO-PROGRESS: no new non-iteration log line for 32.0 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-3121679 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 41.2 | last meaningful line 20.4 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.4 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-3797706 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 41.1 | last meaningful line 20.4 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.4 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-kv3_hg_v1p3__r81da466fe-585628 | kv3_hg_v1p3__r81da466fe | 5_1_grt | 7.0 | grt rounds 2 overflow 5:73412 -> 10:49154 | GRT-LABEL: DESIGN-FAIL: overflow 49154 at round 10 > 1000 |  |
| epyc10 | dpkit-kv3_pv_v5ne-2045778 | kv3_pv_v5ne | 5_1_grt | 17.1 | grt rounds 2 overflow 5:63495 -> 10:43361 | GRT-LABEL: DESIGN-FAIL: overflow 43361 at round 10 > 1000 |  |
| epyc2 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-2310915 | col_h9_r0_p3__t1 | 5_1_grt | 15.8 | grt rounds 5 overflow 5:109062 -> 10:8010 -> 15:6250 -> 20:5918 -> 25:5631 | GRT-LABEL: DESIGN-FAIL: overflow 8010 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hgi_v1__cl141fc26e-669045 | kv3_hgi_v1 | 5_1_grt | 6.4 | grt rounds 2 overflow 5:90144 -> 10:76888 | GRT-LABEL: DESIGN-FAIL: overflow 76888 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hgi_v7-998573 | kv3_hgi_v7 | 5_1_grt | 3.6 | grt rounds 1 overflow 5:47073 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc2 | dpkit-serdes__t13-1541515 | serdes__t13 | 5_1_grt | 44.8 | grt rounds 10 overflow 25:6642 -> 30:3444 -> 35:2699 -> 40:2867 -> 45:2466 -> 50:2367 | GRT-LABEL: DESIGN-FAIL: overflow 13274 at round 10 > 1000 |  |
| epyc7 | dpkit-kv3_pv_v1-325025 | kv3_pv_v1 | 5_1_grt | 24.2 | grt rounds 2 overflow 5:38083 -> 10:38036 | GRT-LABEL: DESIGN-FAIL: overflow 38036 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg-813878 | kv3_hg | 5_1_grt | 22.8 | grt rounds 2 overflow 5:53021 -> 10:42659 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| intel1 | dpkit-kv3_pv_v4ne-3138367 | kv3_pv_v4ne | 5_1_grt | 20.8 | grt rounds 2 overflow 5:56353 -> 10:34684 | GRT-LABEL: DESIGN-FAIL: overflow 34684 at round 10 > 1000 |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv86f5e3b9-315955 | col_h10_r1__t1 | 5_1_grt | 18.3 | last meaningful line 0.8 h ago (1285/2308 lines) | YOUNG: evidence 1.1 h < 6 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-1631533 | col_h10_r1__t1 | 4_1_cts | 0.2 | repair_Violations best 86 last 131 rows 23 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pvf724da2a-2006177 | col_h10_r1__t1 | tt_setup_repair | 2.6 | repair_TNS best 27707.1 last 27707.1 rows 797 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bab1162-1700419 | col_h9_r1__t1 | tt_setup_repair | 2.8 | repair_TNS best 3004.45 last 3004.45 rows 145 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv534ef85e-726349 | col_h9_r1__t1 | pregrt_ff_hold | 3.5 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: stage 1.0 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc22584f3-726936 | col_h9_r1__t1 | pregrt_ff_hold | 3.5 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-3929662 | col_h9_r1__t1 | tt_setup_repair | 1.4 | repair_TNS best 57162.3 last 57162.3 rows 21 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-2123486 | col_h9_r2__t1 | pregrt_ff_hold | 2.5 | repair_TNS best 7441.61 last 7441.61 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf0595d0f-805643 | col_h9_r2__t1 | 5_1_grt | 3.5 | last meaningful line 0.0 h ago (1165/1165 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv2833ee2b-1157907 | col_h9_r2__t1 | pregrt_ff_hold | 3.2 | repair_TNS best 11527.3 last 11527.3 rows 1 | YOUNG: evidence 1.8 h < 2.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepe_mu_LP__t2-2895204 | dsdv_slice_lepe_mu_LP__t2 | tt_setup_repair_grt | 8.5 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v4-1189914 | kv3_pv_v4 | tt_setup_repair | 3.2 | repair_Viol best 660 last 660 rows 16 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | dpkit-serdes__t15__cla3d02796-1080181 | serdes__t15 | 4_1_cts | 0.6 | repair_Violations best 10 last 209 rows 16 | YOUNG: stage 0.6 h < 1 h |  |
| epyc10 | dpkit-serdes__t16-1147578 | serdes__t16 | 5_1_grt | 0.5 | last meaningful line 0.0 h ago (201/201 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t25-3414621 | slice_station__t25 | 5_2_route | 4.7 | last meaningful line 0.1 h ago (284/285 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | eco2-base-1401367 | eco2-base | signoff | 0.4 | last meaningful line 0.3 h ago (2/2 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | eco2-base-1953898 | eco2-base | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-115730-27413 | 115730 | eco_route | 1.2 | last meaningful line 0.0 h ago (1362/1362 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pva2e3974f-1976070 | col_h9_r0_p1__t1 | postcts_gate_FF | 25.4 | last meaningful line -0.0 h ago (7461/7461 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pva2e3974f-2813531 | col_h9_r0_p1__t1 | 3_3_place_gp | 0.8 | overflow best 0.1953 last 0.1953 rows 39 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2864163 | col_h9_r0_p2__t1 | 5_2_route | 25.0 | drt_violations best 184221 last 184221 rows 1 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-3071249 | col_h9_r0_p2__t1 | 3_3_place_gp | 0.7 | overflow best 0.1989 last 0.1989 rows 37 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pv3544fb31-4035039 | col_h9_r0_p4__t1 | synth_odb_v | 0.1 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p5__t1__pv35382794-3901467 | col_h9_r0_p5__t1 | 2_1_floorplan | 0.2 | last meaningful line 0.0 h ago (1551/1551 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv047ea3b3-4045579 | col_h9_r1__t1 | 2_1_floorplan | 0.1 | last meaningful line 0.0 h ago (71/71 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11dcdcd2-1361991 | col_h9_r1__t1 | tt_setup_repair | 1.5 | repair_TNS best 105904 last 105904 rows 90 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pv9cc104a8-230055 | col_h9_r2__t1 | 5_2_route | 12.0 | drt_violations best 590 last 590 rows 10 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pve0bffaf8-3684663 | col_h9_r2__t1 | pregrt_ff_hold | 2.6 | repair_TNS best 213821 last 213821 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc13 | dpkit-kv3_hgi_v2__cle0015330-4189682 | kv3_hgi_v2 | 5_2_route | 7.7 | last meaningful line 0.2 h ago (287/288 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | dpkit-kv3_io_cor-3913409 | kv3_io_cor | 5_2_route | 7.9 | drt_violations best 511 last 511 rows 9 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v12-1321858 | kv3_pv_v12 | 3_5_place_dp | 1.5 | last meaningful line 0.1 h ago (159/159 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v5e-1418270 | kv3_pv_v5e | 3_5_place_dp | 1.5 | last meaningful line 0.1 h ago (149/149 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-2953820 | ot_s81sl_leaf__t24 | 3_3_place_gp | 0.7 | overflow best 0.3126 last 0.5359 rows 91 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-3123819 | ot_s81sl_leaf__t24 | abstract_exact | 24.9 | last meaningful line 0.4 h ago (9/9 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t30-3788470 | ot_s81sl_leaf__t30 | 3_3_place_gp | 0.2 | last meaningful line 0.0 h ago (81/81 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | eco2-base-2312172 | eco2-base | - | 1.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-113838-13706 | 113838 | extract | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-1587701-27989 | 1587701 | extract | 1.4 | last meaningful line 1.4 h ago (1/1 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | otc-1592511-28347 | 1592511 | extract | 1.4 | last meaningful line 1.4 h ago (1/1 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | otc-2124310-22586 | 2124310 | extract | 1.2 | last meaningful line 1.2 h ago (1/1 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | otc-3020440-4162 | 3020440 | macros_only_2 | 0.7 | last meaningful line 0.0 h ago (176/176 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3937378-26932 | 3937378 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-4176334-24966 | 4176334 | core_ot_v41_bf16_half | 0.1 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-4182546-7820 | 4182546 | core_ot_s81_cfg7_seq_bfp | 0.1 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-4183568-24983 | 4183568 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv1a6ec9c2-1010198 | col_h10_r1__t1 | 4_2_tapbal_grt | 1.9 | last meaningful line 1.0 h ago (70/95 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pvcb7f0079-3539070 | col_h9_r0_p3__t1 | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (7258/7258 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r0_p6__t1__pv0012ba28-11421 | col_h9_r0_p6__t1 | pregrt_ff_hold | 3.7 | repair_TNS best 108794 last 108794 rows 1 | YOUNG: evidence 1.7 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2cabd9a9-4090029 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.8 | last meaningful line 0.0 h ago (71/83 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv47efee8f-4098698 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.8 | last meaningful line 0.0 h ago (71/80 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9c5966b7-3535011 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.0 | last meaningful line 0.3 h ago (71/92 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvbb600efe-2645271 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.3 | last meaningful line 0.1 h ago (71/86 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv8d57997d-2865629 | col_h9_r2__t1 | tt_setup_repair | 1.2 | repair_TNS best 8605.78 last 8605.78 rows 386 | YOUNG: stage 0.5 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvfef7c177-3324814 | col_h9_r2__t1 | tt_setup_repair | 1.1 | repair_TNS best 53915.4 last 53915.4 rows 160 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv467913cc-2658298 | col_h9_r2__t1 | tt_setup_repair | 1.3 | repair_TNS best 67476.1 last 67476.1 rows 362 | YOUNG: stage 0.5 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv843b0fff-2672365 | col_h9_r2__t1 | tt_setup_repair | 1.3 | repair_TNS best 45067.8 last 45067.8 rows 116 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pva119e808-2879524 | col_h9_r2__t1 | tt_setup_repair | 1.2 | repair_TNS best 32832.5 last 32832.5 rows 331 | YOUNG: stage 0.5 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-23327 | col_h9_r2__t1 | pregrt_ff_hold | 3.7 | repair_TNS best 8824.4 last 8824.4 rows 1 | YOUNG: evidence 2.0 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pve171243a-2892490 | col_h9_r2__t1 | tt_setup_repair | 1.2 | repair_TNS best 7888.99 last 7888.99 rows 362 | YOUNG: stage 0.5 h < 1 h |  |
| epyc2 | dpkit-kv3_hg_v1p3__r838481cd7-873146 | kv3_hg_v1p3__r838481cd7 | pregrt_ff_hold | 3.6 | repair_Violations best 3860 last 3860 rows 44 | YOUNG: stage 0.3 h < 1 h |  |
| epyc2 | dpkit-kv3_hg_v1p6-892572 | kv3_hg_v1p6 | pregrt_ff_hold | 3.6 | repair_TNS best 23674.9 last 23674.9 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-kv3_hgi_v6-475768 | kv3_hgi_v6 | tt_setup_repair_grt | 15.1 | repair_Violations best 58 last 58 rows 56 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pc_v3-1636729 | kv3_pc_v3 | 3_4_place_resized | 1.7 | last meaningful line 0.0 h ago (33/33 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v3-180405 | kv3_pv_v3 | 4_1_cts | 0.7 | last meaningful line 0.1 h ago (10042/10042 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v3n-671435 | kv3_pv_v3n | tt_setup_repair | 6.4 | repair_TNS best 9552.2 last 9552.2 rows 504 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v7e-3962801 | kv3_pv_v7e | 4_1_cts | 3.8 | last meaningful line 0.2 h ago (11311/11311 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc2 | dpkit-serdes__t1__clfe1f0815-460888 | serdes__t1 | postcts_gate_TT | 6.5 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t29__cl2e5c855a-169391 | slice_station__t29 | 5_1_grt | 0.7 | last meaningful line 0.0 h ago (124/124 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t30__cl6a190133-2297906 | slice_station__t30 | 5_2_route | 1.4 | last meaningful line 0.1 h ago (253/254 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t42__cl4bd1432c-1010585 | slice_station__t42 | hat_gate_before_TT | 1.9 | last meaningful line 0.0 h ago (23/23 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t43-3137237 | slice_station__t43 | 5_2_route | 8.9 | drt_violations best 37149 last 37149 rows 1 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t49-3307646 | slice_station__t49 | 6_report | 8.9 | last meaningful line 0.0 h ago (161/161 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2521983 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_3_place_gp | 1.4 | last meaningful line 0.0 h ago (47/47 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | headr6-floor-0-2026787 | headr6-floor-0 | grtdump0 | 0.0 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | otc-141206-28623 | 141206 | extract | 0.7 | last meaningful line 0.7 h ago (1/1 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc2 | otc-1512473-9002 | 1512473 | extract | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | otc-1947676-29808 | 1947676 | extract | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | otc-1994021-14118 | 1994021 | extract | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | otc-4162365-18520 | 4162365 | extract | 0.8 | last meaningful line 0.8 h ago (1/1 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pva4376595-3414344 | col_h9_r0_p2__t1 | generate_abstract | 25.2 | last meaningful line 0.2 h ago (97/97 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvf390b1f5-4101965 | col_h9_r2__t1 | 3_5_place_dp | 0.5 | last meaningful line 0.0 h ago (70/70 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_io_cor_v1-4109351 | kv3_io_cor_v1 | 3_3_place_gp | 0.5 | overflow best 0.2155 last 0.2155 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v1e-675670 | kv3_pv_v1e | tt_setup_repair | 2.5 | repair_TNS best 1249.14 last 1249.14 rows 223 | YOUNG: stage 0.7 h < 1 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t1-1590704 | svc_hi_dsdv_svc_rs__t1 | 3_3_place_gp | 1.9 | overflow best 0.3712 last 0.3712 rows 37 | YOUNG: stage 0.5 h < 1 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t2-2980200 | svc_hi_dsdv_svc_rs__t2 | 3_5_place_dp | 3.1 | last meaningful line 1.8 h ago (57/57 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | so_307213_ff_87994 | so_307213_ff_87994 | signoff | 0.3 |  | NO-DATA: empty log |  |
| epyc7 | so_307213_tt_87994 | so_307213_tt_87994 | signoff | 0.3 |  | NO-DATA: empty log |  |
| epyc8 | dpkit-col_h10_r0_p4__t1__pvc9270d09-1498225 | col_h10_r0_p4__t1 | pregrt_ff_hold | 2.8 | repair_TNS best 107376 last 107376 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv6a7ae122-1002037 | col_h10_r1__t1 | tt_setup_repair | 2.9 | repair_Violations best 6102 last 6102 rows 9 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p1__t1__pvf9acce4c-262771 | col_h9_r0_p1__t1 | 5_2_route | 24.8 | last meaningful line 0.3 h ago (1309/1310 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv622a6f97-961491 | col_h9_r0_p2__t1 | rtl_lint | 0.0 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvc6e5797f-3119829 | col_h9_r0_p5__t1 | tt_setup_repair | 2.2 | last meaningful line 0.0 h ago (340/340 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv47efee8f-686244 | col_h9_r1__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (416/416 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4ef1b59c-838263 | col_h9_r1__t1 | 2_1_floorplan | 0.0 | repair_Viol best 3589 last 3589 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv58f6356d-856949 | col_h9_r1__t1 | port_bind | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv637e5d47-835135 | col_h9_r1__t1 | pregrt_ff_hold | 3.0 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvcb813ee7-379515 | col_h9_r1__t1 | tt_setup_repair | 1.7 | repair_TNS best 76303.9 last 76303.9 rows 165 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-771441 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.6 | last meaningful line 0.3 h ago (71/93 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvebe696ff-809441 | col_h9_r1__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (177/177 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pv3b9ba75c-516771 | col_h9_r1__t1 | pregrt_ff_hold | 3.1 | repair_TNS best 72250.3 last 72250.3 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-710483 | col_h9_r1__t1 | pregrt_ff_hold | 3.0 | repair_TNS best 148075 last 148075 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pvee46d7b8-1192153 | col_h9_r1__t1 | pregrt_ff_hold | 2.9 | repair_TNS best 148075 last 148075 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-52288 | col_h9_r2__t1 | 5_1_grt | 3.3 | last meaningful line 0.0 h ago (54/54 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvcf44b14c-647194 | col_h9_r2__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (577/577 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv09b9967e-881370 | col_h9_r2__t1 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (53/53 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pva8c07948-829705 | col_h9_r2__t1 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (108/108 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvd2454d1a-1083820 | col_h9_r2__t1 | pregrt_ff_hold | 2.9 | repair_TNS best 213821 last 213821 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvf57acd2b-3188601 | col_h9_r2__t1 | pregrt_ff_hold | 2.2 | repair_TNS best 108008 last 108008 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_LP__t2-2873171 | dsdv_slice_lepw_mus_LP__t2 | 5_2_route | 12.5 | last meaningful line 0.3 h ago (305/306 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v2e-3938150 | kv3_pv_v2e | tt_setup_repair | 1.9 | repair_TNS best 1891.67 last 1891.67 rows 37 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-kv3_pv_v3e-812367 | kv3_pv_v3e | 1_1_yosys_canonicalize | 0.0 | last meaningful line 0.0 h ago (232/232 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t28-1389829 | slice_station__t28 | 5_2_route | 2.8 | last meaningful line 0.1 h ago (271/272 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-1832427 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_5_place_dp | 4.1 | last meaningful line 1.3 h ago (96/96 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | eco2-dry-896000 | eco2-dry | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-840243-18930 | 840243 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv5752c4ff-1252340 | col_h9_r0_p2__t1 | 3_4_place_resized | 1.2 | repair_Remaining best 84146 last 84146 rows 71 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-30382 | col_h9_r1__t1 | 5_2_route | 1.8 | last meaningful line 0.2 h ago (1290/1291 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv4754d912-1368230 | col_h9_r2__t1 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (360/360 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p2-1865864 | kv3_hg_v1p2 | 3_1_place_gp_skip_io | 0.9 | overflow best 0.4423 last 0.4423 rows 30 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-kv3_hg_v1p4-1899280 | kv3_hg_v1p4 | 3_1_place_gp_skip_io | 0.9 | overflow best 0.7725 last 0.7725 rows 5 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | dpkit-kv3_hgi_v1__cl141fc26e-947855 | kv3_hgi_v1 | 5_1_grt | 1.4 | last meaningful line 0.5 h ago (302/1309 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_Ei-3063846 | kv3_hub_Ei | 5_1_grt | 7.9 | last meaningful line 0.8 h ago (2094/2120 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r8e08b358d-3468761 | kv3_pc_v1 | 3_5_place_dp | 2.2 | last meaningful line 0.8 h ago (66/66 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v2-3912836 | kv3_pv_v2 | 4_1_cts | 1.9 | last meaningful line 0.0 h ago (5878/5878 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v4e-3184690 | kv3_pv_v4e | pregrt_ff_hold | 4.9 | repair_TNS best 35446.3 last 35446.3 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t55-1174182 | ot_s81sl_leaf__t55 | postcts_gate_TT | 1.2 | last meaningful line -0.0 h ago (22294/22294 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t14-851099 | serdes__t14 | 3_1_place_gp_skip_io | 1.4 | overflow best 0.9038 last 0.9038 rows 24 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-slice_station__t14-3509792 | slice_station__t14 | 5_3_fillcell | 7.6 | last meaningful line 0.2 h ago (44/44 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t2-425317 | svc_hi_dsdv_svc_rs__t2 | 3_4_place_resized | 1.6 | last meaningful line 0.0 h ago (49/49 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t2_att-576396 | svc_hi_dsdv_svc_rs__t2_att | 3_3_place_gp | 1.5 | overflow best 0.198 last 0.198 rows 40 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | otc-2697738-8189 | 2697738 | drt | 0.4 | last meaningful line 0.0 h ago (824/824 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-1440918 | col_h10_r1__t1 | 3_5_place_dp | 0.7 | last meaningful line 0.0 h ago (52/52 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r1__t1__cl95b37463__pvf724da2a-3834196 | col_h10_r1__t1 | tt_setup_repair | 5.3 | repair_TNS best 32028 last 32028 rows 696 | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-2399369 | col_h10_r2__t1 | 3_4_place_resized | 0.5 | last meaningful line 0.0 h ago (167/167 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-1401407 | col_h9_r0_p1__t1 | 4_2_tapbal_grt | 2.2 | last meaningful line 0.0 h ago (52/52 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p5__t1__pvbca8d846-2157157 | col_h9_r0_p5__t1 | 3_1_place_gp_skip_io | 0.5 | overflow best 0.802 last 0.802 rows 20 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-col_h9_r0_p5__t1__pvf71da13a-2138699 | col_h9_r0_p5__t1 | 3_1_place_gp_skip_io | 0.5 | overflow best 0.3977 last 0.3977 rows 31 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv70f04488-1636119 | col_h9_r1__t1 | 3_5_place_dp | 0.6 | repair_Violations best 557 last 557 rows 15 | YOUNG: stage 0.0 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__cl774acf45__pvf8d9f9e5-3552383 | col_h9_r2__t1 | 3_3_place_gp | 0.3 | last meaningful line 0.0 h ago (51/51 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clb8d86cd5__pv6a2b031b-3460250 | col_h9_r2__t1 | 3_3_place_gp | 0.3 | overflow best 0.4633 last 0.4679 rows 3 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv06a1adf6-3409241 | col_h9_r2__t1 | 3_3_place_gp | 0.3 | overflow best 0.4615 last 0.4724 rows 10 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv6827937d-3849692 | col_h9_r2__t1 | 2_1_floorplan | 0.1 | repair_Viol best 2770 last 2770 rows 711 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv7a260fc0-4040260 | col_h9_r2__t1 | selrange | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pvb7e88dd2-867034 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.8 | last meaningful line 0.0 h ago (97/97 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pvd60e699f-3994760 | col_h9_r2__t1 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (231/231 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pve0486b40-3944391 | col_h9_r2__t1 | 2_1_floorplan | 0.1 | repair_Viol best 2770 last 2770 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| intel1 | dpkit-dsdv_slice_lepw_mu_LP__t2-3560904 | dsdv_slice_lepw_mu_LP__t2 | 5_1_grt | 8.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-kv3_hub_Wi-3695767 | kv3_hub_Wi | 2_1_floorplan | 1.7 | last meaningful line 0.3 h ago (355/355 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel1 | dpkit-kv3_pc_v1__cl4ea58a5c__r877307f5d-153879 | kv3_pc_v1 | 3_5_place_dp | 5.0 | last meaningful line 0.0 h ago (150/150 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v6ne-2905601 | kv3_pv_v6ne | 5_2_route | 19.8 | last meaningful line 0.3 h ago (292/292 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-4036357 | sle_hc2 | 5_2_route | 10.9 | last meaningful line 0.2 h ago (272/273 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t44-1566110 | slice_station__t44 | 5_1_grt | 2.2 | last meaningful line 0.1 h ago (281/475 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t7__cl362204c4-1900219 | slice_station__t7 | postcts_gate_TT | 1.3 | last meaningful line 0.0 h ago (23/23 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3228909 | slw_fe_v1 | 5_2_route | 36.7 | last meaningful line 0.3 h ago (301/302 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| intel1 | dpkit-svc_hi_dsdv_svc_rs__t2-1226049 | svc_hi_dsdv_svc_rs__t2 | 3_5_place_dp | 2.2 | last meaningful line 0.3 h ago (70/70 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel1 | dpkit-svc_hi_dsdv_svc_rs__t3-1184006 | svc_hi_dsdv_svc_rs__t3 | 3_3_place_gp | 2.2 | overflow best 0.6455 last 0.6455 rows 28 | YOUNG: stage 0.5 h < 1 h |  |
| intel1 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-1543812 | svc_hi_dsdv_svc_rs__t3_rs | 3_5_place_dp | 2.2 | last meaningful line 0.8 h ago (83/83 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel1 | otc-1094884-24340 | 1094884 | - | 0.7 |  | NO-DATA: no log found |  |
| intel1 | otc-3899240-9267 | 3899240 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49636389-1335907 | col_h9_r1__t1 | tt_setup_repair | 2.1 | repair_TNS best 61521 last 61521 rows 198 | YOUNG: stage 0.4 h < 1 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv6c1e320a-909328 | col_h9_r1__t1 | tt_setup_repair | 2.4 | repair_TNS best 75951.6 last 75951.6 rows 308 | YOUNG: stage 0.6 h < 1 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-2707875 | col_h9_r1__t1 | pregrt_ff_hold | 3.9 | repair_TNS best 263529 last 263529 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-809572 | col_h9_r1__t1 | tt_setup_repair | 2.4 | repair_TNS best 69836.3 last 69836.3 rows 336 | YOUNG: stage 0.7 h < 1 h |  |
| intel2 | dpkit-col_h9_r2__t1__clce45cab5__pvfd79e8b6-2914438 | col_h9_r2__t1 | tt_setup_repair | 1.2 | repair_TNS best 7419.77 last 7419.77 rows 205 | YOUNG: stage 0.3 h < 1 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t4-4080296 | svc_hi_dsdv_svc_rs__t4 | 3_5_place_dp | 2.9 | last meaningful line 1.5 h ago (69/69 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t5-4079504 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 2.9 | last meaningful line 1.3 h ago (70/70 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-4088185 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 2.9 | repair_Remaining best 704431 last 704431 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-1608501 | col_h10_r1__t1 | 4_1_cts | 0.2 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc13 | otc-2061815-2229 | 2061815 | extract | 1.2 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-327959 | col_h9_r1__t1 | 5_2_route | 31.1 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-3260906 | col_h9_r1__t1 | tt_setup_repair | 2.1 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel1 | dpkit-col_h10_r2__t1__cl99efd374__pv4c1f67ff-1991112 | col_h10_r2__t1 | 3_5_place_dp | 0.6 |  | KEEP: col_h10_r2__t1__cl99efd374__pv4c1f67ff	S81-COL-INHERIT	representative (COORD 11- |  |
| intel1 | dpkit-col_h9_r2__t1__cl774acf45__pvea45273b-3448542 | col_h9_r2__t1 | 3_3_place_gp | 0.3 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv45d0c698-2983847 | col_h9_r2__t1 | tt_setup_repair | 1.2 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-col_h10_r2__t1__cl99efd374__pv7a8a5452-3977076 | col_h10_r2__t1 | pregrt_ff_hold | 4.3 | repair_Violations best 229 last 229 rows 64 | before-window best 361045, window best 229 | PROGRESS: repair_Violations improved 99.9 % in window |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2700257 | col_h9_r1__t1 | 5_1_grt | 51.2 | repair_TNS best 15412.8 last 15412.8 rows 95 | before-window best 16702.2, window best 15412.8 | PROGRESS: repair_TNS improved 7.7 % in window |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-4096960 | col_h9_r1__t1 | 5_2_route | 18.5 | drt_violations best 6321 last 6321 rows 14 | before-window best 42673, window best 6321 | PROGRESS: drt_violations improved 85.2 % in window |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf1445dce-705704 | col_h9_r2__t1 | pregrt_ff_hold | 3.5 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf1445dce-781830 | col_h9_r2__t1 | pregrt_ff_hold | 3.5 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv31e47bd5-735550 | col_h9_r2__t1 | pregrt_ff_hold | 3.5 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc10 | dpkit-serdes__t4-75012 | serdes__t4 | 4_1_cts | 1.2 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-col_h10_r1__t1__cl95b37463__pva3a8bfd1-3020155 | col_h10_r1__t1 | 4_1_cts | 0.7 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-ot_s81sl_leaf__t24__cl2456157b-2978985 | ot_s81sl_leaf__t24 | 5_2_route | 24.9 | drt_violations best 480 last 954 rows 43 | before-window best 523, window best 480 | PROGRESS: drt_violations improved 8.2 % in window |  |
| epyc13 | dpkit-ot_s81sl_leaf__t68-2261745 | ot_s81sl_leaf__t68 | 5_2_route | 13.8 | drt_violations best 4141 last 4141 rows 15 | before-window best 105140, window best 4141 | PROGRESS: drt_violations improved 96.1 % in window |  |
| epyc13 | dpkit-serdes__t3-1274369 | serdes__t3 | 4_1_cts | 1.6 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-410332 | slw_st_a_v1 | 5_2_route | 24.1 | drt_violations best 3 last 3 rows 51 | before-window best 8, window best 3 | PROGRESS: drt_violations improved 62.5 % in window |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-2412301 | col_h10_r1__t1 | 5_2_route | 27.5 | drt_violations best 4351 last 4351 rows 6 | before-window best 160544, window best 4351 | PROGRESS: drt_violations improved 97.3 % in window |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pve28d14fa-2853726 | col_h10_r1__t1 | 4_2_tapbal_grt | 1.2 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-1143912 | col_h9_r0_p5__t1 | 4_2_tapbal_grt | 1.8 | repair_Violations best 0 last 0 rows 7 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-2427730 | col_h9_r1__t1 | 5_2_route | 15.7 | drt_violations best 11742 last 11742 rows 7 | before-window best 177978, window best 11742 | PROGRESS: drt_violations improved 93.4 % in window |  |
| epyc2 | dpkit-kv3_hgi_v3-1528628 | kv3_hgi_v3 | 5_2_route | 20.2 | drt_violations best 106385 last 106385 rows 4 | before-window best 328017, window best 106385 | PROGRESS: drt_violations improved 67.6 % in window |  |
| epyc2 | dpkit-kv3_sys_c-936385 | kv3_sys_c | 5_2_route | 14.9 | drt_violations best 5 last 5 rows 42 | before-window best 5673, window best 5 | PROGRESS: drt_violations improved 99.9 % in window |  |
| epyc2 | dpkit-serdes__t12-3558666 | serdes__t12 | 4_1_cts | 1.0 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-slice_station__t29__clc7772371-3748884 | slice_station__t29 | 5_1_grt | 0.9 | repair_TNS best 0 last 0 rows 7 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc2 | dpkit-slice_station__t40__cl1ea9de02-2791879 | slice_station__t40 | 5_1_grt | 1.3 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc7 | dpkit-kv3_sys_c-97107 | kv3_sys_c | 5_2_route | 24.4 | drt_violations best 3 last 3 rows 51 | before-window best 8, window best 3 | PROGRESS: drt_violations improved 62.5 % in window |  |
| epyc7 | dpkit-serdes__t13-2494580 | serdes__t13 | 5_2_route | 15.3 | drt_violations best 19719 last 19719 rows 2 | before-window best 155620, window best 19719 | PROGRESS: drt_violations improved 87.3 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9a5bd576-1225168 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.4 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-1237208 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.4 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-serdes__t1__clb45db5be-1903491 | serdes__t1 | 5_1_grt | 2.6 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2475521 | col_h9_r0_p2__t1 | 5_2_route | 44.1 | drt_violations best 12752 last 12752 rows 12 | before-window best 28619, window best 12752 | PROGRESS: drt_violations improved 55.4 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pvb2dac3cf-744279 | col_h9_r1__t1 | 4_1_cts | 1.4 | repair_Violations best 0 last 0 rows 6 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-ot_s81sl_leaf__t11-3275341 | ot_s81sl_leaf__t11 | 5_2_route | 15.6 | drt_violations best 7239 last 7239 rows 15 | before-window best 191206, window best 7239 | PROGRESS: drt_violations improved 96.2 % in window |  |
| epyc9 | dpkit-slice_station__t40__clc8fb2c8c-2226152 | slice_station__t40 | 5_2_route | 8.4 | drt_violations best 0 last 0 rows 11 | PROGRESS: drt_violations reached 0 |  |
| intel1 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-4131195 | sle_st_a_v2 | 5_2_route | 23.7 | drt_violations best 3181 last 3181 rows 16 | before-window best 6780, window best 3181 | PROGRESS: drt_violations improved 53.1 % in window |  |
| intel2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-2708382 | col_h9_r2__t1 | pregrt_ff_hold | 3.9 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel2 | dpkit-kv3_pv_v7-1642431 | kv3_pv_v7 | 5_2_route | 27.9 | drt_violations best 298437 last 298437 rows 2 | before-window best 593441, window best 298437 | PROGRESS: drt_violations improved 49.7 % in window |  |
| intel2 | dpkit-serdes__t12-1999825 | serdes__t12 | 5_2_route | 38.2 | drt_violations best 4307 last 17043 rows 18 | before-window best 4769, window best 4307 | PROGRESS: drt_violations improved 9.7 % in window |  |
