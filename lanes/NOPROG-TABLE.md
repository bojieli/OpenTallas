# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-04 08:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 11, 'GRT-STUCK': 1, 'GRT-LABEL': 14, 'YOUNG': 158, 'NO-DATA': 15, 'KEEP': 5, 'EXCLUDED': 1, 'PROGRESS': 32}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-serdes__t15__cla3d02796-1080181 | serdes__t15 | 5_1_grt | 26.3 | last meaningful line 6.5 h ago (287/1334 lines) | NO-PROGRESS: no new non-iteration log line for 6.5 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| epyc7 | dpkit-col_h10_r0_p4__t1__pv5b623e07-2922839 | col_h10_r0_p4__t1 | 5_1_grt | 11.6 | last meaningful line 6.0 h ago (1286/2323 lines) | NO-PROGRESS: no new non-iteration log line for 6.0 h | REPORTED (cancel next pass) |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-1338446 | col_h10_r0_p1__t1 | 5_1_grt | 22.6 | last meaningful line 10.3 h ago (1293/2333 lines) | NO-PROGRESS: no new non-iteration log line for 10.3 h | REPORT-ONLY: lane-own kit (S81-NNFD-R3 decides; ne |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-138317 | col_h10_r0_p1__t1 | 5_1_grt | 74.0 | grt rounds 9 overflow 20:7563 -> 25:7290 -> 30:4352 -> 35:4047 -> 40:4454 -> 45:4375 | GRT-STUCK: GRT overflow flat/rising over 3 rounds (35:4047 -> 40:4454 -> 45:4375; best 4375 | REPORT-ONLY: lane-own kit (S81-COLROUTE-R0 decides |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | 5_1_grt | 22.6 | last meaningful line 8.5 h ago (1293/2331 lines) | NO-PROGRESS: no new non-iteration log line for 8.5 h | REPORT-ONLY: lane-own kit (S81-NNFD-R3 decides; ne |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 70.3 | drt_violations best 5 last 5 rows 48 | before-window best 5, window best 5 | NO-PROGRESS: drt_violations best 5 vs 5 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-COLROUTE-HOPS decid |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 60.4 | last meaningful line 7.6 h ago (1518/1518 lines) | NO-PROGRESS: no new non-iteration log line for 7.6 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel2 | dpkit-serdes__t15__cla3d02796-1974965 | serdes__t15 | 5_1_grt | 63.9 | last meaningful line 34.3 h ago (288/1378 lines) | NO-PROGRESS: no new non-iteration log line for 34.3 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 63.9 | last meaningful line 53.2 h ago (281/1373 lines) | NO-PROGRESS: no new non-iteration log line for 53.2 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 63.9 | last meaningful line 52.4 h ago (282/1362 lines) | NO-PROGRESS: no new non-iteration log line for 52.4 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-3121679 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 67.0 | last meaningful line 20.9 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.9 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-3797706 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 66.8 | last meaningful line 20.9 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.9 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv110cabb8-3488188 | col_h9_r0_p3__t1 | 5_1_grt | 15.2 | grt rounds 5 overflow 5:105243 -> 10:3835 -> 15:2656 -> 20:2566 -> 25:2153 | GRT-LABEL: DESIGN-FAIL: overflow 3835 at round 10 > 1000 |  |
| epyc10 | dpkit-kit-1167418 | kit | 5_1_grt | 6.9 | grt rounds 2 overflow 5:3555 -> 10:2698 | GRT-LABEL: DESIGN-FAIL: overflow 2698 at round 10 > 1000 |  |
| epyc10 | dpkit-kv3_pv_v5ne-3479826 | kv3_pv_v5ne | 5_1_grt | 15.2 | grt rounds 2 overflow 5:63495 -> 10:43361 | GRT-LABEL: DESIGN-FAIL: overflow 43361 at round 10 > 1000 |  |
| epyc2 | dpkit-cbn_q11__cl49ae4555-2277607 | cbn_q11 | 5_1_grt | 3.8 | grt rounds 2 overflow 5:8359 -> 10:4279 | GRT-LABEL: DESIGN-FAIL: overflow 4279 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hgi_v3-1838689 | kv3_hgi_v3 | 5_1_grt | 3.9 | grt rounds 2 overflow 5:50669 -> 10:23638 | GRT-LABEL: DESIGN-FAIL: overflow 23638 at round 10 > 1000 |  |
| epyc7 | dpkit-kv3_hg-4077108 | kv3_hg | 5_1_grt | 13.9 | grt rounds 2 overflow 5:53021 -> 10:42659 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv1a6ec9c2-835968 | col_h10_r1__t1 | 5_1_grt | 13.6 | grt rounds 2 overflow 5:29888 -> 10:17931 | GRT-LABEL: DESIGN-FAIL: overflow 17931 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1p3__r81da466fe-1783415 | kv3_hg_v1p3__r81da466fe | 5_1_grt | 13.3 | grt rounds 2 overflow 5:73412 -> 10:49154 | GRT-LABEL: DESIGN-FAIL: overflow 49154 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1p5-3469373 | kv3_hg_v1p5 | 5_1_grt | 14.1 | grt rounds 2 overflow 5:72008 -> 10:49432 | GRT-LABEL: DESIGN-FAIL: overflow 49432 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1p6-1820094 | kv3_hg_v1p6 | 5_1_grt | 16.0 | grt rounds 2 overflow 5:58714 -> 10:42356 | GRT-LABEL: DESIGN-FAIL: overflow 42356 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hg_v1p2-202633 | kv3_hg_v1p2 | 5_1_grt | 13.4 | grt rounds 2 overflow 5:87637 -> 10:50273 | GRT-LABEL: DESIGN-FAIL: overflow 50273 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_pv_v4e-353695 | kv3_pv_v4e | 5_1_grt | 13.2 | grt rounds 2 overflow 5:61471 -> 10:43444 | GRT-LABEL: DESIGN-FAIL: overflow 43444 at round 10 > 1000 |  |
| intel2 | dpkit-cbf_q00__cl870de686-1875629 | cbf_q00 | 5_1_grt | 3.3 | grt rounds 2 overflow 5:21569 -> 10:2168 | GRT-LABEL: DESIGN-FAIL: overflow 2168 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_hg_v1__r88f4bfb40-2173353 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 7.8 | grt rounds 2 overflow 5:46307 -> 10:35324 | GRT-LABEL: DESIGN-FAIL: overflow 35324 at round 10 > 1000 |  |
| epyc10 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv67036687-3039780 | col_h10_r0_p1__t1 | 5_1_grt | 12.3 | last meaningful line 0.0 h ago (1174/1174 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-3272929 | col_h10_r1__t1 | 5_2_route | 15.4 | drt_violations best 139139 last 139139 rows 1 | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pve28d14fa-3066939 | col_h10_r1__t1 | 5_2_route | 15.5 | last meaningful line 0.5 h ago (1297/1298 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv1489a898-2425023 | col_h9_r0_p3__t1 | 5_2_route | 19.4 | last meaningful line 0.3 h ago (1295/1296 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-2792101 | col_h9_r0_p4__t1 | 5_1_grt | 12.5 | last meaningful line 0.0 h ago (1178/1178 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pv3544fb31-4174932 | col_h9_r0_p4__t1 | 5_2_route | 17.9 | last meaningful line 0.3 h ago (1296/1297 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv047ea3b3-2994673 | col_h9_r1__t1 | postcts_gate_TT | 12.4 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv15cef3f7-3027340 | col_h9_r1__t1 | postcts_gate_TT | 12.3 | last meaningful line 0.0 h ago (41755/41755 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-3359163 | col_h9_r1__t1 | 5_2_route | 15.3 | last meaningful line 0.3 h ago (1292/1293 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-3781662 | col_h9_r1__t1 | 5_2_route | 18.2 | drt_violations best 188235 last 188235 rows 1 | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-3421190 | col_h9_r1__t1 | 5_2_route | 15.3 | drt_violations best 193428 last 193428 rows 1 | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc10 | dpkit-kit-1169407 | kit | postcts_gate_TT | 6.9 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hgi_v3-3119853 | kv3_hgi_v3 | 5_2_route | 15.5 | last meaningful line 0.5 h ago (296/297 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-3598442 | ot_s81sl_leaf__t12 | 5_1_grt | 8.3 | last meaningful line 0.1 h ago (173/173 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-sle_fw_v1__clf58b4dfb-3832581 | sle_fw_v1 | 5_2_route | 18.2 | drt_violations best 70649 last 70649 rows 1 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-3714565 | slw_fe_v2 | 5_2_route | 18.3 | drt_violations best 104947 last 104947 rows 1 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc10 | eco2-base-162238 | eco2-base | - | 4.0 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-cbx_q10__cl94a12200_h-4128682 | cbx_q10 | tt_setup_repair | 1.1 | repair_Violations best 1527 last 1527 rows 6 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv622a6f97-2161455 | col_h9_r0_p2__t1 | 5_1_grt | 16.2 | last meaningful line 0.3 h ago (3663/3695 lines) | YOUNG: evidence 6.7 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-1629728 | col_h9_r0_p2__t1 | 5_2_route | 25.0 | drt_violations best 484697 last 484697 rows 1 | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv11b73b67-3482533 | col_h9_r0_p2__t1 | 5_2_route | 22.1 | drt_violations best 125936 last 125936 rows 1 | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv13474472-2868299 | col_h9_r0_p3__t1 | 5_2_route | 18.1 | last meaningful line 0.1 h ago (1301/1302 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvd2159f4a-2966795 | col_h9_r0_p3__t1 | 5_2_route | 18.1 | last meaningful line 0.4 h ago (1302/1303 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3037837 | col_h9_r1__t1 | 5_1_grt | 12.3 | last meaningful line 0.2 h ago (3538/3570 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-2187411 | col_h9_r1__t1 | 5_2_route | 16.2 | drt_violations best 35056 last 35056 rows 3 | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadbd1880-3013251 | col_h9_r1__t1 | tt_setup_repair_grt | 12.3 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t46-3482064 | ot_s81sl_leaf__t46 | 3_3_place_gp | 1.8 | overflow best 0.3007 last 0.3689 rows 266 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | dpkit-serdes__t1__clb45db5be-870394 | serdes__t1 | 5_2_route | 7.7 | last meaningful line 0.0 h ago (160/160 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-sle_fw_v1__cl9d029624-3506299 | sle_fw_v1 | 5_3_fillcell | 22.1 | last meaningful line 0.5 h ago (45/45 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-sle_st_a_v1__cl989804f6__cl18eece69-1528166 | sle_st_a_v1 | hat_gate_before_FF | 3.6 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slw_st_a_v1__clb036e152-898509 | slw_st_a_v1 | 5_2_route | 10.3 | drt_violations best 457 last 457 rows 11 | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc13 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-1742232 | slw_st_a_v1 | 5_2_route | 9.6 | drt_violations best 16393 last 16393 rows 4 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc13 | otc-238844-8001 | 238844 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc13 | so_3418008_pg_53883 | so_3418008_pg_53883 | - | 1.7 |  | NO-DATA: no log found |  |
| epyc2 | dpkit-cbf_q11-2274623 | cbf_q11 | 5_2_route | 3.8 | last meaningful line 0.1 h ago (279/280 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc2 | dpkit-cbx_q10__cl89936551-2233620 | cbx_q10 | 5_1_grt | 2.3 | last meaningful line 0.2 h ago (308/717 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-3714414 | col_h9_r1__t1 | 5_2_route | 14.0 | last meaningful line 0.0 h ago (1148/1148 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b-3720358 | col_h9_r1__t1 | 5_2_route | 14.0 | last meaningful line 0.0 h ago (1274/1274 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv7466df46-3916992 | col_h9_r1__t1 | 5_1_grt | 7.3 | last meaningful line 0.2 h ago (2327/3462 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc2 | dpkit-glue-1608288 | glue | tt_setup_measure_grt | 4.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-1847464 | sle_hc0 | 4_1_cts | 3.9 | last meaningful line 0.1 h ago (6136/6136 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc2 | dpkit-sle_st_a_v1__cl67389ecd-1228801 | sle_st_a_v1 | 5_2_route | 4.1 | last meaningful line 0.0 h ago (146/146 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-3454620 | sle_st_a_v1 | 5_2_route | 3.3 | drt_violations best 89605 last 89605 rows 1 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc2 | dpkit-sle_stm_v1__cl27746664-2547930 | sle_stm_v1 | 5_2_route | 3.7 | drt_violations best 67672 last 67672 rows 1 | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc2 | dpkit-sle_su_c-1623927 | sle_su_c | 5_1_grt | 4.0 | last meaningful line 0.2 h ago (298/1303 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2277653 | slw_fe_v1 | 4_1_cts | 3.8 | last meaningful line 0.3 h ago (9122/9122 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc2 | dpkit-slw_st_a_v1__clb036e152-2679040 | slw_st_a_v1 | hat_gate_before_FF | 2.1 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-881330 | slw_st_a_v1 | 5_1_grt | 2.7 | last meaningful line 0.0 h ago (2113/2162 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc2 | otc-125577-23884 | 125577 | pg_run | 1.5 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t11_19 | tiles_tiles_r23_T_t11_19 | drt | 0.2 | last meaningful line 0.0 h ago (287/287 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t19_21 | tiles_tiles_r23_T_t19_21 | drt | 0.0 | last meaningful line 0.0 h ago (216/216 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t21_19 | tiles_tiles_r23_T_t21_19 | drt | 0.0 | last meaningful line 0.0 h ago (220/220 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t23_14 | tiles_tiles_r23_T_t23_14 | drt | 0.2 | last meaningful line 0.0 h ago (293/293 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t25_21 | tiles_tiles_r23_T_t25_21 | drt | 0.1 | last meaningful line 0.0 h ago (289/289 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t26_22 | tiles_tiles_r23_T_t26_22 | drt | 0.1 | last meaningful line 0.0 h ago (224/224 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t7_2 | tiles_tiles_r23_T_t7_2 | drt | 1.0 | last meaningful line 0.1 h ago (576/576 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t8_24 | tiles_tiles_r23_T_t8_24 | drt | 0.2 | last meaningful line 0.0 h ago (282/282 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q01-2702418 | cbf_q01 | postcts_gate_FF | 5.7 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-cbn_q00__cld7bf7197-2237969 | cbn_q00 | postcts_gate_TT | 6.1 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-cbn_q01__cldd6ea846-2443727 | cbn_q01 | 5_1_grt | 5.9 | last meaningful line 0.2 h ago (283/1292 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-cbx_q10__cl94a12200_h-869684 | cbx_q10 | 5_2_route | 7.4 | drt_violations best 32614 last 32614 rows 1 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-4168697 | col_h10_r0_p1__t1 | 5_1_grt | 10.8 | last meaningful line 0.0 h ago (1171/1171 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvf60ac9dc-252134 | col_h10_r0_p1__t1 | pregrt_ff_hold | 10.6 | repair_TNS best 204630 last 204630 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc7 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-4175519 | col_h9_r0_p1__t1 | 5_1_grt | 10.8 | last meaningful line 0.5 h ago (1287/2295 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv70731479-4077115 | col_h9_r0_p4__t1 | 5_1_grt | 13.9 | last meaningful line 0.1 h ago (1174/1174 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pv8995e794-4141892 | col_h9_r0_p5__t1 | 5_1_grt | 13.8 | repair_TNS best 57464.9 last 57464.9 rows 10 | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-2848801 | col_h9_r0_p5__t1 | 5_1_grt | 14.3 | last meaningful line 3.5 h ago (1287/2332 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pvf731e6ec-4166529 | col_h9_r0_p5__t1 | 5_1_grt | 13.8 | last meaningful line 0.8 h ago (1290/2324 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9c5966b7-4010963 | col_h9_r1__t1 | 5_2_route | 13.9 | last meaningful line 0.2 h ago (1284/1285 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-3472290 | col_h9_r1__t1 | 5_2_route | 14.2 | last meaningful line 0.0 h ago (1144/1144 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-4116055 | col_h9_r1__t1 | 5_2_route | 13.8 | last meaningful line 0.2 h ago (1295/1296 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv7b8853b5-2026615 | col_h9_r2__t1 | 5_2_route | 12.2 | last meaningful line 0.2 h ago (1290/1291 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv7c30fd4e-2028762 | col_h9_r2__t1 | 5_2_route | 12.2 | drt_violations best 108925 last 108925 rows 1 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv9cc104a8-2028120 | col_h9_r2__t1 | 5_2_route | 12.2 | drt_violations best 61651 last 61651 rows 1 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvaa9a1324-2009315 | col_h9_r2__t1 | 5_2_route | 12.3 | last meaningful line 0.5 h ago (1286/1287 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvb11188eb-701913 | col_h9_r2__t1 | 5_2_route | 13.3 | last meaningful line 0.5 h ago (1290/1291 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvb3f647ea-2032774 | col_h9_r2__t1 | 5_2_route | 12.2 | last meaningful line 0.2 h ago (1292/1293 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvd60e699f-2031075 | col_h9_r2__t1 | 5_2_route | 12.2 | drt_violations best 59026 last 59026 rows 1 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v7e-1579911 | kv3_pv_v7e | tt_setup_repair | 9.8 | repair_TNS best 96.537 last 96.537 rows 463 | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v8-4095288 | kv3_pv_v8 | postcts_gate_FF | 13.8 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t3-493619 | serdes__t3 | postcts_gate_FF | 13.4 | last meaningful line 0.1 h ago (36/36 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-1206084 | sle_ctl | 4_1_cts | 4.0 | last meaningful line 0.3 h ago (15985/15985 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc7 | drdfull_u1_kv_c0d7_drt | drdfull_u1_kv_c0d7_drt | - | 60.4 |  | NO-DATA: no log found |  |
| epyc7 | kvcore-kv3_hgcol_o__319.68x1520.64_-3524467 | kvcore-kv3_hgcol_o__319.68x1520.64_ | 5_1_grt | 5.0 | repair_TNS best 24551.5 last 24551.5 rows 85 | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pva3a8bfd1-1697586 | col_h10_r1__t1 | 5_1_grt | 13.3 | last meaningful line 0.2 h ago (2323/3446 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-571319 | col_h10_r1__t1 | 5_1_grt | 13.7 | last meaningful line 0.2 h ago (1283/2290 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-606450 | col_h10_r1__t1 | 5_1_grt | 13.7 | last meaningful line 0.2 h ago (1283/2289 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-1039337 | col_h9_r0_p5__t1 | 5_1_grt | 13.6 | last meaningful line 2.0 h ago (1287/2316 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvee6f8140-2713401 | col_h9_r0_p5__t1 | 5_1_grt | 14.3 | last meaningful line 1.7 h ago (1285/2313 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p6__t1__pv0012ba28-927736 | col_h9_r0_p6__t1 | 5_2_route | 13.6 | last meaningful line 0.1 h ago (1287/1288 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5bdf9f51-2687254 | col_h9_r1__t1 | 5_1_grt | 11.2 | last meaningful line 0.5 h ago (1282/2301 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-2167318 | col_h9_r1__t1 | postcts_gate_FF | 14.5 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-573780 | col_h9_r1__t1 | 5_1_grt | 13.7 | last meaningful line 0.2 h ago (1284/2295 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-606550 | col_h9_r1__t1 | 5_1_grt | 13.7 | last meaningful line 0.2 h ago (2331/3472 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-835162 | col_h9_r1__t1 | 5_1_grt | 13.6 | repair_Remaining best 32297 last 32297 rows 171 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pvee46d7b8-812799 | col_h9_r1__t1 | 5_2_route | 13.6 | last meaningful line 0.0 h ago (93/93 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf0595d0f-2148386 | col_h9_r2__t1 | 5_2_route | 14.5 | drt_violations best 22061 last 22061 rows 2 | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf1445dce-1035477 | col_h9_r2__t1 | 5_2_route | 13.6 | drt_violations best 113843 last 113843 rows 1 | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvfef7c177-1022444 | col_h9_r2__t1 | 5_2_route | 13.6 | drt_violations best 56208 last 56208 rows 1 | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv2833ee2b-1010651 | col_h9_r2__t1 | 5_2_route | 13.6 | drt_violations best 103214 last 103214 rows 1 | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pva119e808-1662603 | col_h9_r2__t1 | 5_2_route | 13.4 | drt_violations best 104956 last 104956 rows 1 | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvb7e88dd2-598208 | col_h9_r2__t1 | 5_2_route | 13.7 | drt_violations best 59026 last 59026 rows 1 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvb7e88dd2-756694 | col_h9_r2__t1 | 5_2_route | 13.7 | drt_violations best 104956 last 104956 rows 1 | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pve0bffaf8-770920 | col_h9_r2__t1 | 5_2_route | 13.7 | drt_violations best 110646 last 110646 rows 1 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvf9c773d5-1030541 | col_h9_r2__t1 | 5_2_route | 13.6 | drt_violations best 62762 last 62762 rows 1 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p3__r8c662a835-34542 | kv3_hg_v1p3__r8c662a835 | pregrt_ff_hold | 3.3 | last meaningful line 0.0 h ago (82/82 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p4-4169238 | kv3_hg_v1p4 | pregrt_ff_hold | 3.3 | repair_TNS best 64726.4 last 64726.4 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | dpkit-kv3_pv_v2-1793570 | kv3_pv_v2 | pregrt_ff_hold | 13.3 | repair_TNS best 116184 last 116184 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc8 | dpkit-kv3_pve-3430148 | kv3_pve | 3_5_place_dp | 1.6 | last meaningful line 0.0 h ago (171/171 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t23-3245123 | ot_s81sl_leaf__t23 | pregrt_ff_hold | 3.7 | repair_TNS best 254575 last 254575 rows 1319 | YOUNG: stage 0.8 h < 1 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t23-3373917 | ot_s81sl_leaf__t23 | pregrt_ff_hold | 3.6 | repair_TNS best 370264 last 370264 rows 982 | YOUNG: stage 0.7 h < 1 h |  |
| epyc8 | so_1109400_ff_13547 | so_1109400_ff_13547 | signoff | 0.7 |  | NO-DATA: empty log |  |
| epyc8 | so_1109400_tt_13547 | so_1109400_tt_13547 | signoff | 0.7 |  | NO-DATA: empty log |  |
| epyc8 | so_1267907_ff_5362 | so_1267907_ff_5362 | signoff | 0.6 |  | NO-DATA: empty log |  |
| epyc8 | so_1267907_tt_5362 | so_1267907_tt_5362 | signoff | 0.6 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-col_h10_r0_p1__t1__cl911743eb-2265580 | col_h10_r0_p1__t1 | 5_1_grt | 8.0 | last meaningful line 0.8 h ago (1290/2299 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | dpkit-col_h10_r0_p4__t1__pv5b623e07-2892957 | col_h10_r0_p4__t1 | 5_1_grt | 11.2 | last meaningful line 4.3 h ago (1287/2316 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pv6a7ae122-2775196 | col_h10_r1__t1 | 5_1_grt | 11.3 | last meaningful line 0.7 h ago (1283/2299 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvec003743-2775215 | col_h10_r2__t1 | 5_2_route | 11.3 | drt_violations best 115412 last 115412 rows 1 | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-2898598 | col_h9_r0_p1__t1 | 5_1_grt | 11.2 | last meaningful line 0.0 h ago (1289/1290 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-3738937 | col_h9_r0_p2__t1 | 5_1_grt | 20.7 | last meaningful line 0.0 h ago (1168/1168 lines) | YOUNG: evidence 0.1 h < 6 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-3693358 | col_h9_r0_p2__t1 | 5_2_route | 18.2 | last meaningful line 0.1 h ago (1288/1288 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11dcdcd2-2885860 | col_h9_r1__t1 | 5_1_grt | 11.2 | last meaningful line 0.5 h ago (2329/3409 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-3860431 | col_h9_r1__t1 | 5_2_route | 13.8 | last meaningful line 0.3 h ago (1296/1297 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-2812465 | col_h9_r1__t1 | 5_1_grt | 14.4 | last meaningful line 0.0 h ago (3568/3593 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-2814666 | col_h9_r1__t1 | 5_2_route | 14.4 | last meaningful line 0.3 h ago (1294/1295 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv06a1adf6-2806537 | col_h9_r2__t1 | 5_2_route | 14.4 | drt_violations best 190 last 190 rows 12 | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv1aac64f0-346266 | col_h9_r2__t1 | 5_2_route | 13.2 | drt_violations best 104956 last 104956 rows 1 | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv9e92407b-2881582 | col_h9_r2__t1 | 5_2_route | 11.2 | drt_violations best 59026 last 59026 rows 1 | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc9 | dpkit-coll_core-3620064 | coll_core | 4_1_cts | 2.4 | last meaningful line 0.0 h ago (12039/12039 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3-1968470 | kv3_pv_v3 | pregrt_ff_hold | 8.2 | repair_TNS best 146682 last 146682 rows 1 | YOUNG: evidence 1.3 h < 2.5 h |  |
| epyc9 | dpkit-kv3_pv_v5ne-2151999 | kv3_pv_v5ne | pregrt_ff_hold | 11.9 | repair_TNS best 70063.8 last 70063.8 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc9 | dpkit-kv3_pv_v8e-1271073 | kv3_pv_v8e | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (5906/5906 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-3454223 | ot_s81sl_leaf__t74 | 4_1_cts | 2.6 | last meaningful line 0.0 h ago (5339/5339 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t1__clb45db5be-2117914 | serdes__t1 | 5_1_grt | 8.1 | last meaningful line 0.1 h ago (2118/2143 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v1__clb036e152-2280782 | slw_st_a_v1 | postcts_gate_FF | 8.0 | last meaningful line 0.3 h ago (42708/42708 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-2279244 | slw_st_a_v1 | 5_2_route | 8.0 | last meaningful line 0.0 h ago (269/270 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | otc-1448534-9717 | 1448534 | - | 0.1 |  | NO-DATA: no log found |  |
| intel1 | diecomp-ft-hd_lep0N_w-ff-67413 | diecomp-ft-hd_lep0N_w-ff | - | 2.8 |  | NO-DATA: no log found |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv6882e5ea-3334040 | col_h9_r0_p2__t1 | 5_1_grt | 16.9 | last meaningful line 0.5 h ago (1288/2293 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv2744f675-3253918 | col_h9_r0_p2__t1 | 5_1_grt | 16.9 | last meaningful line 0.2 h ago (2336/2374 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-2219152 | col_h9_r0_p2__t1 | 5_1_grt | 21.6 | last meaningful line 0.5 h ago (1288/2294 lines) | YOUNG: evidence 1.4 h < 6 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-1552975 | col_h9_r0_p2__t1 | 5_1_grt | 22.7 | last meaningful line 0.0 h ago (2316/2316 lines) | YOUNG: evidence 2.9 h < 6 h |  |
| intel1 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pvec137455-3323566 | col_h9_r0_p4__t1 | tt_setup_repair_grt | 16.9 | last meaningful line 0.0 h ago (1068/1068 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p5__t1__pv5c8f2166-3248548 | col_h9_r0_p5__t1 | 5_1_grt | 16.9 | repair_TNS best 28505.4 last 28505.4 rows 3 | YOUNG: evidence 3.4 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p5__t1__pvc93af856-3284237 | col_h9_r0_p5__t1 | 5_1_grt | 16.9 | last meaningful line 2.8 h ago (1287/2331 lines) | YOUNG: evidence 3.7 h < 6 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11c696bc-413828 | col_h9_r1__t1 | pregrt_ff_hold | 7.3 | repair_TNS best 247487 last 247487 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv534ef85e-2798058 | col_h9_r1__t1 | 5_2_route | 19.9 | last meaningful line 0.0 h ago (1154/1154 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv70f04488-3137415 | col_h9_r1__t1 | 5_2_route | 19.6 | last meaningful line 0.0 h ago (1156/1156 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv4937edd4-2515459 | col_h9_r2__t1 | 5_2_route | 14.2 | drt_violations best 103214 last 103214 rows 1 | YOUNG: evidence 3.3 h < 7.5 h |  |
| intel1 | dpkit-kv3_hgi_v8-150601 | kv3_hgi_v8 | 5_1_grt | 7.6 | last meaningful line 3.8 h ago (316/1326 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv-1907360 | kv3_pv | 5_2_route | 22.5 | drt_violations best 326620 last 326620 rows 1 | YOUNG: evidence 6.0 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v2ne-2164437 | kv3_pv_v2ne | hat_gate_before_FF | 20.1 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v3e-1626211 | kv3_pv_v3e | 5_1_grt | 22.6 | last meaningful line 2.8 h ago (311/1320 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v8e-2873944 | kv3_pv_v8e | tt_setup_repair_grt | 19.8 | repair_Violations best 46 last 60 rows 91 | YOUNG: evidence 5.1 h < 7.5 h |  |
| intel1 | dpkit-sle_fw_v2__cl69f5e854-1932528 | sle_fw_v2 | 5_2_route | 22.5 | last meaningful line 0.2 h ago (294/295 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel1 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-25234 | sle_hc0 | 5_1_grt | 10.5 | last meaningful line 0.0 h ago (147/147 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-3910765 | sle_hc2 | 6_report | 21.3 | last meaningful line 0.2 h ago (153/153 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-2511657 | sle_st_a_v2 | 5_1_grt | 1.6 | last meaningful line 0.0 h ago (164/164 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3004147 | slw_fe_v1 | 3_3_place_gp | 1.1 | overflow best 0.0987 last 0.0987 rows 43 | YOUNG: stage 0.7 h < 1 h |  |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | - | 78.7 |  | NO-DATA: no log found |  |
| intel1 | eco2-base-3790575 | eco2-base | signoff | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-cbf_q01-1335688 | cbf_q01 | 5_1_grt | 3.6 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-cbn_q01__cldd6ea846-1374674 | cbn_q01 | tt_setup_repair | 1.6 | repair_TNS best 108969 last 108969 rows 133 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-col_h10_r0_p4__t1__pvc9270d09-1441481 | col_h10_r0_p4__t1 | 5_1_grt | 3.5 | last meaningful line 2.5 h ago (1287/2308 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvc1b82625-3688329 | col_h9_r0_p5__t1 | 5_1_grt | 19.5 | last meaningful line 4.2 h ago (1290/2341 lines) | YOUNG: evidence 4.7 h < 6 h |  |
| intel2 | dpkit-coll_core-571002 | coll_core | tt_setup_measure | 4.1 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v1n-954695 | kv3_pv_v1n | 3_5_place_dp | 3.8 | last meaningful line 0.3 h ago (71/71 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2142807 | serdes__t1 | postcts_gate_TT | 7.8 | last meaningful line 0.1 h ago (36/36 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-411884 | slw_fe_v1 | 4_1_cts | 1.8 | last meaningful line 0.0 h ago (139/139 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel2 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-1454262 | slw_fw_v1 | 5_1_grt | 3.5 | last meaningful line 0.2 h ago (3044/3061 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t4-3388629 | svc_hi_dsdv_svc_rs__t4 | 3_5_place_dp | 5.0 | last meaningful line 3.8 h ago (69/69 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t4-3998553 | svc_hi_dsdv_svc_rs__t4 | 4_1_cts | 1.9 | last meaningful line 0.0 h ago (360/360 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_l1__clcc9d0155-1174440 | slw_su_l1 | 5_2_route | 6.9 |  | KEEP: qwen_compute_qc_r002m_1201_ttclk/items/slw_su_l1__clcc9d0155/attempt_5/	QC-FIX	F |  |
| epyc13 | dpkit-hd_lep0N_w-519219 | hd_lep0N_w | 5_1_grt | 21.4 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc13 | dpkit-sle_st_a_v2__pv4242de79-2245130 | sle_st_a_v2 | 5_2_route | 20.5 |  | KEEP: qwen_compute_qc_r002m_1201_ttclk/items/sle_st_a_v2__pv4242de79/attempt_3/	QC-FIX |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-1913872 | col_h9_r1__t1 | 5_2_route | 3.9 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3425163 | col_h9_r1__t1 | 5_2_route | 21.8 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3389339 | col_h9_r1__t1 | 5_2_route | 7.6 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvbca8d846-48442 | col_h9_r0_p5__t1 | 5_1_grt | 17.9 | repair_TNS best 30135.1 last 30135.1 rows 6 | before-window best 31281.6, window best 30135.1 | PROGRESS: repair_TNS improved 3.7 % in window |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2f96c04f-1046449 | col_h9_r1__t1 | 5_2_route | 17.0 | drt_violations best 8962 last 8962 rows 6 | before-window best 168754, window best 8962 | PROGRESS: drt_violations improved 94.7 % in window |  |
| epyc13 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-1106187 | col_h10_r0_p1__t1 | pregrt_ff_hold | 10.1 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc13 | dpkit-serdes__t1__clb45db5be-2204033 | serdes__t1 | 5_2_route | 16.1 | drt_violations best 245148 last 245148 rows 1 | before-window best 245148, window best 245148 | PROGRESS: drt_violations: active iteration at 75137 < best completed total 245148 (in-iter |  |
| epyc13 | dpkit-serdes__t3-1274369 | serdes__t3 | 5_2_route | 27.3 | drt_violations best 110 last 110 rows 31 | before-window best 372, window best 110 | PROGRESS: drt_violations improved 70.4 % in window |  |
| epyc13 | dpkit-slw_su_l1__cla2a78701-1522223 | slw_su_l1 | 5_1_grt | 3.6 | grt_overflow best 0 last 566 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc13 | dpkit-slw_su_l1__clcc9d0155-1523688 | slw_su_l1 | 5_1_grt | 3.6 | grt_overflow best 0 last 566 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc2 | dpkit-cbn_q01__cld9ff4c40-3216231 | cbn_q01 | 5_1_grt | 3.4 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc7 | dpkit-kv3_sys_c-1929075 | kv3_sys_c | 5_2_route | 12.3 | drt_violations best 239535 last 239535 rows 1 | before-window best 239535, window best 239535 | PROGRESS: drt_violations: active iteration at 142457 < best completed total 239535 (in-ite |  |
| epyc7 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-3224980 | sle_st_a_v2 | 5_2_route | 11.5 | drt_violations best 109995 last 109995 rows 1 | before-window best 109995, window best 109995 | PROGRESS: drt_violations: active iteration at 73167 < best completed total 109995 (in-iter |  |
| epyc7 | drcabort-keepout-2757748 | drcabort-keepout | route | 9.0 | last meaningful line 0.2 h ago (321/321 lines) | PROGRESS: log still growing |  |
| epyc7 | drcabort-router-3074851 | drcabort-router | route | 8.9 | last meaningful line 0.0 h ago (507/507 lines) | PROGRESS: log still growing |  |
| epyc7 | kvcore-kv3_hgcol_o__319.68x1520.64_-2946074 | kvcore-kv3_hgcol_o__319.68x1520.64_ | 5_1_grt | 8.9 | repair_TNS best 5241.77 last 5241.77 rows 30 | before-window best 15813.7, window best 5241.77 | PROGRESS: repair_TNS improved 66.9 % in window |  |
| epyc8 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-4173369 | col_h9_r0_p4__t1 | tt_setup_repair | 3.3 | repair_TNS best 0 last 0 rows 54 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2ec9c8a9-2792647 | col_h9_r1__t1 | pregrt_ff_hold | 11.2 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv58f6356d-2786714 | col_h9_r1__t1 | pregrt_ff_hold | 11.2 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-823716 | col_h9_r2__t1 | 4_1_cts | 0.8 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-kv3_pv_v1e-2665055 | kv3_pv_v1e | pregrt_ff_hold | 11.2 | repair_Violations best 109666 last 109666 rows 149 | before-window best 305129, window best 109666 | PROGRESS: repair_Violations improved 64.1 % in window |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-1879754 | slw_hc2 | 5_1_grt | 22.4 | grt_hold_TNS best 1.11905e+06 last 1.11905e+06 rows 22 | before-window best 1.4166e+06, window best 1.11905e+06 | PROGRESS: grt_hold_TNS improved 21.0 % in window |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-3995169 | col_h10_r1__t1 | 5_2_route | 18.1 | drt_violations best 24499 last 24499 rows 3 | before-window best 157395, window best 24499 | PROGRESS: drt_violations improved 84.4 % in window |  |
| epyc9 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-1948518 | col_h9_r0_p4__t1 | pregrt_ff_hold | 8.2 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-30382 | col_h9_r1__t1 | 5_2_route | 27.5 | drt_violations best 327 last 2506 rows 26 | before-window best 837, window best 327 | PROGRESS: drt_violations improved 60.9 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-145715 | col_h9_r1__t1 | 5_2_route | 18.0 | drt_violations best 59761 last 59761 rows 2 | before-window best 193428, window best 59761 | PROGRESS: drt_violations improved 69.1 % in window |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-930420 | slw_st_a_v1 | 5_2_route | 22.2 | drt_violations best 8 last 8 rows 42 | before-window best 95, window best 8 | PROGRESS: drt_violations improved 91.6 % in window |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pve183b536-3208216 | col_h9_r0_p2__t1 | pregrt_ff_hold | 17.0 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel1 | dpkit-col_h9_r2__t1__cl774acf45__pv11b6518d-3169002 | col_h9_r2__t1 | 5_2_route | 17.0 | drt_violations best 26277 last 26277 rows 2 | before-window best 113458, window best 26277 | PROGRESS: drt_violations improved 76.8 % in window |  |
| intel1 | dpkit-sle_sc_v1__cl115da35f-2082724 | sle_sc_v1 | 5_2_route | 22.5 | drt_violations best 33067 last 33067 rows 2 | before-window best 165499, window best 33067 | PROGRESS: drt_violations improved 80.0 % in window |  |
| intel1 | dpkit-slw_su_l1__cla2a78701-2725917 | slw_su_l1 | 5_2_route | 19.9 | drt_violations best 11 last 11 rows 45 | before-window best 316, window best 11 | PROGRESS: drt_violations improved 96.5 % in window |  |
| intel2 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv775e5cef-2228626 | col_h9_r0_p4__t1 | 5_2_route | 7.8 | drt_violations best 274114 last 274114 rows 1 | before-window best 274114, window best 274114 | PROGRESS: drt_violations: active iteration at 121095 < best completed total 274114 (in-ite |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-4179628 | col_h9_r1__t1 | 5_2_route | 7.5 | drt_violations best 40897 last 40897 rows 3 | before-window best 186573, window best 40897 | PROGRESS: drt_violations improved 78.1 % in window |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-3692074 | col_h9_r1__t1 | 5_2_route | 19.5 | drt_violations best 62331 last 62331 rows 2 | before-window best 189376, window best 62331 | PROGRESS: drt_violations improved 67.1 % in window |  |
| intel2 | dpkit-serdes__t12-1999825 | serdes__t12 | 5_2_route | 63.9 | drt_violations best 4307 last 6731 rows 24 | before-window best 4307, window best 6731 | PROGRESS: drt_violations: falling inside the active iteration (6731 -> 6569) |  |
