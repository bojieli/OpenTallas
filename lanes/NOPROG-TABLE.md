# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-03 08:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 13, 'UNSIGNABLE': 1, 'GRT-LABEL': 7, 'YOUNG': 186, 'NO-DATA': 11, 'KEEP': 7, 'EXCLUDED': 1, 'PROGRESS': 29}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv534ef85e-726349 | col_h9_r1__t1 | pregrt_ff_hold | 5.0 | repair_TNS best 179482 last 179482 rows 1 | before-window best 179482, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc22584f3-726936 | col_h9_r1__t1 | pregrt_ff_hold | 5.0 | repair_TNS best 179482 last 179482 rows 1 | before-window best 179482, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc7 | dpkit-kv3_sys_c-97107 | kv3_sys_c | 5_2_route | 25.9 | drt_violations best 3 last 3 rows 51 | before-window best 3, window best 3 | NO-PROGRESS: drt_violations best 3 vs 3 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (K6-KVOTHER decides; nev |
| epyc7 | drdfull_u1_kv_c0d7_drt | drdfull_u1_kv_c0d7_drt | drt | 36.1 | last meaningful line 20.0 h ago (1421/1421 lines) | NO-PROGRESS: no new non-iteration log line for 20.0 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-138317 | col_h10_r0_p1__t1 | 5_1_grt | 49.5 | grt rounds 8 overflow 15:8129 -> 20:7563 -> 25:7290 -> 30:4352 -> 35:4047 -> 40:4454 | UNSIGNABLE: GRT overflow flat: overflow 4047 at iteration 35 -> 4454 at iteration 40: flat f | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 45.8 | drt_violations best 5 last 5 rows 42 | before-window best 5, window best - | NO-PROGRESS: no new drt_violations row in 6 h | REPORT-ONLY: lane-own kit (S81-COLROUTE-HOPS decid |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pv3b9ba75c-516771 | col_h9_r1__t1 | pregrt_ff_hold | 4.4 | repair_TNS best 72250.3 last 72250.3 rows 1 | before-window best 72250.3, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 35.9 | last meaningful line 11.4 h ago (1516/1516 lines) | NO-PROGRESS: no new non-iteration log line for 11.4 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | STATUS | 54.5 | last meaningful line 23.8 h ago (9/9 lines) | NO-PROGRESS: no new non-iteration log line for 23.8 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel2 | dpkit-serdes__t15__cla3d02796-1974965 | serdes__t15 | 5_1_grt | 39.7 | last meaningful line 13.5 h ago (288/1351 lines) | NO-PROGRESS: no new non-iteration log line for 13.5 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 39.7 | last meaningful line 33.9 h ago (281/1362 lines) | NO-PROGRESS: no new non-iteration log line for 33.9 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 39.6 | last meaningful line 33.2 h ago (282/1348 lines) | NO-PROGRESS: no new non-iteration log line for 33.2 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-3121679 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 42.7 | last meaningful line 20.4 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.4 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-3797706 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 42.6 | last meaningful line 20.4 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.4 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-kv3_hg_v1p3__r81da466fe-585628 | kv3_hg_v1p3__r81da466fe | 5_1_grt | 8.5 | grt rounds 2 overflow 5:73412 -> 10:49154 | GRT-LABEL: DESIGN-FAIL: overflow 49154 at round 10 > 1000 |  |
| epyc10 | dpkit-kv3_pv_v5ne-2045778 | kv3_pv_v5ne | 5_1_grt | 18.6 | grt rounds 2 overflow 5:63495 -> 10:43361 | GRT-LABEL: DESIGN-FAIL: overflow 43361 at round 10 > 1000 |  |
| epyc2 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-2310915 | col_h9_r0_p3__t1 | 5_1_grt | 17.3 | grt rounds 5 overflow 5:109062 -> 10:8010 -> 15:6250 -> 20:5918 -> 25:5631 | GRT-LABEL: DESIGN-FAIL: overflow 8010 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hgi_v7-998573 | kv3_hgi_v7 | 5_1_grt | 5.1 | grt rounds 2 overflow 5:47073 -> 10:41220 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc2 | dpkit-serdes__t13-1541515 | serdes__t13 | 5_1_grt | 46.3 | grt rounds 10 overflow 25:6642 -> 30:3444 -> 35:2699 -> 40:2867 -> 45:2466 -> 50:2367 | GRT-LABEL: DESIGN-FAIL: overflow 13274 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg-813878 | kv3_hg | 5_1_grt | 24.0 | grt rounds 2 overflow 5:53021 -> 10:42659 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-kv3_hgi_v1__cl141fc26e-947855 | kv3_hgi_v1 | 5_1_grt | 2.6 | grt rounds 2 overflow 5:42293 -> 10:42296 | GRT-LABEL: DESIGN-FAIL: overflow 42296 at round 10 > 1000 |  |
| epyc10 | dpkit-cbn_q01__cldd6ea846-3345068 | cbn_q01 | 3_4_place_resized | 0.7 | last meaningful line 0.1 h ago (30/30 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-cbx_q10__cl94a12200_h-3991063 | cbx_q10 | 3_3_place_gp | 0.3 | overflow best 0.2589 last 0.2627 rows 32 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv86f5e3b9-315955 | col_h10_r1__t1 | 5_1_grt | 19.8 | last meaningful line 2.3 h ago (1285/2325 lines) | YOUNG: evidence 2.6 h < 6 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-1631533 | col_h10_r1__t1 | tt_setup_repair | 1.7 | repair_TNS best 8099.58 last 8099.58 rows 239 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pvf724da2a-2006177 | col_h10_r1__t1 | pregrt_ff_hold | 4.1 | repair_TNS best 267465 last 267465 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc10 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv16277ca6-2136926 | col_h10_r2__t1 | pregrt_ff_hold | 1.4 | repair_TNS best 62183.6 last 62183.6 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-col_h10_r2__t1__cl99efd374__pv7a8a5452-3977076 | col_h10_r2__t1 | hat_gate_before_TT | 5.8 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvb22875c0-2606820 | col_h9_r0_p5__t1 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (7274/7274 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bab1162-1700419 | col_h9_r1__t1 | pregrt_ff_hold | 4.3 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: evidence 1.3 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv15cef3f7-2885733 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.0 | last meaningful line 0.0 h ago (97/97 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49f0ba38-2300748 | col_h9_r1__t1 | tt_setup_repair | 1.4 | repair_Remaining best 135527 last 135527 rows 29 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pva2370bfd-88689 | col_h9_r1__t1 | 3_3_place_gp | 0.1 | overflow best 0.296 last 0.296 rows 33 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-2142967 | col_h9_r1__t1 | tt_setup_repair | 1.4 | repair_TNS best 195820 last 195820 rows 9 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-3929662 | col_h9_r1__t1 | pregrt_ff_hold | 2.9 | repair_TNS best 81233.5 last 81233.5 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc10 | dpkit-col_h9_r2__t1__cl87f3ff59-2904112 | col_h9_r2__t1 | tt_setup_repair | 1.0 | repair_TNS best 17819.1 last 17819.1 rows 104 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-2123486 | col_h9_r2__t1 | 5_1_grt | 4.0 | repair_TNS best 13.42 last 13.42 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf0595d0f-805643 | col_h9_r2__t1 | 5_1_grt | 5.0 | last meaningful line 0.1 h ago (2318/3329 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf1445dce-705704 | col_h9_r2__t1 | hat_gate_before_TT | 5.0 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf1445dce-781830 | col_h9_r2__t1 | tt_setup_measure_grt | 5.0 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4-2900722 | col_h9_r2__t1 | tt_setup_repair | 1.0 | repair_TNS best 40829.5 last 40829.5 rows 63 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv2833ee2b-1157907 | col_h9_r2__t1 | 5_1_grt | 4.7 | last meaningful line 0.2 h ago (2316/3456 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv31e47bd5-735550 | col_h9_r2__t1 | 5_1_grt | 5.0 | last meaningful line 0.1 h ago (3534/3608 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepe_mu_LP__t2-2895204 | dsdv_slice_lepe_mu_LP__t2 | 5_1_grt | 10.0 | last meaningful line 0.0 h ago (2866/2878 lines) | YOUNG: evidence 1.1 h < 6 h |  |
| epyc10 | dpkit-kv3_hgi_v2__cl2862d491-3894620 | kv3_hgi_v2 | 3_3_place_gp | 0.4 | last meaningful line 0.0 h ago (342/342 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v4-1189914 | kv3_pv_v4 | pregrt_ff_hold | 4.7 | repair_TNS best 90861 last 90861 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc10 | dpkit-native59-2520684 | native59 | 3_3_place_gp | 1.2 | overflow best 0.0998 last 0.0998 rows 45 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-serdes__t16-1147578 | serdes__t16 | tt_setup_repair_grt | 2.0 | last meaningful line 0.0 h ago (717/717 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | dpkit-sle_fw_v2__cl69f5e854-2560110 | sle_fw_v2 | 3_5_place_dp | 1.2 | last meaningful line 0.1 h ago (132/132 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t25-3414621 | slice_station__t25 | 5_2_route | 6.2 | drt_violations best 49250 last 49250 rows 1 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc10 | dpkit-slw_hc2__cla3497502__cl16607c7a-2507448 | slw_hc2 | 3_3_place_gp | 1.3 | last meaningful line 0.1 h ago (72/72 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | eco2-base-1401367 | eco2-base | signoff | 1.9 | last meaningful line 1.8 h ago (2/2 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | eco2-fin-278208 | eco2-fin | 6_1_fill | 0.0 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-241971-14179 | 241971 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | ap-ageom-kw-kv3-pc-v1--cl7f648944--r8e08b358d-dump-3139512 | kv3-pc-v1--cl7f648944--r8e08b358d-dump | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-col_h10_r1__t1__cl95b37463__pva3a8bfd1-3020155 | col_h10_r1__t1 | pregrt_ff_hold | 2.2 | repair_TNS best 109713 last 109713 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-col_h10_r2__t1__cl8b686b3e-243125 | col_h10_r2__t1 | pregrt_ff_hold | 1.4 | repair_TNS best 59220.3 last 59220.3 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pva2e3974f-1976070 | col_h9_r0_p1__t1 | 5_2_route | 26.9 | last meaningful line 0.2 h ago (1298/1299 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2864163 | col_h9_r0_p2__t1 | 5_2_route | 26.5 | drt_violations best 184221 last 184221 rows 1 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-1629728 | col_h9_r0_p2__t1 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (6939/6939 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv11b73b67-1690860 | col_h9_r0_p2__t1 | 3_4_place_resized | 0.7 | last meaningful line 0.0 h ago (53/53 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv4cfde03b-945883 | col_h9_r0_p3__t1 | 4_2_tapbal_grt | 1.1 | last meaningful line 0.0 h ago (72/76 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11dcdcd2-1361991 | col_h9_r1__t1 | pregrt_ff_hold | 3.0 | repair_TNS best 176448 last 176448 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv88891f20-2310384 | col_h9_r1__t1 | 3_3_place_gp | 0.4 | overflow best 0.5237 last 0.5237 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pvafa6f454-3012287 | col_h9_r1__t1 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (237/237 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pve0bffaf8-3684663 | col_h9_r2__t1 | pregrt_ff_hold | 4.1 | repair_TNS best 53969.6 last 53969.6 rows 1 | YOUNG: evidence 1.9 h < 2.5 h |  |
| epyc13 | dpkit-coll_ft__cla4a25d77-2644126 | coll_ft | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (1800/1800 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hgi_v2__cle0015330-4189682 | kv3_hgi_v2 | 5_2_route | 9.2 | drt_violations best 85141 last 85141 rows 2 | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_io_cor-3913409 | kv3_io_cor | generate_abstract | 9.4 | last meaningful line 0.1 h ago (45/45 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t74-2224321 | ot_s81sl_leaf__t74 | 3_3_place_gp | 0.4 | last meaningful line 0.2 h ago (141/141 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t74-2311043 | ot_s81sl_leaf__t74 | 3_3_place_gp | 0.4 | last meaningful line 0.1 h ago (141/141 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-serdes__t3-1274369 | serdes__t3 | 5_1_grt | 3.1 | last meaningful line 0.0 h ago (282/283 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-sle_fw_v1__cl9d029624-2316652 | sle_fw_v1 | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-3116503 | sle_hc0 | 1_1_yosys_canonicalize | 0.0 | last meaningful line 0.0 h ago (150/150 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-843000 | sle_hc0 | 3_4_place_resized | 1.2 | repair_Remaining best 203806 last 203806 rows 165 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-slw_st_a_v2__cl9f076a5c-2221438 | slw_st_a_v2 | 3_4_place_resized | 0.4 | repair_Remaining best 57930 last 57930 rows 37 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | eco2-fin-2486628 | eco2-fin | 6_1_fill | 0.3 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-2847212-30045 | 2847212 | parent | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3145668-3716 | 3145668 | run | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-4176334-24966 | 4176334 | merged_0 | 1.6 | last meaningful line 0.0 h ago (880/880 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-4182546-7820 | 4182546 | merged_21 | 1.6 | last meaningful line -0.0 h ago (194/194 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-486861-19938 | 486861 | extract | 1.3 | last meaningful line 1.3 h ago (1/1 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | otc-948860-28176 | 948860 | macros_only.clip | 1.1 |  | NO-DATA: empty log |  |
| epyc13 | otc-966985-5741 | 966985 | macros_only.clip | 1.1 |  | NO-DATA: empty log |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv1a6ec9c2-1010198 | col_h10_r1__t1 | 4_2_tapbal_grt | 3.4 | last meaningful line 2.5 h ago (70/119 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pve28d14fa-2853726 | col_h10_r1__t1 | pregrt_ff_hold | 2.7 | repair_TNS best 132111 last 132111 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pve183b536-1975370 | col_h9_r0_p2__t1 | 2_1_floorplan | 0.1 | repair_Viol best 3023 last 3023 rows 199 | YOUNG: stage 0.0 h < 1 h |  |
| epyc2 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv5752c4ff-898228 | col_h9_r0_p2__t1 | 3_3_place_gp | 0.4 | overflow best 0.478 last 0.478 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-col_h9_r0_p5__t1__pvc93af856-1759213 | col_h9_r0_p5__t1 | 2_1_floorplan | 0.1 | repair_Viol best 3023 last 3023 rows 1059 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-1143912 | col_h9_r0_p5__t1 | pregrt_ff_hold | 3.3 | repair_TNS best 172405 last 172405 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-col_h9_r0_p6__t1__pv0012ba28-11421 | col_h9_r0_p6__t1 | 5_1_grt | 5.2 | last meaningful line 0.2 h ago (1283/2288 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2cabd9a9-4090029 | col_h9_r1__t1 | tt_setup_repair | 2.3 | repair_TNS best 24096.9 last 24096.9 rows 534 | YOUNG: stage 1.0 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-2047042 | col_h9_r1__t1 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (98/98 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv47efee8f-4098698 | col_h9_r1__t1 | tt_setup_repair | 2.3 | repair_TNS best 24096.9 last 24096.9 rows 516 | YOUNG: stage 0.9 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv58f6356d-1950334 | col_h9_r1__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (182/182 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9c5966b7-3535011 | col_h9_r1__t1 | tt_setup_repair | 2.5 | repair_TNS best 7067.16 last 7067.16 rows 71 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvbb600efe-2645271 | col_h9_r1__t1 | tt_setup_repair | 2.8 | repair_TNS best 24096.9 last 24096.9 rows 570 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv6a2b031b-1982091 | col_h9_r2__t1 | 2_1_floorplan | 0.1 | repair_Viol best 2770 last 2770 rows 704 | YOUNG: stage 0.0 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv8d57997d-2865629 | col_h9_r2__t1 | pregrt_ff_hold | 2.7 | repair_TNS best 106942 last 106942 rows 1 | YOUNG: evidence 1.3 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvfef7c177-3324814 | col_h9_r2__t1 | pregrt_ff_hold | 2.6 | repair_TNS best 132581 last 132581 rows 1 | YOUNG: stage 1.0 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv467913cc-2658298 | col_h9_r2__t1 | pregrt_ff_hold | 2.8 | repair_TNS best 232447 last 232447 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv6827937d-1937169 | col_h9_r2__t1 | 2_1_floorplan | 0.1 | repair_Viol best 2770 last 2770 rows 956 | YOUNG: stage 0.0 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv843b0fff-2672365 | col_h9_r2__t1 | pregrt_ff_hold | 2.8 | repair_TNS best 108008 last 108008 rows 1 | YOUNG: stage 1.0 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pva119e808-2879524 | col_h9_r2__t1 | pregrt_ff_hold | 2.7 | repair_TNS best 162002 last 162002 rows 1 | YOUNG: evidence 1.0 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-23327 | col_h9_r2__t1 | tt_setup_repair_grt | 5.2 | last meaningful line 0.0 h ago (1045/1045 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pve171243a-2892490 | col_h9_r2__t1 | pregrt_ff_hold | 2.7 | repair_TNS best 108008 last 108008 rows 1 | YOUNG: evidence 1.3 h < 2.5 h |  |
| epyc2 | dpkit-hd_ctl_n-395869 | hd_ctl_n | 5_1_grt | 0.6 | last meaningful line 0.0 h ago (135/135 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-hd_lep0N_w-812154 | hd_lep0N_w | 4_2_tapbal_grt | 0.5 | last meaningful line 0.0 h ago (56/59 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-hd_spn_end-1747880 | hd_spn_end | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (3218/3218 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hg_v1__r88f4bfb40-1022862 | kv3_hg_v1__r88f4bfb40 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (7413/7413 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hg_v1p3__r838481cd7-873146 | kv3_hg_v1p3__r838481cd7 | 5_1_grt | 5.1 | last meaningful line 0.5 h ago (318/1323 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hg_v1p6-892572 | kv3_hg_v1p6 | 5_1_grt | 5.1 | last meaningful line 0.3 h ago (318/1322 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hgi_v1__cl141fc26e-669045 | kv3_hgi_v1 | tt_setup_repair_grt | 7.9 | repair_Remaining best 955 last 955 rows 272 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-kv3_pv_v12-999263 | kv3_pv_v12 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.8056 last 0.8222 rows 19 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-kv3_pv_v12e-1086962 | kv3_pv_v12e | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (179/179 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v2n-1055987 | kv3_pv_v2n | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (115/115 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v3-180405 | kv3_pv_v3 | 4_1_cts | 2.2 | last meaningful line 0.0 h ago (10878/10878 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v3n-671435 | kv3_pv_v3n | pregrt_ff_hold | 7.9 | repair_TNS best 39905.8 last 39905.8 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc2 | dpkit-kv3_pv_v7e-3962801 | kv3_pv_v7e | tt_setup_repair | 5.3 | last meaningful line 0.0 h ago (465/465 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v8e-1754690 | kv3_pv_v8e | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (63/63 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-serdes__t1__clfe1f0815-460888 | serdes__t1 | 5_2_route | 8.0 | last meaningful line 0.4 h ago (300/301 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t29__cl2e5c855a-169391 | slice_station__t29 | 5_2_route | 2.2 | last meaningful line 0.0 h ago (120/120 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t29__clc7772371-3748884 | slice_station__t29 | 5_2_route | 2.4 | last meaningful line 0.1 h ago (259/260 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t30__cl1653104c-1913828 | slice_station__t30 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (1229/1229 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t40__cl1ea9de02-2791879 | slice_station__t40 | postcts_gate_FF | 2.8 | last meaningful line 0.0 h ago (907/907 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t42__cl4bd1432c-1010585 | slice_station__t42 | 5_2_route | 3.4 | last meaningful line 0.1 h ago (255/256 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t43-3137237 | slice_station__t43 | abstract_exact | 10.4 | last meaningful line 0.1 h ago (6/6 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-slw_fw_v3-3344293 | slw_fw_v3 | 3_5_place_dp | 1.1 | last meaningful line 0.0 h ago (100/100 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-slw_su_l1__clcc9d0155-1779502 | slw_su_l1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (5413/5413 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2521983 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_5_place_dp | 2.9 | last meaningful line 0.1 h ago (86/86 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | dpkit-svc_lo_dsdv_svc_rs__t1-2100168 | svc_lo_dsdv_svc_rs__t1 | 1_1_yosys_canonicalize | 0.0 | last meaningful line -0.0 h ago (541/541 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | otc-1896001-21380 | 1896001 | parent | 0.1 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | otc-3710316-9349 | 3710316 | shorts | 0.9 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-2742140 | col_h9_r0_p2__t1 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.8356 last 0.8356 rows 9 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v1-325025 | kv3_pv_v1 | postcts_gate_FF | 25.7 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v6-2206621 | kv3_pv_v6 | 3_3_place_gp | 0.8 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t13-2494580 | serdes__t13 | 5_3_fillcell | 16.8 | last meaningful line 0.1 h ago (36/36 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t1-1590704 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 3.4 | last meaningful line 0.5 h ago (96/96 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | otc-1298672-17754 | 1298672 | signoff | 1.3 | last meaningful line 1.3 h ago (3/3 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | otc-3535851-21203 | 3535851 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | so_3366183_ff_69211 | so_3366183_ff_69211 | signoff | 0.1 |  | NO-DATA: empty log |  |
| epyc7 | so_3366183_tt_69211 | so_3366183_tt_69211 | signoff | 0.1 |  | NO-DATA: empty log |  |
| epyc8 | dpkit-cbf_q01-4028045 | cbf_q01 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (29/29 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-3769644 | col_h10_r0_p1__t1 | 2_1_floorplan | 0.3 | repair_Viol best 3306 last 3306 rows 1145 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-3817634 | col_h10_r0_p1__t1 | 2_1_floorplan | 0.2 | repair_Viol best 3306 last 3306 rows 1206 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-col_h10_r0_p4__t1__pvc9270d09-1498225 | col_h10_r0_p4__t1 | pregrt_ff_hold | 4.0 | repair_TNS best 107376 last 107376 rows 1 | YOUNG: evidence 1.8 h < 2.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv6a7ae122-1002037 | col_h10_r1__t1 | pregrt_ff_hold | 4.2 | repair_TNS best 219231 last 219231 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r0_p1__t1__pvf9acce4c-262771 | col_h9_r0_p1__t1 | 5_2_route | 26.1 | drt_violations best 362482 last 362482 rows 1 | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b-1185447 | col_h9_r0_p3__t1 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (6457/6457 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvc6e5797f-3119829 | col_h9_r0_p5__t1 | pregrt_ff_hold | 3.5 | repair_TNS best 121200 last 121200 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv637e5d47-835135 | col_h9_r1__t1 | pregrt_ff_hold | 4.2 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: evidence 1.3 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9a5bd576-1225168 | col_h9_r1__t1 | tt_setup_repair | 2.7 | repair_TNS best 20482.6 last 20482.6 rows 11 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvcb813ee7-379515 | col_h9_r1__t1 | pregrt_ff_hold | 2.9 | repair_TNS best 172512 last 172512 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-771441 | col_h9_r1__t1 | tt_setup_repair | 2.8 | repair_TNS best 29410.3 last 29410.3 rows 376 | YOUNG: stage 0.8 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-1237208 | col_h9_r1__t1 | tt_setup_repair | 2.7 | repair_TNS best 50828.6 last 50828.6 rows 689 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-710483 | col_h9_r1__t1 | pregrt_ff_hold | 4.3 | repair_TNS best 148075 last 148075 rows 1 | YOUNG: evidence 2.0 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pvee46d7b8-1192153 | col_h9_r1__t1 | pregrt_ff_hold | 4.1 | repair_TNS best 148075 last 148075 rows 1 | YOUNG: evidence 1.8 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-52288 | col_h9_r2__t1 | 5_1_grt | 4.5 | last meaningful line 0.0 h ago (1169/1169 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvcf44b14c-647194 | col_h9_r2__t1 | tt_setup_repair | 1.4 | repair_TNS best 36083.8 last 36083.8 rows 249 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv09b9967e-881370 | col_h9_r2__t1 | tt_setup_repair | 1.3 | repair_TNS best 36588.8 last 36588.8 rows 270 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pva8c07948-829705 | col_h9_r2__t1 | tt_setup_repair | 1.3 | repair_TNS best 22695.1 last 22695.1 rows 215 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvd2454d1a-1083820 | col_h9_r2__t1 | pregrt_ff_hold | 4.1 | repair_TNS best 213821 last 213821 rows 1 | YOUNG: evidence 2.0 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pve0486b40-4118604 | col_h9_r2__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (406/406 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvf57acd2b-3188601 | col_h9_r2__t1 | pregrt_ff_hold | 3.4 | repair_TNS best 11527.3 last 11527.3 rows 1 | YOUNG: evidence 1.9 h < 2.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_LP__t2-2873171 | dsdv_slice_lepw_mus_LP__t2 | 5_2_route | 13.8 | drt_violations best 153761 last 153761 rows 1 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v2e-3938150 | kv3_pv_v2e | tt_setup_measure | 3.1 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v3e-812367 | kv3_pv_v3e | 3_4_place_resized | 1.3 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t30-4179937 | ot_s81sl_leaf__t30 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (141/141 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t28-1389829 | slice_station__t28 | 6_report | 4.1 | last meaningful line 0.0 h ago (151/151 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-3420069 | slw_st_a_v1 | 3_3_place_gp | 0.4 | overflow best 0.0983 last 0.0983 rows 45 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-1832427 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_5_place_dp | 5.4 | last meaningful line 2.5 h ago (96/96 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc8 | eco2-route-2892962 | eco2-route | - | 0.6 |  | NO-DATA: no log found |  |
| epyc8 | otc-268895-28410 | 268895 | gen_lint_yosys | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-2979358-18018 | 2979358 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-30382 | col_h9_r1__t1 | 5_2_route | 3.0 | drt_violations best 164869 last 164869 rows 1 | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pvb2dac3cf-744279 | col_h9_r1__t1 | tt_setup_repair | 2.7 | repair_TNS best 63653.6 last 63653.6 rows 192 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv4754d912-1368230 | col_h9_r2__t1 | tt_setup_repair | 2.4 | repair_TNS best 5727.81 last 5727.81 rows 196 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvfb42a1ad-46648 | col_h9_r2__t1 | 3_3_place_gp | 0.6 | overflow best 0.3968 last 0.4147 rows 21 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-kv3_hg_v1p4-1899280 | kv3_hg_v1p4 | 3_5_place_dp | 2.1 | last meaningful line 0.1 h ago (151/151 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_Ei-3063846 | kv3_hub_Ei | hat_gate_before_TT | 9.1 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_Eo-50857 | kv3_hub_Eo | 2_3_floorplan_tapcell | 0.6 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v2-3912836 | kv3_pv_v2 | tt_setup_repair | 3.2 | repair_TNS best 339304 last 339304 rows 262 | YOUNG: stage 1.0 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v4e-3184690 | kv3_pv_v4e | 5_1_grt | 6.2 | last meaningful line 0.0 h ago (283/285 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t55-1174182 | ot_s81sl_leaf__t55 | postcts_gate_FF | 2.5 | last meaningful line 0.3 h ago (52627/52627 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t14-851099 | serdes__t14 | 3_4_place_resized | 2.7 | last meaningful line 0.1 h ago (373/373 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-sle_sc_v1__cl115da35f-4090688 | sle_sc_v1 | 3_1_place_gp_skip_io | 0.8 | overflow best 0.1839 last 0.1839 rows 41 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-sle_stm_v1__cl27746664-4104307 | sle_stm_v1 | 2_4_floorplan_pdn | 0.8 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-slice_station__t14-3509792 | slice_station__t14 | 6_report | 8.9 | last meaningful line 0.3 h ago (40/40 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-slice_station__t40__clc8fb2c8c-2226152 | slice_station__t40 | 5_3_fillcell | 9.7 | last meaningful line 0.3 h ago (43/43 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t2-425317 | svc_hi_dsdv_svc_rs__t2 | 3_5_place_dp | 2.8 | last meaningful line 0.0 h ago (150/150 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t2_att-576396 | svc_hi_dsdv_svc_rs__t2_att | 3_5_place_dp | 2.8 | last meaningful line 0.5 h ago (97/97 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | otc-1081148-31465 | 1081148 | - | 0.1 |  | NO-DATA: no log found |  |
| intel1 | dpkit-cbf_q01_s2-698799 | cbf_q01_s2 | 3_5_place_dp | 1.0 | last meaningful line 0.0 h ago (143/143 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r1__t1__cl95b37463__pvf724da2a-3834196 | col_h10_r1__t1 | pregrt_ff_hold | 6.8 | repair_TNS best 276930 last 276930 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| intel1 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-1604421 | col_h10_r2__t1 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (3672/3672 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p3__t1__cl31d0dc4b-2544740 | col_h9_r0_p3__t1 | 1_synth | 0.1 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4bd36c74-2362232 | col_h9_r1__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (349/349 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pvb7e88dd2-867034 | col_h9_r2__t1 | tt_setup_repair | 2.3 | last meaningful line 0.0 h ago (788/788 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel1 | dpkit-kv3_hub_Wi-3695767 | kv3_hub_Wi | 3_1_place_gp_skip_io | 3.2 | overflow best 0.1834 last 0.1928 rows 45 | YOUNG: stage 0.6 h < 1 h |  |
| intel1 | dpkit-kv3_pv_v4ne-3138367 | kv3_pv_v4ne | tt_setup_repair_grt | 22.3 | repair_Violations best 174 last 202 rows 11 | YOUNG: stage 0.3 h < 1 h |  |
| intel1 | dpkit-kv3_pv_v6ne-2905601 | kv3_pv_v6ne | 5_2_route | 21.3 | last meaningful line 0.7 h ago (297/298 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| intel1 | dpkit-ot_s81sl_leaf__t75-2445878 | ot_s81sl_leaf__t75 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (1064/1064 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-sle_hc0__cl05696ed1-1009617 | sle_hc0 | 3_3_place_gp | 0.9 | overflow best 0.0995 last 0.0995 rows 51 | YOUNG: stage 0.4 h < 1 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-4036357 | sle_hc2 | 5_2_route | 12.4 | drt_violations best 91472 last 91472 rows 1 | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t44-1566110 | slice_station__t44 | 5_2_route | 3.7 | last meaningful line 0.2 h ago (266/267 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t7__cl362204c4-1900219 | slice_station__t7 | 5_2_route | 2.8 | drt_violations best 4257 last 4257 rows 1 | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel1 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3228909 | slw_fe_v1 | 5_2_route | 38.2 | last meaningful line 0.7 h ago (305/306 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| intel1 | dpkit-svc_hi_dsdv_svc_rs__t3-1184006 | svc_hi_dsdv_svc_rs__t3 | 3_5_place_dp | 3.7 | last meaningful line 0.1 h ago (86/86 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-1543812 | svc_hi_dsdv_svc_rs__t3_rs | 3_5_place_dp | 3.7 | last meaningful line 2.3 h ago (83/83 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49636389-1335907 | col_h9_r1__t1 | pregrt_ff_hold | 3.6 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv6c1e320a-909328 | col_h9_r1__t1 | pregrt_ff_hold | 3.9 | repair_TNS best 263529 last 263529 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-2707875 | col_h9_r1__t1 | pregrt_ff_hold | 5.4 | repair_TNS best 263529 last 263529 rows 1 | YOUNG: evidence 1.7 h < 2.5 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-809572 | col_h9_r1__t1 | pregrt_ff_hold | 3.9 | repair_TNS best 263529 last 263529 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| intel2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-2708382 | col_h9_r2__t1 | 5_1_grt | 5.4 | repair_Remaining best 24932 last 24932 rows 162 | YOUNG: stage 0.4 h < 1 h |  |
| intel2 | dpkit-col_h9_r2__t1__clce45cab5__pvfd79e8b6-2914438 | col_h9_r2__t1 | pregrt_ff_hold | 2.7 | repair_TNS best 83550.7 last 83550.7 rows 1 | YOUNG: evidence 1.2 h < 2.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t4-4080296 | svc_hi_dsdv_svc_rs__t4 | 3_5_place_dp | 4.4 | last meaningful line 3.0 h ago (69/69 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t5-4079504 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 4.4 | last meaningful line 2.8 h ago (70/70 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-4088185 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 4.4 | last meaningful line 1.3 h ago (87/87 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-1608501 | col_h10_r1__t1 | tt_setup_repair | 1.7 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc13 | dpkit-hd_lep0N-2915982 | hd_lep0N | 1_2_yosys | 0.1 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc13 | otc-2656869-3919 | 2656869 | parent | 0.2 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc13 | otc-362510-16187 | 362510 | extract | 1.4 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-327959 | col_h9_r1__t1 | 5_2_route | 32.6 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-3260906 | col_h9_r1__t1 | pregrt_ff_hold | 3.4 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel1 | dpkit-col_h10_r2__t1__cl99efd374__pv4c1f67ff-1991112 | col_h10_r2__t1 | tt_setup_repair | 2.1 |  | KEEP: col_h10_r2__t1__cl99efd374__pv4c1f67ff	S81-COL-INHERIT	representative (COORD 11- |  |
| intel2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv45d0c698-2983847 | col_h9_r2__t1 | pregrt_ff_hold | 2.7 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2700257 | col_h9_r1__t1 | 5_1_grt | 52.7 | repair_TNS best 14728.1 last 14728.1 rows 88 | before-window best 15364.2, window best 14728.1 | PROGRESS: repair_TNS improved 4.1 % in window |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-4096960 | col_h9_r1__t1 | 5_2_route | 20.0 | drt_violations best 4779 last 4779 rows 17 | before-window best 16671, window best 4779 | PROGRESS: drt_violations improved 71.3 % in window |  |
| epyc10 | dpkit-serdes__t15__cla3d02796-1080181 | serdes__t15 | 4_1_cts | 2.1 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-serdes__t4-75012 | serdes__t4 | 5_1_grt | 2.7 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc13 | dpkit-ot_s81sl_leaf__t68-2261745 | ot_s81sl_leaf__t68 | 5_2_route | 15.3 | drt_violations best 3371 last 11594 rows 18 | before-window best 19189, window best 3371 | PROGRESS: drt_violations improved 82.4 % in window |  |
| epyc13 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-410332 | slw_st_a_v1 | 5_2_route | 25.6 | drt_violations best 3 last 3 rows 51 | before-window best 7, window best 3 | PROGRESS: drt_violations improved 57.1 % in window |  |
| epyc2 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pvcb7f0079-3539070 | col_h9_r0_p3__t1 | 4_2_tapbal_grt | 2.5 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-2427730 | col_h9_r1__t1 | 5_2_route | 17.2 | drt_violations best 9849 last 9849 rows 10 | before-window best 177978, window best 9849 | PROGRESS: drt_violations improved 94.5 % in window |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-979926 | col_h9_r1__t1 | 4_1_cts | 0.4 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvf390b1f5-870657 | col_h9_r2__t1 | 4_1_cts | 0.4 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-kv3_hgi_v3-1528628 | kv3_hgi_v3 | 5_2_route | 21.7 | drt_violations best 106385 last 106385 rows 4 | before-window best 328017, window best 106385 | PROGRESS: drt_violations improved 67.6 % in window |  |
| epyc2 | dpkit-kv3_sys_c-936385 | kv3_sys_c | 5_2_route | 16.4 | drt_violations best 5 last 5 rows 45 | before-window best 1649, window best 5 | PROGRESS: drt_violations improved 99.7 % in window |  |
| epyc7 | dpkit-kv3_pv_v1e-675670 | kv3_pv_v1e | tt_setup_repair | 4.0 | repair_TNS best 0 last 0 rows 949 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4108910d-3696470 | col_h9_r1__t1 | 4_1_cts | 0.3 | repair_Violations best 0 last 0 rows 13 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv47efee8f-686244 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.3 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvebe696ff-809441 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.3 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv06a1adf6-3809684 | col_h9_r2__t1 | 4_1_cts | 0.2 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-slice_station__t18-1031286 | slice_station__t18 | 5_1_grt | 1.2 | repair_TNS best 0 last 0 rows 12 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4-217515 | svc_hi_dsdv_svc_rs__t4 | 3_5_place_dp | 15.0 | last meaningful line 0.0 h ago (160/160 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4-3423524 | svc_hi_dsdv_svc_rs__t4 | 3_5_place_dp | 15.4 | last meaningful line 0.1 h ago (168/168 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t5-1192050 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 14.5 | last meaningful line 0.0 h ago (107/107 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2475521 | col_h9_r0_p2__t1 | 5_2_route | 45.4 | drt_violations best 7479 last 7479 rows 13 | before-window best 25407, window best 7479 | PROGRESS: drt_violations improved 70.6 % in window |  |
| epyc9 | dpkit-ot_s81sl_leaf__t11-3275341 | ot_s81sl_leaf__t11 | 5_2_route | 16.8 | drt_violations best 6829 last 6829 rows 16 | before-window best 17673, window best 6829 | PROGRESS: drt_violations improved 61.4 % in window |  |
| intel1 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-1401407 | col_h9_r0_p1__t1 | 4_2_tapbal_grt | 3.7 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-dsdv_slice_lepw_mu_LP__t2-3560904 | dsdv_slice_lepw_mu_LP__t2 | 5_1_grt | 9.6 | repair_TNS best 0 last 0 rows 8 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel1 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-4131195 | sle_st_a_v2 | 5_2_route | 25.2 | drt_violations best 3181 last 3181 rows 16 | before-window best 5404, window best 3181 | PROGRESS: drt_violations improved 41.1 % in window |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9a5bd576-2452852 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.4 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-kv3_pv_v7-1642431 | kv3_pv_v7 | 5_2_route | 29.4 | drt_violations best 298437 last 298437 rows 2 | before-window best 593441, window best 298437 | PROGRESS: drt_violations improved 49.7 % in window |  |
| intel2 | dpkit-serdes__t12-1999825 | serdes__t12 | 5_2_route | 39.7 | drt_violations best 4307 last 17043 rows 18 | before-window best 4560, window best 4307 | PROGRESS: drt_violations improved 5.5 % in window |  |
