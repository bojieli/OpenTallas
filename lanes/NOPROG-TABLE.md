# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-04 10:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 12, 'GRT-LABEL': 20, 'YOUNG': 134, 'NO-DATA': 9, 'KEEP': 5, 'EXCLUDED': 1, 'PROGRESS': 41}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-serdes__t15__cla3d02796-1080181 | serdes__t15 | 5_1_grt | 28.6 | last meaningful line 8.7 h ago (287/1341 lines) | NO-PROGRESS: no new non-iteration log line for 8.7 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-1338446 | col_h10_r0_p1__t1 | 5_1_grt | 24.9 | last meaningful line 12.5 h ago (1293/2337 lines) | NO-PROGRESS: no new non-iteration log line for 12.5 h | REPORT-ONLY: lane-own kit (S81-NNFD-R3 decides; ne |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | 5_1_grt | 24.9 | last meaningful line 10.7 h ago (1293/2337 lines) | NO-PROGRESS: no new non-iteration log line for 10.7 h | REPORT-ONLY: lane-own kit (S81-NNFD-R3 decides; ne |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 72.5 | drt_violations best 5 last 5 rows 48 | before-window best 5, window best - | NO-PROGRESS: no new drt_violations row in 6 h | REPORT-ONLY: lane-own kit (S81-COLROUTE-HOPS decid |
| epyc9 | dpkit-col_h10_r0_p4__t1__pv5b623e07-2892957 | col_h10_r0_p4__t1 | 5_1_grt | 13.2 | last meaningful line 6.3 h ago (1287/2325 lines) | NO-PROGRESS: no new non-iteration log line for 6.3 h | REPORTED (cancel next pass) |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 62.4 | last meaningful line 9.6 h ago (1518/1518 lines) | NO-PROGRESS: no new non-iteration log line for 9.6 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel1 | dpkit-slw_su_l1__cla2a78701-2725917 | slw_su_l1 | 5_2_route | 22.2 | drt_violations best 11 last 11 rows 48 | before-window best 11, window best 11 | NO-PROGRESS: drt_violations best 11 vs 11 before window: < 2 % in 6 h | REPORTED (cancel next pass) |
| intel2 | dpkit-serdes__t15__cla3d02796-1974965 | serdes__t15 | 5_1_grt | 66.2 | last meaningful line 36.1 h ago (288/1379 lines) | NO-PROGRESS: no new non-iteration log line for 36.1 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 66.2 | last meaningful line 55.0 h ago (281/1374 lines) | NO-PROGRESS: no new non-iteration log line for 55.0 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 66.1 | last meaningful line 54.2 h ago (282/1363 lines) | NO-PROGRESS: no new non-iteration log line for 54.2 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-3121679 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 69.2 | last meaningful line 21.0 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 21.0 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-3797706 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 69.1 | last meaningful line 20.9 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.9 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv67036687-3039780 | col_h10_r0_p1__t1 | 5_1_grt | 14.6 | grt rounds 3 overflow 5:123627 -> 10:3805 -> 15:1337 | GRT-LABEL: DESIGN-FAIL: overflow 3805 at round 10 > 1000 |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv110cabb8-3488188 | col_h9_r0_p3__t1 | 5_1_grt | 17.5 | grt rounds 6 overflow 5:105243 -> 10:3835 -> 15:2656 -> 20:2566 -> 25:2153 -> 30:1079 | GRT-LABEL: DESIGN-FAIL: overflow 3835 at round 10 > 1000 |  |
| epyc10 | dpkit-kv3_pv_v5ne-3479826 | kv3_pv_v5ne | 5_1_grt | 17.5 | grt rounds 2 overflow 5:63495 -> 10:43361 | GRT-LABEL: DESIGN-FAIL: overflow 43361 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hgi_v3-1838689 | kv3_hgi_v3 | 5_1_grt | 6.2 | grt rounds 2 overflow 5:50669 -> 10:23638 | GRT-LABEL: DESIGN-FAIL: overflow 23638 at round 10 > 1000 |  |
| epyc2 | dpkit-sle_su_c-1623927 | sle_su_c | 5_1_grt | 6.3 | grt rounds 2 overflow 5:13843 -> 10:4011 | GRT-LABEL: DESIGN-FAIL: overflow 4011 at round 10 > 1000 |  |
| epyc7 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-4168697 | col_h10_r0_p1__t1 | 5_1_grt | 13.1 | grt rounds 2 overflow 5:125823 -> 10:5751 | GRT-LABEL: DESIGN-FAIL: overflow 5751 at round 10 > 1000 |  |
| epyc7 | dpkit-kv3_hg-4077108 | kv3_hg | 5_1_grt | 16.1 | grt rounds 2 overflow 5:53021 -> 10:42659 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-138317 | col_h10_r0_p1__t1 | 5_1_grt | 76.2 | grt rounds 10 overflow 25:7290 -> 30:4352 -> 35:4047 -> 40:4454 -> 45:4375 -> 50:4198 | GRT-LABEL: DESIGN-FAIL: overflow 12441 at round 10 > 1000 |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv1a6ec9c2-835968 | col_h10_r1__t1 | 5_1_grt | 15.9 | grt rounds 4 overflow 5:29888 -> 10:17931 -> 15:12051 -> 20:11421 | GRT-LABEL: DESIGN-FAIL: overflow 17931 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1p3__r81da466fe-1783415 | kv3_hg_v1p3__r81da466fe | 5_1_grt | 15.6 | grt rounds 2 overflow 5:73412 -> 10:49154 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-kv3_hg_v1p5-3469373 | kv3_hg_v1p5 | 5_1_grt | 16.4 | grt rounds 2 overflow 5:72008 -> 10:49432 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-kv3_hg_v1p6-1820094 | kv3_hg_v1p6 | 5_1_grt | 18.2 | grt rounds 2 overflow 5:58714 -> 10:42356 | GRT-LABEL: DESIGN-FAIL: overflow 42356 at round 10 > 1000 |  |
| epyc8 | dpkit-ot_s81sl_leaf__t23-3373917 | ot_s81sl_leaf__t23 | 5_1_grt | 5.9 | grt rounds 2 overflow 5:3981 -> 10:1004 | GRT-LABEL: DESIGN-FAIL: overflow 1004 at round 10 > 1000 |  |
| epyc9 | dpkit-col_h10_r0_p1__t1__cl911743eb-2265580 | col_h10_r0_p1__t1 | 5_1_grt | 10.0 | grt rounds 3 overflow 5:134769 -> 10:8576 -> 15:6696 | GRT-LABEL: DESIGN-FAIL: overflow 8576 at round 10 > 1000 |  |
| epyc9 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-1948518 | col_h9_r0_p4__t1 | 5_1_grt | 10.2 | grt rounds 3 overflow 5:54251 -> 10:1432 -> 15:791 | GRT-LABEL: DESIGN-FAIL: overflow 1432 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hg_v1p2-202633 | kv3_hg_v1p2 | 5_1_grt | 15.4 | grt rounds 2 overflow 5:87637 -> 10:50273 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-kv3_pv_v4e-353695 | kv3_pv_v4e | 5_1_grt | 15.2 | grt rounds 2 overflow 5:61471 -> 10:43444 | GRT-LABEL: DESIGN-FAIL: overflow 43444 at round 10 > 1000 |  |
| intel1 | dpkit-kv3_hgi_v8-150601 | kv3_hgi_v8 | 5_1_grt | 9.8 | grt rounds 2 overflow 5:60042 -> 10:41898 | GRT-LABEL: DESIGN-FAIL: overflow 41898 at round 10 > 1000 |  |
| intel1 | dpkit-kv3_pv_v3e-1626211 | kv3_pv_v3e | 5_1_grt | 24.9 | grt rounds 2 overflow 5:81270 -> 10:49296 | GRT-LABEL: DESIGN-FAIL: overflow 49296 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_hg_v1__r88f4bfb40-2173353 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 10.1 | grt rounds 2 overflow 5:46307 -> 10:35324 | GRT-LABEL: DESIGN-FAIL: overflow 35324 at round 10 > 1000 |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pve28d14fa-3066939 | col_h10_r1__t1 | 5_2_route | 17.8 | drt_violations best 142831 last 142831 rows 1 | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv1489a898-2425023 | col_h9_r0_p3__t1 | 5_2_route | 21.6 | drt_violations best 132692 last 132692 rows 1 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-2792101 | col_h9_r0_p4__t1 | 5_1_grt | 14.7 | last meaningful line 2.0 h ago (1289/2340 lines) | YOUNG: evidence 2.7 h < 6 h |  |
| epyc10 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pv3544fb31-4174932 | col_h9_r0_p4__t1 | 5_2_route | 20.2 | drt_violations best 261858 last 261858 rows 1 | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv047ea3b3-2994673 | col_h9_r1__t1 | 5_2_route | 14.6 | last meaningful line 0.3 h ago (1296/1297 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv15cef3f7-3027340 | col_h9_r1__t1 | 5_2_route | 14.6 | last meaningful line 0.3 h ago (1298/1299 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-3359163 | col_h9_r1__t1 | 5_2_route | 17.6 | drt_violations best 188235 last 188235 rows 1 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc10 | dpkit-sle_fw_v1__clf58b4dfb-3832581 | sle_fw_v1 | 5_2_route | 20.4 | drt_violations best 6392 last 6392 rows 3 | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-3714565 | slw_fe_v2 | 6_report | 20.5 | last meaningful line -0.0 h ago (18/18 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-slw_hc2__cla3497502__cl16607c7a-1405994 | slw_hc2 | 3_3_place_gp | 1.1 | last meaningful line 0.1 h ago (72/72 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | eco2-base-162238 | eco2-base | - | 6.2 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-1106187 | col_h10_r0_p1__t1 | 5_1_grt | 12.4 | last meaningful line 0.5 h ago (1293/2300 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvd2159f4a-2966795 | col_h9_r0_p3__t1 | 5_2_route | 20.3 | drt_violations best 342227 last 342227 rows 1 | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3037837 | col_h9_r1__t1 | 5_2_route | 14.6 | last meaningful line 0.1 h ago (1295/1296 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadbd1880-3013251 | col_h9_r1__t1 | 5_1_grt | 14.6 | last meaningful line 0.0 h ago (3585/3610 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t46-2461844 | ot_s81sl_leaf__t46 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (142/142 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-serdes__t1__clb45db5be-870394 | serdes__t1 | 5_2_route | 9.9 | drt_violations best 125872 last 125872 rows 1 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc13 | dpkit-sle_fw_v1__cl9d029624-3506299 | sle_fw_v1 | 6_report | 24.4 | last meaningful line 0.0 h ago (158/158 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | dpkit-sle_hc0__cl05696ed1-1968505 | sle_hc0 | 3_3_place_gp | 0.5 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-sle_st_a_v1__cl989804f6__cl18eece69-1528166 | sle_st_a_v1 | postcts_gate_TT | 5.9 | last meaningful line 0.1 h ago (1034/1034 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-slw_st_a_v1__clb036e152-898509 | slw_st_a_v1 | 6_report | 12.6 | last meaningful line 0.0 h ago (149/149 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-1742232 | slw_st_a_v1 | 5_2_route | 11.9 | drt_violations best 1600 last 1600 rows 13 | YOUNG: evidence 6.0 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_l1__cla2a78701-1522223 | slw_su_l1 | 5_2_route | 5.9 | last meaningful line 0.0 h ago (144/144 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_l1__clcc9d0155-1523688 | slw_su_l1 | 5_2_route | 5.9 | last meaningful line 0.0 h ago (143/143 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1019601-2359 | 1019601 | extract | 1.9 | last meaningful line 1.9 h ago (1/1 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | otc-238844-8001 | 238844 | - | 2.9 |  | NO-DATA: no log found |  |
| epyc2 | dpkit-cbf_q11-2274623 | cbf_q11 | 5_2_route | 6.0 | drt_violations best 5479 last 5479 rows 2 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc2 | dpkit-cbn_q01__cld9ff4c40-3216231 | cbn_q01 | 5_2_route | 5.7 | last meaningful line 0.0 h ago (150/150 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-cbn_q11__cl49ae4555-2277607 | cbn_q11 | 5_2_route | 6.0 | last meaningful line 0.2 h ago (291/292 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc2 | dpkit-cbx_q10__cl89936551-2233620 | cbx_q10 | 5_2_route | 4.5 | last meaningful line 0.2 h ago (288/289 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-3714414 | col_h9_r1__t1 | 5_2_route | 16.3 | last meaningful line 0.2 h ago (1298/1299 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b-3720358 | col_h9_r1__t1 | 5_2_route | 16.3 | drt_violations best 189376 last 189376 rows 1 | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv7466df46-3916992 | col_h9_r1__t1 | 5_2_route | 9.6 | last meaningful line 0.1 h ago (1282/1283 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc2 | dpkit-glue-1608288 | glue | postcts_gate_TT | 6.3 | last meaningful line 0.2 h ago (3057/3057 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc2 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-1847464 | sle_hc0 | 5_1_grt | 6.2 | last meaningful line 0.1 h ago (1095/1101 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc2 | dpkit-sle_st_a_v1__cl67389ecd-1228801 | sle_st_a_v1 | 5_2_route | 6.4 | drt_violations best 73178 last 73178 rows 1 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc2 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-3454620 | sle_st_a_v1 | 5_2_route | 5.6 | drt_violations best 4 last 4 rows 31 | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2277653 | slw_fe_v1 | pregrt_ff_hold | 6.0 | repair_TNS best 122967 last 122967 rows 815 | YOUNG: stage 0.4 h < 1 h |  |
| epyc2 | dpkit-slw_st_a_v1__clb036e152-2679040 | slw_st_a_v1 | 5_2_route | 4.3 | last meaningful line 0.0 h ago (149/149 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-881330 | slw_st_a_v1 | 5_2_route | 5.0 | last meaningful line 0.1 h ago (281/282 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc2 | otc-125577-23884 | 125577 | pg_run | 3.8 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t0_16 | tiles_tiles_r23_T_t0_16 | drt | 0.1 | last meaningful line 0.0 h ago (225/225 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t0_24 | tiles_tiles_r23_T_t0_24 | drt | 0.1 | last meaningful line 0.0 h ago (278/278 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t16_19 | tiles_tiles_r23_T_t16_19 | drt | 0.1 | last meaningful line 0.0 h ago (218/218 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t21_10 | tiles_tiles_r23_T_t21_10 | drt | 0.2 | last meaningful line 0.0 h ago (280/280 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t23_17 | tiles_tiles_r23_T_t23_17 | drt | 0.2 | last meaningful line 0.0 h ago (282/282 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t28_10 | tiles_tiles_r23_T_t28_10 | drt | 0.2 | last meaningful line 0.0 h ago (228/228 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t3_24 | tiles_tiles_r23_T_t3_24 | drt | 0.2 | last meaningful line 0.0 h ago (281/281 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t6_10 | tiles_tiles_r23_T_t6_10 | drt | 0.0 | last meaningful line 0.0 h ago (212/212 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q01-2702418 | cbf_q01 | 5_2_route | 7.9 | last meaningful line 0.2 h ago (277/278 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | dpkit-cbn_q00__cld7bf7197-2237969 | cbn_q00 | 5_2_route | 8.4 | last meaningful line 0.2 h ago (279/280 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-cbn_q01__cldd6ea846-2443727 | cbn_q01 | postcts_gate_FF | 8.2 | last meaningful line 0.1 h ago (546/546 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-cbx_q10__cl94a12200_h-869684 | cbx_q10 | 6_report | 9.7 | last meaningful line 0.0 h ago (142/142 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvf60ac9dc-252134 | col_h10_r0_p1__t1 | 5_1_grt | 12.9 | last meaningful line 0.3 h ago (1178/1178 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-4175519 | col_h9_r0_p1__t1 | 5_1_grt | 13.1 | last meaningful line 2.7 h ago (1287/2318 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv70731479-4077115 | col_h9_r0_p4__t1 | 5_1_grt | 16.1 | last meaningful line 1.5 h ago (1287/2325 lines) | YOUNG: evidence 2.7 h < 6 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pv8995e794-4141892 | col_h9_r0_p5__t1 | 5_1_grt | 16.1 | grt_hold_TNS best 40401.6 last 40401.6 rows 7 | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-2848801 | col_h9_r0_p5__t1 | tt_setup_repair_grt | 16.6 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pvf731e6ec-4166529 | col_h9_r0_p5__t1 | postcts_gate_TT | 16.0 | last meaningful line 0.0 h ago (665/665 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9c5966b7-4010963 | col_h9_r1__t1 | 5_2_route | 16.2 | drt_violations best 102564 last 102564 rows 1 | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-3472290 | col_h9_r1__t1 | 5_2_route | 16.4 | last meaningful line 0.5 h ago (1286/1287 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-4116055 | col_h9_r1__t1 | 5_2_route | 16.1 | drt_violations best 193428 last 193428 rows 1 | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv9cc104a8-2028120 | col_h9_r2__t1 | 5_2_route | 14.5 | drt_violations best 7200 last 7200 rows 3 | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvaa9a1324-2009315 | col_h9_r2__t1 | 5_2_route | 14.5 | drt_violations best 61651 last 61651 rows 1 | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvb3f647ea-2032774 | col_h9_r2__t1 | 5_2_route | 14.5 | drt_violations best 114035 last 114035 rows 1 | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v7e-1579911 | kv3_pv_v7e | pregrt_ff_hold | 12.0 | repair_TNS best 9750.82 last 9750.82 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v8-4095288 | kv3_pv_v8 | 5_2_route | 16.1 | last meaningful line 0.7 h ago (280/281 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t3-493619 | serdes__t3 | 5_2_route | 15.7 | last meaningful line 0.3 h ago (297/297 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | drdfull_u1_kv_c0d7_drt | drdfull_u1_kv_c0d7_drt | - | 62.6 |  | NO-DATA: no log found |  |
| epyc7 | otc-3676222-20755 | 3676222 | gen_lint_yosys | 0.6 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pva3a8bfd1-1697586 | col_h10_r1__t1 | 5_2_route | 15.6 | last meaningful line 0.3 h ago (1283/1284 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-571319 | col_h10_r1__t1 | 5_2_route | 16.0 | last meaningful line 0.0 h ago (1280/1280 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-606450 | col_h10_r1__t1 | 5_2_route | 16.0 | last meaningful line 0.1 h ago (1280/1280 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-4173369 | col_h9_r0_p4__t1 | pregrt_ff_hold | 5.5 | repair_TNS best 123184 last 123184 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-1039337 | col_h9_r0_p5__t1 | 5_1_grt | 15.8 | last meaningful line 4.2 h ago (1287/2335 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p6__t1__pv0012ba28-927736 | col_h9_r0_p6__t1 | 5_2_route | 15.9 | drt_violations best 55202 last 55202 rows 1 | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5bdf9f51-2687254 | col_h9_r1__t1 | 5_1_grt | 13.5 | last meaningful line 0.2 h ago (2323/3449 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-2167318 | col_h9_r1__t1 | 5_2_route | 16.8 | last meaningful line 0.3 h ago (1292/1293 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-573780 | col_h9_r1__t1 | 5_2_route | 16.0 | last meaningful line 0.3 h ago (1284/1285 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-606550 | col_h9_r1__t1 | 5_1_grt | 16.0 | last meaningful line 0.1 h ago (3568/3600 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-835162 | col_h9_r1__t1 | 5_1_grt | 15.9 | last meaningful line 0.1 h ago (3568/3600 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pvee46d7b8-812799 | col_h9_r1__t1 | 5_2_route | 15.9 | last meaningful line 0.3 h ago (1296/1297 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv2833ee2b-1010651 | col_h9_r2__t1 | 5_2_route | 15.8 | drt_violations best 23810 last 23810 rows 2 | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pva119e808-1662603 | col_h9_r2__t1 | 5_2_route | 15.6 | drt_violations best 23404 last 23404 rows 2 | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvb7e88dd2-756694 | col_h9_r2__t1 | 5_2_route | 15.9 | drt_violations best 23404 last 23404 rows 2 | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-823716 | col_h9_r2__t1 | pregrt_ff_hold | 3.1 | repair_TNS best 65310.2 last 65310.2 rows 160 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pve0bffaf8-770920 | col_h9_r2__t1 | 5_2_route | 15.9 | drt_violations best 27443 last 27443 rows 2 | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvf9c773d5-1030541 | col_h9_r2__t1 | 5_2_route | 15.8 | drt_violations best 62762 last 62762 rows 1 | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p4-4169238 | kv3_hg_v1p4 | 5_1_grt | 5.5 | last meaningful line 0.3 h ago (320/322 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v1e-2665055 | kv3_pv_v1e | 5_1_grt | 13.5 | last meaningful line 0.8 h ago (278/1284 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v2-1793570 | kv3_pv_v2 | pregrt_ff_hold | 15.6 | repair_TNS best 312125 last 312125 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc8 | dpkit-ot_s81sl_leaf__t23-3245123 | ot_s81sl_leaf__t23 | 5_1_grt | 6.0 | last meaningful line 0.5 h ago (1321/1914 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | otc-3492356-3497 | 3492356 | signoff | 1.7 | last meaningful line 1.6 h ago (2/2 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pv6a7ae122-2775196 | col_h10_r1__t1 | 5_1_grt | 13.3 | last meaningful line 0.0 h ago (1172/1172 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-2898598 | col_h9_r0_p1__t1 | 5_1_grt | 13.2 | last meaningful line 2.0 h ago (1289/2314 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-3738937 | col_h9_r0_p2__t1 | 5_1_grt | 22.7 | last meaningful line 1.5 h ago (1288/2303 lines) | YOUNG: evidence 2.1 h < 6 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-3693358 | col_h9_r0_p2__t1 | 5_2_route | 20.2 | last meaningful line 0.2 h ago (1305/1306 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11dcdcd2-2885860 | col_h9_r1__t1 | postcts_gate_FF | 13.2 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-3860431 | col_h9_r1__t1 | 5_2_route | 15.8 | drt_violations best 176451 last 176451 rows 1 | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-2812465 | col_h9_r1__t1 | 5_2_route | 16.4 | last meaningful line 0.2 h ago (1288/1289 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-2814666 | col_h9_r1__t1 | 5_2_route | 16.4 | drt_violations best 180234 last 180234 rows 1 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv9e92407b-2881582 | col_h9_r2__t1 | 5_2_route | 13.2 | drt_violations best 5957 last 5957 rows 3 | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc9 | dpkit-coll_core-3620064 | coll_core | tt_setup_repair | 4.4 | repair_Violations best 3470 last 3470 rows 43 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v3-1968470 | kv3_pv_v3 | pregrt_ff_hold | 10.2 | repair_TNS best 146682 last 146682 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc9 | dpkit-kv3_pv_v5ne-2151999 | kv3_pv_v5ne | 5_1_grt | 13.9 | last meaningful line 1.0 h ago (284/1291 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v8e-1271073 | kv3_pv_v8e | tt_setup_repair | 2.2 | repair_TNS best 208.629 last 208.629 rows 227 | YOUNG: stage 0.7 h < 1 h |  |
| epyc9 | dpkit-kv3_pve-1717115 | kv3_pve | tt_setup_repair | 1.8 | repair_TNS best 3994.77 last 3994.77 rows 14 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-3454223 | ot_s81sl_leaf__t74 | 5_1_grt | 4.6 | last meaningful line 0.0 h ago (160/160 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v1__clb036e152-2280782 | slw_st_a_v1 | 5_2_route | 10.0 | drt_violations best 73370 last 73370 rows 1 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-2279244 | slw_st_a_v1 | 5_2_route | 10.0 | drt_violations best 112479 last 112479 rows 1 | YOUNG: evidence 2.4 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv6882e5ea-3334040 | col_h9_r0_p2__t1 | 5_1_grt | 19.1 | last meaningful line 2.8 h ago (1288/2305 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pve183b536-3208216 | col_h9_r0_p2__t1 | 5_1_grt | 19.2 | last meaningful line 0.8 h ago (1288/2294 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv2744f675-3253918 | col_h9_r0_p2__t1 | 5_1_grt | 19.2 | last meaningful line 0.5 h ago (1287/2293 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-2219152 | col_h9_r0_p2__t1 | postcts_gate_TT | 23.8 | last meaningful line 0.0 h ago (936/936 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-1552975 | col_h9_r0_p2__t1 | 5_2_route | 24.9 | last meaningful line 0.1 h ago (1161/1161 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pvec137455-3323566 | col_h9_r0_p4__t1 | 5_1_grt | 19.1 | last meaningful line 1.0 h ago (1287/2310 lines) | YOUNG: evidence 2.0 h < 6 h |  |
| intel1 | dpkit-col_h9_r0_p5__t1__pv5c8f2166-3248548 | col_h9_r0_p5__t1 | 5_1_grt | 19.2 | repair_TNS best 19578.8 last 19578.8 rows 1 | YOUNG: evidence 5.7 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p5__t1__pvc93af856-3284237 | col_h9_r0_p5__t1 | postcts_gate_FF | 19.2 | last meaningful line 0.0 h ago (53280/53280 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11c696bc-413828 | col_h9_r1__t1 | pregrt_ff_hold | 9.6 | repair_TNS best 247487 last 247487 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv534ef85e-2798058 | col_h9_r1__t1 | 5_2_route | 22.1 | last meaningful line 0.2 h ago (1292/1293 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv70f04488-3137415 | col_h9_r1__t1 | 5_2_route | 21.9 | last meaningful line 0.2 h ago (1292/1293 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv4937edd4-2515459 | col_h9_r2__t1 | 5_2_route | 16.5 | drt_violations best 103214 last 103214 rows 1 | YOUNG: evidence 5.6 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v2ne-2164437 | kv3_pv_v2ne | 5_1_grt | 22.3 | last meaningful line 1.0 h ago (282/1288 lines) | YOUNG: evidence 2.1 h < 6 h |  |
| intel1 | dpkit-sle_fw_v2__cl69f5e854-1932528 | sle_fw_v2 | 5_2_route | 24.8 | last meaningful line 0.5 h ago (306/307 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| intel1 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-25234 | sle_hc0 | hat_gate_after_FF | 12.8 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-2511657 | sle_st_a_v2 | 5_1_grt | 3.8 | last meaningful line 0.1 h ago (2004/2021 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel1 | dpkit-sle_su_l1__cl5ea486db-1676305 | sle_su_l1 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (3845/3845 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel1 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-1236733 | slw_fe_v1 | 4_1_cts | 1.1 | last meaningful line 0.1 h ago (108/108 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | - | 81.0 |  | NO-DATA: no log found |  |
| intel1 | eco2-base-3790575 | eco2-base | signoff | 2.6 | last meaningful line 2.5 h ago (4/4 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel1 | so_990524_ff_90350 | so_990524_ff_90350 | signoff | 1.3 |  | NO-DATA: empty log |  |
| intel2 | dpkit-cbf_q00__cl870de686-1875629 | cbf_q00 | postcts_gate_TT | 5.5 | last meaningful line 0.0 h ago (24/24 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-cbf_q01-1335688 | cbf_q01 | 5_2_route | 5.9 | last meaningful line 0.0 h ago (147/147 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-cbn_q01__cldd6ea846-1374674 | cbn_q01 | hat_gate_before_TT | 3.8 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-col_h10_r0_p4__t1__pvc9270d09-1441481 | col_h10_r0_p4__t1 | 5_1_grt | 5.8 | last meaningful line 4.8 h ago (1287/2320 lines) | YOUNG: evidence 5.8 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvc1b82625-3688329 | col_h9_r0_p5__t1 | 5_2_route | 21.8 | last meaningful line 0.1 h ago (1290/1290 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | dpkit-coll_core-571002 | coll_core | 5_1_grt | 6.3 | last meaningful line 1.2 h ago (277/1287 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel2 | dpkit-serdes__t1__clb45db5be-1946368 | serdes__t1 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (351/351 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2142807 | serdes__t1 | 5_2_route | 10.1 | last meaningful line 0.2 h ago (302/303 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-411884 | slw_fe_v1 | 4_1_cts | 4.0 | last meaningful line 0.1 h ago (9315/9315 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| intel2 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-1454262 | slw_fw_v1 | 5_1_grt | 5.8 | last meaningful line 0.1 h ago (3006/3040 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t4-3998553 | svc_hi_dsdv_svc_rs__t4 | 4_1_cts | 4.1 | last meaningful line 0.1 h ago (7196/7196 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t4-83317 | svc_hi_dsdv_svc_rs__t4 | 4_1_cts | 1.6 | last meaningful line 0.0 h ago (318/318 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_l1__clcc9d0155-1174440 | slw_su_l1 | 5_2_route | 9.2 |  | KEEP: qwen_compute_qc_r002m_1201_ttclk/items/slw_su_l1__clcc9d0155/attempt_5/	QC-FIX	F |  |
| epyc13 | dpkit-hd_lep0N_w-519219 | hd_lep0N_w | 5_1_grt | 23.7 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc13 | dpkit-sle_st_a_v2__pv4242de79-2245130 | sle_st_a_v2 | 5_2_route | 22.7 |  | KEEP: qwen_compute_qc_r002m_1201_ttclk/items/sle_st_a_v2__pv4242de79/attempt_3/	QC-FIX |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-1913872 | col_h9_r1__t1 | 5_2_route | 6.2 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3425163 | col_h9_r1__t1 | 5_2_route | 24.1 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3389339 | col_h9_r1__t1 | 5_2_route | 9.9 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-3272929 | col_h10_r1__t1 | 5_2_route | 17.6 | drt_violations best 61 last 62 rows 42 | before-window best 139139, window best 61 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvbca8d846-48442 | col_h9_r0_p5__t1 | 5_1_grt | 20.1 | repair_TNS best 18498.8 last 18498.8 rows 12 | before-window best 20345.8, window best 18498.8 | PROGRESS: repair_TNS improved 9.1 % in window |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2f96c04f-1046449 | col_h9_r1__t1 | 5_2_route | 19.3 | drt_violations best 5910 last 5910 rows 11 | before-window best 168754, window best 5910 | PROGRESS: drt_violations improved 96.5 % in window |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-3781662 | col_h9_r1__t1 | 5_2_route | 20.5 | drt_violations best 23509 last 23509 rows 4 | before-window best 188235, window best 23509 | PROGRESS: drt_violations improved 87.5 % in window |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-3421190 | col_h9_r1__t1 | 5_2_route | 17.5 | drt_violations best 20144 last 20144 rows 4 | before-window best 193428, window best 20144 | PROGRESS: drt_violations improved 89.6 % in window |  |
| epyc13 | dpkit-cbx_q10__cl94a12200_h-4128682 | cbx_q10 | tt_setup_repair_grt | 3.3 | repair_Violations best 0 last 0 rows 11 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv622a6f97-2161455 | col_h9_r0_p2__t1 | 5_1_grt | 18.5 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-1629728 | col_h9_r0_p2__t1 | 5_2_route | 27.2 | drt_violations best 164333 last 164333 rows 2 | before-window best 484697, window best 164333 | PROGRESS: drt_violations improved 66.1 % in window |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv11b73b67-3482533 | col_h9_r0_p2__t1 | 5_2_route | 24.4 | drt_violations best 308 last 309 rows 52 | before-window best 125936, window best 308 | PROGRESS: drt_violations improved 99.8 % in window |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-2187411 | col_h9_r1__t1 | 5_2_route | 18.4 | drt_violations best 9808 last 9808 rows 9 | before-window best 167306, window best 9808 | PROGRESS: drt_violations improved 94.1 % in window |  |
| epyc13 | dpkit-serdes__t1__clb45db5be-2204033 | serdes__t1 | 5_2_route | 18.4 | drt_violations best 19392 last 19392 rows 7 | before-window best 245148, window best 19392 | PROGRESS: drt_violations improved 92.1 % in window |  |
| epyc13 | dpkit-serdes__t3-1274369 | serdes__t3 | 5_2_route | 29.6 | drt_violations best 109 last 109 rows 32 | before-window best 166, window best 109 | PROGRESS: drt_violations improved 34.3 % in window |  |
| epyc2 | dpkit-sle_stm_v1__cl27746664-2547930 | sle_stm_v1 | 5_2_route | 5.9 | drt_violations best 0 last 0 rows 9 | PROGRESS: drt_violations reached 0 |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv7b8853b5-2026615 | col_h9_r2__t1 | 5_2_route | 14.5 | drt_violations best 59375 last 59375 rows 1 | before-window best 59375, window best 59375 | PROGRESS: drt_violations: active iteration at 45115 < best completed total 59375 (in-itera |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv7c30fd4e-2028762 | col_h9_r2__t1 | 5_2_route | 14.5 | drt_violations best 24095 last 24095 rows 2 | before-window best 108925, window best 24095 | PROGRESS: drt_violations improved 77.9 % in window |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvb11188eb-701913 | col_h9_r2__t1 | 5_2_route | 15.5 | drt_violations best 62762 last 62762 rows 1 | before-window best 62762, window best 62762 | PROGRESS: drt_violations: active iteration at 48039 < best completed total 62762 (in-itera |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvd60e699f-2031075 | col_h9_r2__t1 | 5_2_route | 14.5 | drt_violations best 199 last 232 rows 30 | before-window best 59026, window best 199 | PROGRESS: drt_violations improved 99.7 % in window |  |
| epyc7 | dpkit-kv3_sys_c-1929075 | kv3_sys_c | 5_2_route | 14.6 | drt_violations best 239535 last 239535 rows 1 | before-window best 239535, window best 239535 | PROGRESS: drt_violations: active iteration at 88385 < best completed total 239535 (in-iter |  |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-1206084 | sle_ctl | 4_1_cts | 6.3 | last meaningful line 0.7 h ago (16074/16074 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-3224980 | sle_st_a_v2 | 5_2_route | 13.8 | drt_violations best 43421 last 43421 rows 2 | before-window best 109995, window best 43421 | PROGRESS: drt_violations improved 60.5 % in window |  |
| epyc7 | drcabort-keepout-2757748 | drcabort-keepout | route | 11.3 | last meaningful line 0.2 h ago (329/329 lines) | PROGRESS: log still growing |  |
| epyc7 | kvcore-kv3_hgcol_o__319.68x1520.64_-2946074 | kvcore-kv3_hgcol_o__319.68x1520.64_ | 5_1_grt | 11.2 | repair_TNS best 0 last 0 rows 97 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | kvcore-kv3_hgcol_o__319.68x1520.64_-3524467 | kvcore-kv3_hgcol_o__319.68x1520.64_ | 5_1_grt | 7.2 | repair_TNS best 6144.28 last 6144.28 rows 27 | before-window best 15775.1, window best 6144.28 | PROGRESS: repair_TNS improved 61.1 % in window |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvee6f8140-2713401 | col_h9_r0_p5__t1 | 5_1_grt | 16.6 | repair_TNS best 0 last 0 rows 21 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2ec9c8a9-2792647 | col_h9_r1__t1 | 5_1_grt | 13.4 | repair_TNS best 0 last 0 rows 4 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv58f6356d-2786714 | col_h9_r1__t1 | 5_1_grt | 13.4 | repair_TNS best 0 last 0 rows 2 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf1445dce-1035477 | col_h9_r2__t1 | 5_2_route | 15.8 | drt_violations best 16495 last 16495 rows 3 | before-window best 113843, window best 16495 | PROGRESS: drt_violations improved 85.5 % in window |  |
| epyc8 | dpkit-kv3_hg_v1p3__r8c662a835-34542 | kv3_hg_v1p3__r8c662a835 | pregrt_ff_hold | 5.5 | repair_Violations best 2166 last 2166 rows 59 | before-window best 68588, window best 2166 | PROGRESS: repair_Violations improved 96.8 % in window |  |
| epyc9 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvec003743-2775215 | col_h10_r2__t1 | 5_2_route | 13.3 | drt_violations best 9131 last 9131 rows 4 | before-window best 115412, window best 9131 | PROGRESS: drt_violations improved 92.1 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-30382 | col_h9_r1__t1 | 5_2_route | 29.5 | drt_violations best 327 last 640 rows 28 | before-window best 474, window best 327 | PROGRESS: drt_violations improved 31.0 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-145715 | col_h9_r1__t1 | 5_2_route | 20.0 | drt_violations best 20144 last 20144 rows 4 | before-window best 193428, window best 20144 | PROGRESS: drt_violations improved 89.6 % in window |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv1aac64f0-346266 | col_h9_r2__t1 | 5_2_route | 15.2 | drt_violations best 440 last 440 rows 13 | before-window best 104956, window best 440 | PROGRESS: drt_violations improved 99.6 % in window |  |
| epyc9 | dpkit-coll_ft__cla4a25d77-2420592 | coll_ft | 5_1_grt | 1.0 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc9 | dpkit-kv3_hgi-2689524 | kv3_hgi | tt_setup_repair | 0.6 | repair_Violations best 0 last 0 rows 22 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-930420 | slw_st_a_v1 | 5_2_route | 24.2 | drt_violations best 7 last 7 rows 44 | before-window best 63, window best 7 | PROGRESS: drt_violations improved 88.9 % in window |  |
| intel1 | dpkit-col_h9_r2__t1__cl774acf45__pv11b6518d-3169002 | col_h9_r2__t1 | 5_2_route | 19.2 | drt_violations best 552 last 552 rows 11 | before-window best 113458, window best 552 | PROGRESS: drt_violations improved 99.5 % in window |  |
| intel1 | dpkit-kv3_pv-1907360 | kv3_pv | 5_2_route | 24.8 | drt_violations best 326620 last 326620 rows 1 | before-window best 326620, window best 326620 | PROGRESS: drt_violations: active iteration at 268286 < best completed total 326620 (in-ite |  |
| intel1 | dpkit-sle_sc_v1__cl115da35f-2082724 | sle_sc_v1 | 5_2_route | 24.7 | drt_violations best 65 last 65 rows 8 | before-window best 165499, window best 65 | PROGRESS: drt_violations improved 100.0 % in window |  |
| intel2 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv775e5cef-2228626 | col_h9_r0_p4__t1 | 5_2_route | 10.0 | drt_violations best 54466 last 54466 rows 3 | before-window best 274114, window best 54466 | PROGRESS: drt_violations improved 80.1 % in window |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-4179628 | col_h9_r1__t1 | 5_2_route | 9.7 | drt_violations best 12760 last 12760 rows 6 | before-window best 186573, window best 12760 | PROGRESS: drt_violations improved 93.2 % in window |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-3692074 | col_h9_r1__t1 | 5_2_route | 21.8 | drt_violations best 20157 last 20157 rows 5 | before-window best 189376, window best 20157 | PROGRESS: drt_violations improved 89.4 % in window |  |
