# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-03 07:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 14, 'UNSIGNABLE': 1, 'GRT-LABEL': 10, 'YOUNG': 155, 'NO-DATA': 12, 'KEEP': 8, 'PROGRESS': 27}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc7 | dpkit-kv3_sys_c-97107 | kv3_sys_c | 5_2_route | 25.4 | drt_violations best 3 last 3 rows 51 | before-window best 3, window best 3 | NO-PROGRESS: drt_violations best 3 vs 3 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (K6-KVOTHER decides; nev |
| epyc7 | drdfull_u1_kv_c0d7_drt | drdfull_u1_kv_c0d7_drt | drt | 35.6 | last meaningful line 20.0 h ago (1421/1421 lines) | NO-PROGRESS: no new non-iteration log line for 20.0 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-138317 | col_h10_r0_p1__t1 | 5_1_grt | 49.2 | grt rounds 8 overflow 15:8129 -> 20:7563 -> 25:7290 -> 30:4352 -> 35:4047 -> 40:4454 | UNSIGNABLE: GRT overflow flat: overflow 4047 at iteration 35 -> 4454 at iteration 40: flat f | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 45.5 | drt_violations best 5 last 5 rows 42 | before-window best 5, window best - | NO-PROGRESS: no new drt_violations row in 6 h | REPORT-ONLY: lane-own kit (S81-COLROUTE-HOPS decid |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pv3b9ba75c-516771 | col_h9_r1__t1 | pregrt_ff_hold | 4.1 | repair_TNS best 72250.3 last 72250.3 rows 1 | before-window best 72250.3, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4-217515 | svc_hi_dsdv_svc_rs__t4 | 3_5_place_dp | 14.7 | last meaningful line 13.3 h ago (70/70 lines) | NO-PROGRESS: no new non-iteration log line for 13.3 h | REPORT-ONLY: lane-own kit (S10-SVC decides; never  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4-3423524 | svc_hi_dsdv_svc_rs__t4 | 3_5_place_dp | 15.1 | last meaningful line 13.5 h ago (69/69 lines) | NO-PROGRESS: no new non-iteration log line for 13.5 h | REPORT-ONLY: lane-own kit (S10-SVC decides; never  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t5-1192050 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 14.3 | last meaningful line 12.8 h ago (70/70 lines) | NO-PROGRESS: no new non-iteration log line for 12.8 h | REPORT-ONLY: lane-own kit (S10-SVC decides; never  |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 35.4 | last meaningful line 10.9 h ago (1516/1516 lines) | NO-PROGRESS: no new non-iteration log line for 10.9 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | STATUS | 54.0 | last meaningful line 23.8 h ago (9/9 lines) | NO-PROGRESS: no new non-iteration log line for 23.8 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel2 | dpkit-serdes__t15__cla3d02796-1974965 | serdes__t15 | 5_1_grt | 39.2 | last meaningful line 13.0 h ago (288/1350 lines) | NO-PROGRESS: no new non-iteration log line for 13.0 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 39.2 | last meaningful line 33.5 h ago (281/1362 lines) | NO-PROGRESS: no new non-iteration log line for 33.5 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 39.1 | last meaningful line 32.8 h ago (282/1348 lines) | NO-PROGRESS: no new non-iteration log line for 32.8 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-3121679 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 42.2 | last meaningful line 20.4 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.4 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-3797706 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 42.1 | last meaningful line 20.4 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.4 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-kv3_hg_v1p3__r81da466fe-585628 | kv3_hg_v1p3__r81da466fe | 5_1_grt | 8.0 | grt rounds 2 overflow 5:73412 -> 10:49154 | GRT-LABEL: DESIGN-FAIL: overflow 49154 at round 10 > 1000 |  |
| epyc10 | dpkit-kv3_pv_v5ne-2045778 | kv3_pv_v5ne | 5_1_grt | 18.1 | grt rounds 2 overflow 5:63495 -> 10:43361 | GRT-LABEL: DESIGN-FAIL: overflow 43361 at round 10 > 1000 |  |
| epyc2 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-2310915 | col_h9_r0_p3__t1 | 5_1_grt | 16.8 | grt rounds 5 overflow 5:109062 -> 10:8010 -> 15:6250 -> 20:5918 -> 25:5631 | GRT-LABEL: DESIGN-FAIL: overflow 8010 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hgi_v1__cl141fc26e-669045 | kv3_hgi_v1 | 5_1_grt | 7.4 | grt rounds 2 overflow 5:90144 -> 10:76888 | GRT-LABEL: DESIGN-FAIL: overflow 76888 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hgi_v6-475768 | kv3_hgi_v6 | 5_1_grt | 16.1 | grt rounds 2 overflow 5:44863 -> 10:35774 | GRT-LABEL: DESIGN-FAIL: overflow 35774 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hgi_v7-998573 | kv3_hgi_v7 | 5_1_grt | 4.6 | grt rounds 1 overflow 5:47073 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc2 | dpkit-serdes__t13-1541515 | serdes__t13 | 5_1_grt | 45.8 | grt rounds 10 overflow 25:6642 -> 30:3444 -> 35:2699 -> 40:2867 -> 45:2466 -> 50:2367 | GRT-LABEL: DESIGN-FAIL: overflow 13274 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg-813878 | kv3_hg | 5_1_grt | 23.8 | grt rounds 2 overflow 5:53021 -> 10:42659 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-kv3_hgi_v1__cl141fc26e-947855 | kv3_hgi_v1 | 5_1_grt | 2.1 | grt rounds 2 overflow 5:42293 -> 10:42296 | GRT-LABEL: DESIGN-FAIL: overflow 42296 at round 10 > 1000 |  |
| intel1 | dpkit-kv3_pv_v4ne-3138367 | kv3_pv_v4ne | 5_1_grt | 21.8 | grt rounds 2 overflow 5:56353 -> 10:34684 | GRT-LABEL: DESIGN-FAIL: overflow 34684 at round 10 > 1000 |  |
| epyc10 | dpkit-cbn_q01__cldd6ea846-3345068 | cbn_q01 | 3_3_place_gp | 0.2 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv86f5e3b9-315955 | col_h10_r1__t1 | 5_1_grt | 19.3 | last meaningful line 1.8 h ago (1285/2320 lines) | YOUNG: evidence 2.1 h < 6 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pvf724da2a-2006177 | col_h10_r1__t1 | pregrt_ff_hold | 3.6 | repair_TNS best 267465 last 267465 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv16277ca6-2136926 | col_h10_r2__t1 | tt_setup_repair | 0.9 | repair_TNS best 15723.8 last 15723.8 rows 114 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvb22875c0-2606820 | col_h9_r0_p5__t1 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (6716/6716 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bab1162-1700419 | col_h9_r1__t1 | pregrt_ff_hold | 3.8 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49f0ba38-2300748 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.9 | last meaningful line 0.2 h ago (71/86 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv534ef85e-726349 | col_h9_r1__t1 | pregrt_ff_hold | 4.5 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: evidence 2.0 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-2142967 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.9 | last meaningful line 0.3 h ago (71/92 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc22584f3-726936 | col_h9_r1__t1 | pregrt_ff_hold | 4.5 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: evidence 1.9 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-3929662 | col_h9_r1__t1 | pregrt_ff_hold | 2.4 | repair_TNS best 81233.5 last 81233.5 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-col_h9_r2__t1__cl87f3ff59-2904112 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.5 | last meaningful line 0.0 h ago (69/70 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-2123486 | col_h9_r2__t1 | 5_1_grt | 3.5 | last meaningful line 0.0 h ago (54/54 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf0595d0f-805643 | col_h9_r2__t1 | tt_setup_repair_grt | 4.5 | last meaningful line 0.0 h ago (1018/1018 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf1445dce-781830 | col_h9_r2__t1 | 5_1_grt | 4.5 | last meaningful line 0.2 h ago (2319/3316 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4-2900722 | col_h9_r2__t1 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (5763/5763 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv2833ee2b-1157907 | col_h9_r2__t1 | 5_1_grt | 4.2 | last meaningful line 0.0 h ago (52/52 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv31e47bd5-735550 | col_h9_r2__t1 | 5_1_grt | 4.5 | last meaningful line 0.1 h ago (1280/2285 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v4-1189914 | kv3_pv_v4 | pregrt_ff_hold | 4.2 | repair_TNS best 90861 last 90861 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc10 | dpkit-native59-2520684 | native59 | 2_1_floorplan | 0.7 | last meaningful line 0.1 h ago (1285/1285 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-serdes__t16-1147578 | serdes__t16 | 5_1_grt | 1.5 | last meaningful line 0.2 h ago (2021/2066 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-serdes__t4-75012 | serdes__t4 | pregrt_ff_hold | 2.2 | repair_TNS best 7163.05 last 7163.05 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-sle_fw_v2__cl69f5e854-2560110 | sle_fw_v2 | 3_3_place_gp | 0.7 | overflow best 0.0998 last 0.0998 rows 41 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-slice_station__t25-3414621 | slice_station__t25 | 5_2_route | 5.7 | drt_violations best 49250 last 49250 rows 1 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | dpkit-slw_hc2__cla3497502__cl16607c7a-2507448 | slw_hc2 | 3_3_place_gp | 0.8 | last meaningful line 0.0 h ago (62/62 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | eco2-base-1401367 | eco2-base | signoff | 1.4 | last meaningful line 1.3 h ago (2/2 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | eco2-base-1953898 | eco2-base | - | 1.1 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-col_h10_r1__t1__cl95b37463__pva3a8bfd1-3020155 | col_h10_r1__t1 | tt_setup_repair | 1.7 | repair_TNS best 19758.1 last 19758.1 rows 288 | YOUNG: stage 0.4 h < 1 h |  |
| epyc13 | dpkit-col_h10_r2__t1__cl8b686b3e-243125 | col_h10_r2__t1 | tt_setup_repair | 0.9 | repair_TNS best 22393.3 last 22393.3 rows 50 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pva2e3974f-1976070 | col_h9_r0_p1__t1 | 5_2_route | 26.4 | last meaningful line 0.2 h ago (1292/1293 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv6882e5ea-1100204 | col_h9_r0_p2__t1 | 3_2_place_iop | 0.5 | last meaningful line 0.0 h ago (54/54 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2864163 | col_h9_r0_p2__t1 | 5_2_route | 26.0 | drt_violations best 184221 last 184221 rows 1 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-1629728 | col_h9_r0_p2__t1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (769/769 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv11b73b67-1690860 | col_h9_r0_p2__t1 | 2_1_floorplan | 0.2 | repair_Viol best 3023 last 3023 rows 1415 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-340034 | col_h9_r0_p2__t1 | 3_5_place_dp | 0.9 | last meaningful line 0.0 h ago (108/108 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv4cfde03b-945883 | col_h9_r0_p3__t1 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (7518/7518 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11dcdcd2-1361991 | col_h9_r1__t1 | tt_setup_measure | 2.5 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8ea75ee5-1595402 | col_h9_r1__t1 | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (134/134 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pve0bffaf8-3684663 | col_h9_r2__t1 | pregrt_ff_hold | 3.6 | repair_TNS best 213821 last 213821 rows 1 | YOUNG: evidence 1.4 h < 2.5 h |  |
| epyc13 | dpkit-kv3_hgi_v2__cle0015330-4189682 | kv3_hgi_v2 | 5_2_route | 8.7 | drt_violations best 193959 last 193959 rows 1 | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc13 | dpkit-kv3_io_cor-3913409 | kv3_io_cor | 6_report | 8.9 | last meaningful line 0.3 h ago (40/40 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-843000 | sle_hc0 | 3_3_place_gp | 0.7 | last meaningful line 0.0 h ago (119/119 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | eco2-base-2312172 | eco2-base | - | 2.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-1450111-8164 | 1450111 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc13 | otc-2124310-22586 | 2124310 | extract | 2.2 | last meaningful line 2.2 h ago (1/1 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc13 | otc-4176334-24966 | 4176334 | macros_only.clip | 1.1 |  | NO-DATA: empty log |  |
| epyc13 | otc-4182546-7820 | 4182546 | macros_only_14 | 1.1 | last meaningful line 0.0 h ago (113/113 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-486861-19938 | 486861 | extract | 0.8 | last meaningful line 0.8 h ago (1/1 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | otc-948860-28176 | 948860 | merged.clip | 0.6 |  | NO-DATA: empty log |  |
| epyc13 | otc-966985-5741 | 966985 | merged.clip | 0.6 |  | NO-DATA: empty log |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv1a6ec9c2-1010198 | col_h10_r1__t1 | 4_2_tapbal_grt | 2.9 | last meaningful line 2.0 h ago (70/113 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pve28d14fa-2853726 | col_h10_r1__t1 | tt_setup_repair | 2.2 | repair_TNS best 6949.78 last 6949.78 rows 396 | YOUNG: stage 0.8 h < 1 h |  |
| epyc2 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pvcb7f0079-3539070 | col_h9_r0_p3__t1 | 4_2_tapbal_grt | 2.0 | last meaningful line 0.3 h ago (72/81 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-1143912 | col_h9_r0_p5__t1 | tt_setup_repair | 2.8 | repair_TNS best 13021.1 last 13021.1 rows 395 | YOUNG: stage 0.8 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2cabd9a9-4090029 | col_h9_r1__t1 | tt_setup_repair | 1.8 | repair_TNS best 58120.1 last 58120.1 rows 208 | YOUNG: stage 0.5 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv47efee8f-4098698 | col_h9_r1__t1 | tt_setup_repair | 1.8 | repair_TNS best 62223.6 last 62223.6 rows 196 | YOUNG: stage 0.4 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9c5966b7-3535011 | col_h9_r1__t1 | tt_setup_repair | 2.0 | repair_TNS best 29860 last 29860 rows 307 | YOUNG: stage 0.6 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvbb600efe-2645271 | col_h9_r1__t1 | tt_setup_repair | 2.3 | repair_TNS best 48513 last 48513 rows 239 | YOUNG: stage 0.5 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv8d57997d-2865629 | col_h9_r2__t1 | pregrt_ff_hold | 2.2 | repair_TNS best 106942 last 106942 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvfef7c177-3324814 | col_h9_r2__t1 | pregrt_ff_hold | 2.1 | repair_TNS best 132581 last 132581 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv467913cc-2658298 | col_h9_r2__t1 | pregrt_ff_hold | 2.3 | repair_TNS best 232447 last 232447 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv843b0fff-2672365 | col_h9_r2__t1 | pregrt_ff_hold | 2.3 | repair_TNS best 108008 last 108008 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pva119e808-2879524 | col_h9_r2__t1 | pregrt_ff_hold | 2.2 | repair_TNS best 162002 last 162002 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-23327 | col_h9_r2__t1 | 5_1_grt | 4.7 | last meaningful line 0.1 h ago (1280/2286 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pve171243a-2892490 | col_h9_r2__t1 | pregrt_ff_hold | 2.2 | repair_TNS best 108008 last 108008 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| epyc2 | dpkit-hd_ctl_n-395869 | hd_ctl_n | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (1771/1771 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-hd_serdes-2556407 | hd_serdes | 3_4_place_resized | 0.9 | last meaningful line 0.0 h ago (310/310 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hg_v1p3__r838481cd7-873146 | kv3_hg_v1p3__r838481cd7 | 5_1_grt | 4.6 | last meaningful line 0.0 h ago (318/320 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hg_v1p6-892572 | kv3_hg_v1p6 | 5_1_grt | 4.6 | last meaningful line 0.1 h ago (182/182 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v3-180405 | kv3_pv_v3 | 4_1_cts | 1.7 | last meaningful line 0.1 h ago (10361/10361 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v3n-671435 | kv3_pv_v3n | tt_setup_repair | 7.4 | repair_Violations best 1329 last 1329 rows 16 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v7e-3962801 | kv3_pv_v7e | 4_1_cts | 4.8 | last meaningful line 0.1 h ago (11687/11687 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc2 | dpkit-serdes__t12-3558666 | serdes__t12 | 5_1_grt | 2.0 | last meaningful line 0.0 h ago (219/220 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-serdes__t1__clfe1f0815-460888 | serdes__t1 | 5_2_route | 7.5 | last meaningful line 0.3 h ago (296/297 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t29__cl2e5c855a-169391 | slice_station__t29 | 5_1_grt | 1.7 | last meaningful line 0.0 h ago (1611/1617 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t29__clc7772371-3748884 | slice_station__t29 | postcts_gate_FF | 1.9 | last meaningful line 0.0 h ago (540/540 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t30__cl6a190133-2297906 | slice_station__t30 | abstract_exact | 2.4 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t40__cl1ea9de02-2791879 | slice_station__t40 | 5_1_grt | 2.3 | last meaningful line 0.0 h ago (673/679 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t42__cl4bd1432c-1010585 | slice_station__t42 | postcts_gate_FF | 2.9 | last meaningful line 0.0 h ago (41462/41462 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t43-3137237 | slice_station__t43 | 6_report | 9.9 | last meaningful line 0.0 h ago (160/160 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-slw_fw_v3-3344293 | slw_fw_v3 | 3_3_place_gp | 0.6 | overflow best 0.2083 last 0.2083 rows 34 | YOUNG: stage 0.3 h < 1 h |  |
| epyc2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2521983 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_4_place_resized | 2.4 | repair_Remaining best 243242 last 243242 rows 295 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | otc-141206-28623 | 141206 | extract | 1.7 | last meaningful line 1.7 h ago (1/1 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc2 | otc-2335585-2074 | 2335585 | merged_2 | 0.9 | last meaningful line 0.0 h ago (341/341 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | otc-2470763-30024 | 2470763 | merged_2 | 0.9 | last meaningful line 0.0 h ago (362/362 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | otc-3710316-9349 | 3710316 | deck_pin | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | so_4147116_ff_50076 | so_4147116_ff_50076 | signoff | 0.3 |  | NO-DATA: empty log |  |
| epyc2 | so_4147116_tt_50076 | so_4147116_tt_50076 | signoff | 0.3 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pva4376595-3414344 | col_h9_r0_p2__t1 | merged_gds_drc | 26.2 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvb11188eb-2078488 | col_h9_r2__t1 | 3_3_place_gp | 0.3 | overflow best 0.274 last 0.274 rows 34 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v1-325025 | kv3_pv_v1 | hat_gate_after_TT | 25.2 | last meaningful line 0.2 h ago (38/38 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v6-2206621 | kv3_pv_v6 | 2_1_floorplan | 0.3 | last meaningful line 0.1 h ago (251/251 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t1-1590704 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 2.9 | last meaningful line 0.2 h ago (96/96 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-1298672-17754 | 1298672 | signoff | 0.8 | last meaningful line 0.8 h ago (3/3 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-3769644 | col_h10_r0_p1__t1 | 1_1_yosys_canonicalize | 0.0 | last meaningful line 0.0 h ago (319/319 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p4__t1__pvc9270d09-1498225 | col_h10_r0_p4__t1 | pregrt_ff_hold | 3.8 | repair_TNS best 107376 last 107376 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv6a7ae122-1002037 | col_h10_r1__t1 | pregrt_ff_hold | 3.9 | repair_TNS best 219231 last 219231 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc8 | dpkit-col_h9_r0_p1__t1__pvf9acce4c-262771 | col_h9_r0_p1__t1 | 5_2_route | 25.8 | drt_violations best 362482 last 362482 rows 1 | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b-1185447 | col_h9_r0_p3__t1 | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (6220/6220 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvc6e5797f-3119829 | col_h9_r0_p5__t1 | pregrt_ff_hold | 3.2 | repair_TNS best 121200 last 121200 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4108910d-3696470 | col_h9_r1__t1 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (89/89 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv47efee8f-686244 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.1 | last meaningful line 0.3 h ago (71/95 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv637e5d47-835135 | col_h9_r1__t1 | pregrt_ff_hold | 4.0 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9a5bd576-1225168 | col_h9_r1__t1 | tt_setup_repair | 2.4 | repair_TNS best 24096.9 last 24096.9 rows 500 | YOUNG: stage 1.0 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvcb813ee7-379515 | col_h9_r1__t1 | tt_setup_repair | 2.7 | repair_TNS best 2259.49 last 2259.49 rows 193 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-771441 | col_h9_r1__t1 | tt_setup_repair | 2.6 | repair_TNS best 51227.2 last 51227.2 rows 230 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvebe696ff-809441 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.1 | last meaningful line 0.3 h ago (71/89 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-1237208 | col_h9_r1__t1 | tt_setup_repair | 2.4 | repair_TNS best 53023.3 last 53023.3 rows 543 | YOUNG: stage 1.0 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-710483 | col_h9_r1__t1 | pregrt_ff_hold | 4.0 | repair_TNS best 148075 last 148075 rows 1 | YOUNG: evidence 1.7 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pvee46d7b8-1192153 | col_h9_r1__t1 | pregrt_ff_hold | 3.9 | repair_TNS best 148075 last 148075 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-52288 | col_h9_r2__t1 | hat_gate_before_TT | 4.3 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvcf44b14c-647194 | col_h9_r2__t1 | tt_setup_repair | 1.1 | repair_TNS best 89497.6 last 89497.6 rows 72 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv09b9967e-881370 | col_h9_r2__t1 | tt_setup_repair | 1.0 | repair_TNS best 96821.7 last 96821.7 rows 91 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pva8c07948-829705 | col_h9_r2__t1 | tt_setup_repair | 1.0 | repair_TNS best 85285 last 85285 rows 40 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvd2454d1a-1083820 | col_h9_r2__t1 | pregrt_ff_hold | 3.9 | repair_TNS best 213821 last 213821 rows 1 | YOUNG: evidence 1.7 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvf57acd2b-3188601 | col_h9_r2__t1 | pregrt_ff_hold | 3.2 | repair_TNS best 108008 last 108008 rows 1 | YOUNG: evidence 1.7 h < 2.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_LP__t2-2873171 | dsdv_slice_lepw_mus_LP__t2 | 5_2_route | 13.5 | drt_violations best 153761 last 153761 rows 1 | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v2e-3938150 | kv3_pv_v2e | tt_setup_repair | 2.9 | repair_Viol best 479 last 479 rows 44 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v3e-812367 | kv3_pv_v3e | 3_3_place_gp | 1.0 | overflow best 0.1946 last 0.1987 rows 39 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-slice_station__t18-1031286 | slice_station__t18 | 5_1_grt | 1.0 | last meaningful line 0.0 h ago (143/143 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-3420069 | slw_st_a_v1 | 2_1_floorplan | 0.1 | last meaningful line 0.0 h ago (1430/1430 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-1832427 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_5_place_dp | 5.1 | last meaningful line 2.3 h ago (96/96 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc8 | eco2-route-2892962 | eco2-route | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | otc-2582444-32729 | 2582444 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc8 | otc-2979358-18018 | 2979358 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-30382 | col_h9_r1__t1 | 5_2_route | 2.5 | drt_violations best 164869 last 164869 rows 1 | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvfb42a1ad-46648 | col_h9_r2__t1 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (227/227 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p2-1865864 | kv3_hg_v1p2 | 3_4_place_resized | 1.6 | last meaningful line 0.1 h ago (339/339 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p4-1899280 | kv3_hg_v1p4 | 3_4_place_resized | 1.6 | last meaningful line 0.0 h ago (55/55 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_Eo-50857 | kv3_hub_Eo | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (437/437 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r8e08b358d-3468761 | kv3_pc_v1 | 3_5_place_dp | 2.9 | last meaningful line 0.1 h ago (165/165 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v2-3912836 | kv3_pv_v2 | tt_setup_repair | 2.7 | repair_TNS best 456779 last 456779 rows 104 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t55-1174182 | ot_s81sl_leaf__t55 | postcts_gate_FF | 2.0 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t14-851099 | serdes__t14 | 3_3_place_gp | 2.2 | overflow best 0.4183 last 0.4183 rows 87 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-sle_sc_v1__cl115da35f-4090688 | sle_sc_v1 | 2_1_floorplan | 0.3 | last meaningful line 0.0 h ago (51/51 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-sle_stm_v1__cl27746664-4104307 | sle_stm_v1 | 1_2_yosys | 0.3 | last meaningful line 0.1 h ago (637/637 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-slice_station__t14-3509792 | slice_station__t14 | 5_3_fillcell | 8.4 | last meaningful line 0.1 h ago (48/48 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-slice_station__t40__clc8fb2c8c-2226152 | slice_station__t40 | 5_3_fillcell | 9.2 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t2-425317 | svc_hi_dsdv_svc_rs__t2 | 3_5_place_dp | 2.3 | last meaningful line 0.3 h ago (67/67 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t2_att-576396 | svc_hi_dsdv_svc_rs__t2_att | 3_5_place_dp | 2.3 | last meaningful line 0.2 h ago (97/97 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | dpkit-cbf_q01_s2-698799 | cbf_q01_s2 | 3_3_place_gp | 0.5 | overflow best 0.1481 last 0.1493 rows 20 | YOUNG: stage 0.3 h < 1 h |  |
| intel1 | dpkit-col_h10_r1__t1__cl95b37463__pvf724da2a-3834196 | col_h10_r1__t1 | pregrt_ff_hold | 6.3 | repair_TNS best 276930 last 276930 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| intel1 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-1604421 | col_h10_r2__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (96/96 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-1401407 | col_h9_r0_p1__t1 | 4_2_tapbal_grt | 3.2 | last meaningful line 0.8 h ago (73/82 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv7c30fd4e-1017983 | col_h9_r2__t1 | 3_3_place_gp | 0.4 | overflow best 0.4695 last 0.4778 rows 14 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pvb7e88dd2-867034 | col_h9_r2__t1 | tt_setup_repair | 1.8 | repair_TNS best 40743.2 last 40743.2 rows 264 | YOUNG: stage 0.7 h < 1 h |  |
| intel1 | dpkit-dsdv_slice_lepw_mu_LP__t2-3560904 | dsdv_slice_lepw_mu_LP__t2 | 5_1_grt | 9.1 | last meaningful line 0.5 h ago (276/1285 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel1 | dpkit-kv3_hub_Wi-3695767 | kv3_hub_Wi | 3_1_place_gp_skip_io | 2.7 | overflow best 0.9656 last 0.9656 rows 3 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-kv3_pv_v6ne-2905601 | kv3_pv_v6ne | 5_2_route | 20.8 | last meaningful line 0.7 h ago (295/296 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel1 | dpkit-sle_hc0__cl05696ed1-1009617 | sle_hc0 | synth_odb_v | 0.4 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-4036357 | sle_hc2 | 5_2_route | 11.9 | last meaningful line 0.2 h ago (282/283 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t44-1566110 | slice_station__t44 | 5_2_route | 3.2 | last meaningful line 0.0 h ago (259/259 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t7__cl362204c4-1900219 | slice_station__t7 | 5_2_route | 2.3 | drt_violations best 4257 last 4257 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| intel1 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3228909 | slw_fe_v1 | 5_2_route | 37.7 | last meaningful line 0.2 h ago (305/306 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| intel1 | dpkit-svc_hi_dsdv_svc_rs__t3-1184006 | svc_hi_dsdv_svc_rs__t3 | 3_4_place_resized | 3.2 | last meaningful line 0.1 h ago (484/484 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-1543812 | svc_hi_dsdv_svc_rs__t3_rs | 3_5_place_dp | 3.2 | last meaningful line 1.8 h ago (83/83 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49636389-1335907 | col_h9_r1__t1 | tt_setup_repair | 3.1 | repair_Violations best 35824 last 35824 rows 4 | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv6c1e320a-909328 | col_h9_r1__t1 | tt_setup_repair | 3.4 | repair_TNS best 13360.4 last 13360.4 rows 121 | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9a5bd576-2452852 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.9 | last meaningful line 0.1 h ago (71/83 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-2707875 | col_h9_r1__t1 | pregrt_ff_hold | 4.9 | repair_TNS best 263529 last 263529 rows 1 | YOUNG: evidence 1.2 h < 2.5 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-809572 | col_h9_r1__t1 | tt_setup_repair | 3.4 | repair_TNS best 9642.76 last 9642.76 rows 160 | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-2708382 | col_h9_r2__t1 | tt_setup_repair_grt | 4.9 | repair_Remaining best 932 last 932 rows 186 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-col_h9_r2__t1__clce45cab5__pvfd79e8b6-2914438 | col_h9_r2__t1 | pregrt_ff_hold | 2.2 | repair_TNS best 83550.7 last 83550.7 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| intel2 | dpkit-serdes__t3-2029422 | serdes__t3 | hat_gate_after_FF | 39.2 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t4-4080296 | svc_hi_dsdv_svc_rs__t4 | 3_5_place_dp | 3.9 | last meaningful line 2.5 h ago (69/69 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t5-4079504 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 3.9 | last meaningful line 2.3 h ago (70/70 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-4088185 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 3.9 | last meaningful line 0.8 h ago (87/87 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-1608501 | col_h10_r1__t1 | 4_2_tapbal_grt | 1.2 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc13 | otc-2061815-2229 | 2061815 | extract | 2.2 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc13 | otc-362510-16187 | 362510 | extract | 0.9 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-327959 | col_h9_r1__t1 | 5_2_route | 32.1 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-3260906 | col_h9_r1__t1 | pregrt_ff_hold | 3.1 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel1 | dpkit-col_h10_r2__t1__cl99efd374__pv4c1f67ff-1991112 | col_h10_r2__t1 | 4_2_tapbal_grt | 1.6 |  | KEEP: col_h10_r2__t1__cl99efd374__pv4c1f67ff	S81-COL-INHERIT	representative (COORD 11- |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv2f87774f-839530 | col_h9_r2__t1 | 3_3_place_gp | 0.5 |  | KEEP: col_h9_r2__t1__clce45cab5__pv2f87774f	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv45d0c698-2983847 | col_h9_r2__t1 | pregrt_ff_hold | 2.2 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-1631533 | col_h10_r1__t1 | 4_2_tapbal_grt | 1.2 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-col_h10_r2__t1__cl99efd374__pv7a8a5452-3977076 | col_h10_r2__t1 | 5_1_grt | 5.3 | repair_TNS best 0 last 0 rows 4 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2700257 | col_h9_r1__t1 | 5_1_grt | 52.2 | repair_TNS best 14965.8 last 14965.8 rows 83 | before-window best 15364.2, window best 14965.8 | PROGRESS: repair_TNS improved 2.6 % in window |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv15cef3f7-2885733 | col_h9_r1__t1 | 4_1_cts | 0.5 | repair_Violations best 0 last 0 rows 13 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-4096960 | col_h9_r1__t1 | 5_2_route | 19.5 | drt_violations best 4966 last 4966 rows 16 | before-window best 20549, window best 4966 | PROGRESS: drt_violations improved 75.8 % in window |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf1445dce-705704 | col_h9_r2__t1 | 5_1_grt | 4.5 | repair_TNS best 0 last 0 rows 4 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc10 | dpkit-dsdv_slice_lepe_mu_LP__t2-2895204 | dsdv_slice_lepe_mu_LP__t2 | 5_1_grt | 9.5 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc10 | dpkit-serdes__t15__cla3d02796-1080181 | serdes__t15 | 4_1_cts | 1.6 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-ot_s81sl_leaf__t68-2261745 | ot_s81sl_leaf__t68 | 5_2_route | 14.8 | drt_violations best 3371 last 3371 rows 17 | before-window best 105140, window best 3371 | PROGRESS: drt_violations improved 96.8 % in window |  |
| epyc13 | dpkit-serdes__t3-1274369 | serdes__t3 | pregrt_ff_hold | 2.6 | repair_Violations best 0 last 0 rows 13 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-410332 | slw_st_a_v1 | 5_2_route | 25.1 | drt_violations best 3 last 3 rows 51 | before-window best 7, window best 3 | PROGRESS: drt_violations improved 57.1 % in window |  |
| epyc2 | dpkit-col_h9_r0_p6__t1__pv0012ba28-11421 | col_h9_r0_p6__t1 | pregrt_ff_hold | 4.7 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-2427730 | col_h9_r1__t1 | 5_2_route | 16.7 | drt_violations best 10857 last 10857 rows 9 | before-window best 177978, window best 10857 | PROGRESS: drt_violations improved 93.9 % in window |  |
| epyc2 | dpkit-kv3_hgi_v3-1528628 | kv3_hgi_v3 | 5_2_route | 21.2 | drt_violations best 106385 last 106385 rows 4 | before-window best 328017, window best 106385 | PROGRESS: drt_violations improved 67.6 % in window |  |
| epyc2 | dpkit-kv3_sys_c-936385 | kv3_sys_c | 5_2_route | 15.9 | drt_violations best 5 last 5 rows 45 | before-window best 2511, window best 5 | PROGRESS: drt_violations improved 99.8 % in window |  |
| epyc7 | dpkit-kv3_pv_v1e-675670 | kv3_pv_v1e | tt_setup_repair | 3.5 | repair_TNS best 0 last 0 rows 722 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | dpkit-serdes__t13-2494580 | serdes__t13 | 5_2_route | 16.3 | drt_violations best 4 last 4 rows 36 | before-window best 155620, window best 4 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc8 | dpkit-slice_station__t28-1389829 | slice_station__t28 | 5_2_route | 3.8 | drt_violations best 0 last 0 rows 5 | PROGRESS: drt_violations reached 0 |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2475521 | col_h9_r0_p2__t1 | 5_2_route | 44.9 | drt_violations best 7479 last 7479 rows 13 | before-window best 25407, window best 7479 | PROGRESS: drt_violations improved 70.6 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pvb2dac3cf-744279 | col_h9_r1__t1 | 4_2_tapbal_grt | 2.2 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv4754d912-1368230 | col_h9_r2__t1 | 4_2_tapbal_grt | 1.9 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-kv3_hub_Ei-3063846 | kv3_hub_Ei | tt_setup_repair_grt | 8.6 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-kv3_pv_v4e-3184690 | kv3_pv_v4e | pregrt_ff_hold | 5.7 | repair_Violations best 0 last 0 rows 34 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-ot_s81sl_leaf__t11-3275341 | ot_s81sl_leaf__t11 | 5_2_route | 16.3 | drt_violations best 6829 last 6829 rows 16 | before-window best 53696, window best 6829 | PROGRESS: drt_violations improved 87.3 % in window |  |
| intel1 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-4131195 | sle_st_a_v2 | 5_2_route | 24.7 | drt_violations best 3181 last 3181 rows 16 | before-window best 6780, window best 3181 | PROGRESS: drt_violations improved 53.1 % in window |  |
| intel2 | dpkit-kv3_pv_v7-1642431 | kv3_pv_v7 | 5_2_route | 28.9 | drt_violations best 298437 last 298437 rows 2 | before-window best 593441, window best 298437 | PROGRESS: drt_violations improved 49.7 % in window |  |
| intel2 | dpkit-serdes__t12-1999825 | serdes__t12 | 5_2_route | 39.2 | drt_violations best 4307 last 17043 rows 18 | before-window best 4560, window best 4307 | PROGRESS: drt_violations improved 5.5 % in window |  |
