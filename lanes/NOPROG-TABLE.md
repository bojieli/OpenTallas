# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-04 10:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 12, 'GRT-LABEL': 22, 'YOUNG': 124, 'NO-DATA': 9, 'KEEP': 4, 'PROGRESS': 31}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-serdes__t15__cla3d02796-1080181 | serdes__t15 | 5_1_grt | 28.1 | last meaningful line 8.2 h ago (287/1339 lines) | NO-PROGRESS: no new non-iteration log line for 8.2 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-1338446 | col_h10_r0_p1__t1 | 5_1_grt | 24.4 | last meaningful line 12.0 h ago (1293/2336 lines) | NO-PROGRESS: no new non-iteration log line for 12.0 h | REPORT-ONLY: lane-own kit (S81-NNFD-R3 decides; ne |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | 5_1_grt | 24.4 | last meaningful line 10.2 h ago (1293/2335 lines) | NO-PROGRESS: no new non-iteration log line for 10.2 h | REPORT-ONLY: lane-own kit (S81-NNFD-R3 decides; ne |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 72.0 | drt_violations best 5 last 5 rows 48 | before-window best 5, window best - | NO-PROGRESS: no new drt_violations row in 6 h | REPORT-ONLY: lane-own kit (S81-COLROUTE-HOPS decid |
| epyc9 | dpkit-col_h10_r0_p4__t1__pv5b623e07-2892957 | col_h10_r0_p4__t1 | 5_1_grt | 12.9 | last meaningful line 6.0 h ago (1287/2324 lines) | NO-PROGRESS: no new non-iteration log line for 6.0 h | REPORTED (cancel next pass) |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 62.2 | last meaningful line 9.4 h ago (1518/1518 lines) | NO-PROGRESS: no new non-iteration log line for 9.4 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel2 | dpkit-serdes__t12-1999825 | serdes__t12 | 5_2_route | 65.7 | drt_violations best 4307 last 6529 rows 25 | before-window best 4307, window best 6529 | NO-PROGRESS: drt_violations best 6529 vs 4307 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t15__cla3d02796-1974965 | serdes__t15 | 5_1_grt | 65.7 | last meaningful line 35.7 h ago (288/1379 lines) | NO-PROGRESS: no new non-iteration log line for 35.7 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 65.7 | last meaningful line 54.6 h ago (281/1374 lines) | NO-PROGRESS: no new non-iteration log line for 54.6 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 65.6 | last meaningful line 53.8 h ago (282/1363 lines) | NO-PROGRESS: no new non-iteration log line for 53.8 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-3121679 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 68.7 | last meaningful line 20.9 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.9 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-3797706 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 68.6 | last meaningful line 20.9 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.9 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv67036687-3039780 | col_h10_r0_p1__t1 | 5_1_grt | 14.1 | grt rounds 2 overflow 5:123627 -> 10:3805 | GRT-LABEL: DESIGN-FAIL: overflow 3805 at round 10 > 1000 |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv110cabb8-3488188 | col_h9_r0_p3__t1 | 5_1_grt | 17.0 | grt rounds 5 overflow 5:105243 -> 10:3835 -> 15:2656 -> 20:2566 -> 25:2153 | GRT-LABEL: DESIGN-FAIL: overflow 3835 at round 10 > 1000 |  |
| epyc10 | dpkit-kv3_pv_v5ne-3479826 | kv3_pv_v5ne | 5_1_grt | 17.0 | grt rounds 2 overflow 5:63495 -> 10:43361 | GRT-LABEL: DESIGN-FAIL: overflow 43361 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hgi_v3-1838689 | kv3_hgi_v3 | 5_1_grt | 5.7 | grt rounds 2 overflow 5:50669 -> 10:23638 | GRT-LABEL: DESIGN-FAIL: overflow 23638 at round 10 > 1000 |  |
| epyc2 | dpkit-sle_su_c-1623927 | sle_su_c | 5_1_grt | 5.8 | grt rounds 2 overflow 5:13843 -> 10:4011 | GRT-LABEL: DESIGN-FAIL: overflow 4011 at round 10 > 1000 |  |
| epyc7 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-4168697 | col_h10_r0_p1__t1 | 5_1_grt | 12.6 | grt rounds 2 overflow 5:125823 -> 10:5751 | GRT-LABEL: DESIGN-FAIL: overflow 5751 at round 10 > 1000 |  |
| epyc7 | dpkit-kv3_hg-4077108 | kv3_hg | 5_1_grt | 15.6 | grt rounds 2 overflow 5:53021 -> 10:42659 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-138317 | col_h10_r0_p1__t1 | 5_1_grt | 75.7 | grt rounds 10 overflow 25:7290 -> 30:4352 -> 35:4047 -> 40:4454 -> 45:4375 -> 50:4198 | GRT-LABEL: DESIGN-FAIL: overflow 12441 at round 10 > 1000 |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv1a6ec9c2-835968 | col_h10_r1__t1 | 5_1_grt | 15.4 | grt rounds 4 overflow 5:29888 -> 10:17931 -> 15:12051 -> 20:11421 | GRT-LABEL: DESIGN-FAIL: overflow 17931 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1p3__r81da466fe-1783415 | kv3_hg_v1p3__r81da466fe | 5_1_grt | 15.1 | grt rounds 2 overflow 5:73412 -> 10:49154 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-kv3_hg_v1p5-3469373 | kv3_hg_v1p5 | 5_1_grt | 15.9 | grt rounds 2 overflow 5:72008 -> 10:49432 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-kv3_hg_v1p6-1820094 | kv3_hg_v1p6 | 5_1_grt | 17.7 | grt rounds 2 overflow 5:58714 -> 10:42356 | GRT-LABEL: DESIGN-FAIL: overflow 42356 at round 10 > 1000 |  |
| epyc8 | dpkit-ot_s81sl_leaf__t23-3373917 | ot_s81sl_leaf__t23 | 5_1_grt | 5.4 | grt rounds 2 overflow 5:3981 -> 10:1004 | GRT-LABEL: DESIGN-FAIL: overflow 1004 at round 10 > 1000 |  |
| epyc9 | dpkit-col_h10_r0_p1__t1__cl911743eb-2265580 | col_h10_r0_p1__t1 | 5_1_grt | 9.8 | grt rounds 3 overflow 5:134769 -> 10:8576 -> 15:6696 | GRT-LABEL: DESIGN-FAIL: overflow 8576 at round 10 > 1000 |  |
| epyc9 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-1948518 | col_h9_r0_p4__t1 | 5_1_grt | 10.0 | grt rounds 2 overflow 5:54251 -> 10:1432 | GRT-LABEL: DESIGN-FAIL: overflow 1432 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hg_v1p2-202633 | kv3_hg_v1p2 | 5_1_grt | 15.1 | grt rounds 2 overflow 5:87637 -> 10:50273 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-kv3_pv_v4e-353695 | kv3_pv_v4e | 5_1_grt | 15.0 | grt rounds 2 overflow 5:61471 -> 10:43444 | GRT-LABEL: DESIGN-FAIL: overflow 43444 at round 10 > 1000 |  |
| intel1 | dpkit-kv3_hgi_v8-150601 | kv3_hgi_v8 | 5_1_grt | 9.1 | grt rounds 2 overflow 5:60042 -> 10:41898 | GRT-LABEL: DESIGN-FAIL: overflow 41898 at round 10 > 1000 |  |
| intel1 | dpkit-kv3_pv_v2ne-2164437 | kv3_pv_v2ne | 5_1_grt | 21.6 | grt rounds 2 overflow 5:60202 -> 10:37389 | GRT-LABEL: DESIGN-FAIL: overflow 37389 at round 10 > 1000 |  |
| intel1 | dpkit-kv3_pv_v3e-1626211 | kv3_pv_v3e | 5_1_grt | 24.1 | grt rounds 2 overflow 5:81270 -> 10:49296 | GRT-LABEL: DESIGN-FAIL: overflow 49296 at round 10 > 1000 |  |
| intel2 | dpkit-cbf_q00__cl870de686-1875629 | cbf_q00 | 5_1_grt | 5.0 | grt rounds 2 overflow 5:2502 -> 10:2003 | GRT-LABEL: DESIGN-FAIL: overflow 2003 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_hg_v1__r88f4bfb40-2173353 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 9.6 | grt rounds 2 overflow 5:46307 -> 10:35324 | GRT-LABEL: DESIGN-FAIL: overflow 35324 at round 10 > 1000 |  |
| epyc10 | dpkit-cbx_q10__cl89936551_h-1485926 | cbx_q10 | 3_3_place_gp | 0.5 | overflow best 0.3615 last 0.4003 rows 15 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pve28d14fa-3066939 | col_h10_r1__t1 | 5_2_route | 17.3 | drt_violations best 142831 last 142831 rows 1 | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv1489a898-2425023 | col_h9_r0_p3__t1 | 5_2_route | 21.1 | last meaningful line 0.5 h ago (1307/1308 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-2792101 | col_h9_r0_p4__t1 | 5_1_grt | 14.2 | last meaningful line 1.5 h ago (1289/2334 lines) | YOUNG: evidence 2.2 h < 6 h |  |
| epyc10 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pv3544fb31-4174932 | col_h9_r0_p4__t1 | 5_2_route | 19.7 | drt_violations best 261858 last 261858 rows 1 | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv047ea3b3-2994673 | col_h9_r1__t1 | 5_2_route | 14.1 | last meaningful line 0.3 h ago (1290/1291 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv15cef3f7-3027340 | col_h9_r1__t1 | 5_2_route | 14.1 | last meaningful line 0.3 h ago (1292/1293 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-3359163 | col_h9_r1__t1 | 5_2_route | 17.1 | drt_violations best 188235 last 188235 rows 1 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc10 | dpkit-sle_fw_v1__clf58b4dfb-3832581 | sle_fw_v1 | 5_2_route | 19.9 | drt_violations best 70649 last 70649 rows 1 | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-3714565 | slw_fe_v2 | 5_2_route | 20.0 | drt_violations best 10779 last 10779 rows 3 | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc10 | dpkit-slw_hc2__cla3497502__cl16607c7a-1405994 | slw_hc2 | 3_3_place_gp | 0.6 | last meaningful line 0.1 h ago (58/58 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | eco2-base-162238 | eco2-base | - | 5.7 |  | NO-DATA: no log found |  |
| epyc2 | dpkit-cbf_q11-2274623 | cbf_q11 | 5_2_route | 5.5 | drt_violations best 41424 last 41424 rows 1 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc2 | dpkit-cbn_q01__cld9ff4c40-3216231 | cbn_q01 | postcts_gate_FF | 5.2 | last meaningful line 0.0 h ago (878/878 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-cbn_q11__cl49ae4555-2277607 | cbn_q11 | 5_2_route | 5.5 | last meaningful line 0.2 h ago (285/286 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc2 | dpkit-cbx_q10__cl89936551-2233620 | cbx_q10 | 5_2_route | 4.0 | last meaningful line 0.2 h ago (280/281 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-3714414 | col_h9_r1__t1 | 5_2_route | 15.8 | last meaningful line 0.2 h ago (1294/1295 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b-3720358 | col_h9_r1__t1 | 5_2_route | 15.8 | last meaningful line 0.2 h ago (1296/1297 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv7466df46-3916992 | col_h9_r1__t1 | postcts_gate_FF | 9.1 | last meaningful line 0.0 h ago (597/597 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-glue-1608288 | glue | postcts_gate_TT | 5.8 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-1847464 | sle_hc0 | 5_1_grt | 5.7 | last meaningful line 0.0 h ago (173/173 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc2 | dpkit-sle_st_a_v1__cl67389ecd-1228801 | sle_st_a_v1 | 5_2_route | 5.9 | drt_violations best 73178 last 73178 rows 1 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc2 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-3454620 | sle_st_a_v1 | 5_2_route | 5.1 | drt_violations best 7 last 7 rows 22 | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc2 | dpkit-sle_stm_v1__cl27746664-2547930 | sle_stm_v1 | 5_2_route | 5.4 | drt_violations best 8868 last 8868 rows 2 | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2277653 | slw_fe_v1 | tt_setup_repair | 5.5 | repair_TNS best 5.712 last 5.712 rows 1293 | YOUNG: stage 0.5 h < 1 h |  |
| epyc2 | dpkit-slw_st_a_v1__clb036e152-2679040 | slw_st_a_v1 | postcts_gate_FF | 3.8 | last meaningful line 0.1 h ago (537/537 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-881330 | slw_st_a_v1 | 5_2_route | 4.5 | last meaningful line 0.1 h ago (273/274 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc2 | otc-125577-23884 | 125577 | pg_run | 3.3 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t10_14 | tiles_tiles_r23_T_t10_14 | drt | 0.1 | last meaningful line 0.0 h ago (217/217 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t10_7 | tiles_tiles_r23_T_t10_7 | drt | 0.3 | last meaningful line 0.0 h ago (292/292 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t16_24 | tiles_tiles_r23_T_t16_24 | drt | 0.2 | last meaningful line 0.0 h ago (292/292 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t17_12 | tiles_tiles_r23_T_t17_12 | drt | 0.0 | last meaningful line 0.0 h ago (213/213 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t1_22 | tiles_tiles_r23_T_t1_22 | drt | 0.2 | last meaningful line 0.0 h ago (274/274 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t22_10 | tiles_tiles_r23_T_t22_10 | drt | 0.2 | last meaningful line 0.0 h ago (282/282 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t28_5 | tiles_tiles_r23_T_t28_5 | drt | 0.2 | last meaningful line 0.0 h ago (289/289 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t3_12 | tiles_tiles_r23_T_t3_12 | drt | 0.1 | last meaningful line 0.0 h ago (221/221 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q01-2702418 | cbf_q01 | 5_2_route | 7.4 | last meaningful line 0.0 h ago (267/267 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-cbn_q00__cld7bf7197-2237969 | cbn_q00 | 5_2_route | 7.9 | last meaningful line 0.3 h ago (151/151 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-cbn_q01__cldd6ea846-2443727 | cbn_q01 | postcts_gate_TT | 7.7 | last meaningful line 0.0 h ago (1150/1150 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-cbx_q10__cl94a12200_h-869684 | cbx_q10 | 5_2_route | 9.2 | drt_violations best 4092 last 4092 rows 2 | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc7 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvf60ac9dc-252134 | col_h10_r0_p1__t1 | 5_1_grt | 12.4 | last meaningful line 0.0 h ago (1170/1170 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-4175519 | col_h9_r0_p1__t1 | 5_1_grt | 12.6 | last meaningful line 2.2 h ago (1287/2315 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv70731479-4077115 | col_h9_r0_p4__t1 | 5_1_grt | 15.6 | last meaningful line 1.0 h ago (1287/2317 lines) | YOUNG: evidence 2.2 h < 6 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pv8995e794-4141892 | col_h9_r0_p5__t1 | 5_1_grt | 15.6 | repair_TNS best 43894.5 last 43894.5 rows 1 | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pvf731e6ec-4166529 | col_h9_r0_p5__t1 | 5_1_grt | 15.5 | last meaningful line 0.1 h ago (3661/3693 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9c5966b7-4010963 | col_h9_r1__t1 | 5_2_route | 15.7 | last meaningful line 0.4 h ago (1296/1297 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-3472290 | col_h9_r1__t1 | 5_2_route | 15.9 | last meaningful line 0.8 h ago (1284/1285 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-4116055 | col_h9_r1__t1 | 5_2_route | 15.6 | drt_violations best 193428 last 193428 rows 1 | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv7b8853b5-2026615 | col_h9_r2__t1 | 5_2_route | 14.0 | drt_violations best 59375 last 59375 rows 1 | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv7c30fd4e-2028762 | col_h9_r2__t1 | 5_2_route | 14.0 | drt_violations best 24095 last 24095 rows 2 | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv9cc104a8-2028120 | col_h9_r2__t1 | 5_2_route | 14.0 | drt_violations best 11593 last 11593 rows 2 | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvaa9a1324-2009315 | col_h9_r2__t1 | 5_2_route | 14.0 | last meaningful line 1.0 h ago (1292/1293 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvb11188eb-701913 | col_h9_r2__t1 | 5_2_route | 15.0 | drt_violations best 62762 last 62762 rows 1 | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvb3f647ea-2032774 | col_h9_r2__t1 | 5_2_route | 14.0 | drt_violations best 114035 last 114035 rows 1 | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvd60e699f-2031075 | col_h9_r2__t1 | 5_2_route | 14.0 | drt_violations best 5957 last 5957 rows 3 | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v7e-1579911 | kv3_pv_v7e | tt_setup_repair | 11.5 | repair_TNS best 61.638 last 61.638 rows 859 | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v8-4095288 | kv3_pv_v8 | 5_2_route | 15.6 | last meaningful line 0.3 h ago (279/279 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t3-493619 | serdes__t3 | 5_2_route | 15.2 | last meaningful line 0.1 h ago (289/289 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-1206084 | sle_ctl | 4_1_cts | 5.8 | last meaningful line 0.3 h ago (16073/16073 lines) | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc7 | drdfull_u1_kv_c0d7_drt | drdfull_u1_kv_c0d7_drt | - | 62.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-3676222-20755 | 3676222 | gen_lint_yosys | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pva3a8bfd1-1697586 | col_h10_r1__t1 | 5_2_route | 15.1 | last meaningful line 0.1 h ago (1280/1280 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-571319 | col_h10_r1__t1 | postcts_gate_FF | 15.5 | last meaningful line 0.0 h ago (44812/44812 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-606450 | col_h10_r1__t1 | postcts_gate_FF | 15.5 | last meaningful line 0.0 h ago (44812/44812 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-4173369 | col_h9_r0_p4__t1 | pregrt_ff_hold | 5.0 | repair_TNS best 123184 last 123184 rows 1 | YOUNG: evidence 1.6 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-1039337 | col_h9_r0_p5__t1 | 5_1_grt | 15.3 | last meaningful line 3.7 h ago (1287/2332 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvee6f8140-2713401 | col_h9_r0_p5__t1 | 5_1_grt | 16.1 | repair_TNS best 21.13 last 21.13 rows 1 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p6__t1__pv0012ba28-927736 | col_h9_r0_p6__t1 | 5_2_route | 15.4 | drt_violations best 55202 last 55202 rows 1 | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-2167318 | col_h9_r1__t1 | 5_2_route | 16.3 | last meaningful line 0.2 h ago (1288/1289 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-573780 | col_h9_r1__t1 | 5_2_route | 15.5 | last meaningful line 0.1 h ago (1281/1281 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pvee46d7b8-812799 | col_h9_r1__t1 | 5_2_route | 15.4 | last meaningful line 0.2 h ago (1292/1293 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf1445dce-1035477 | col_h9_r2__t1 | 5_2_route | 15.3 | drt_violations best 26359 last 26359 rows 2 | YOUNG: evidence 6.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv2833ee2b-1010651 | col_h9_r2__t1 | 5_2_route | 15.3 | drt_violations best 103214 last 103214 rows 1 | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pva119e808-1662603 | col_h9_r2__t1 | 5_2_route | 15.1 | drt_violations best 104956 last 104956 rows 1 | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvb7e88dd2-756694 | col_h9_r2__t1 | 5_2_route | 15.4 | drt_violations best 104956 last 104956 rows 1 | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-823716 | col_h9_r2__t1 | tt_setup_repair | 2.6 | repair_Violations best 195 last 300 rows 18 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pve0bffaf8-770920 | col_h9_r2__t1 | 5_2_route | 15.4 | drt_violations best 110646 last 110646 rows 1 | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvf9c773d5-1030541 | col_h9_r2__t1 | 5_2_route | 15.3 | drt_violations best 62762 last 62762 rows 1 | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p3__r8c662a835-34542 | kv3_hg_v1p3__r8c662a835 | pregrt_ff_hold | 5.0 | repair_TNS best 944.479 last 944.479 rows 1 | YOUNG: evidence 1.8 h < 2.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p4-4169238 | kv3_hg_v1p4 | 5_1_grt | 5.0 | last meaningful line 0.1 h ago (185/185 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v1e-2665055 | kv3_pv_v1e | 5_1_grt | 13.0 | last meaningful line 0.3 h ago (278/1282 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v2-1793570 | kv3_pv_v2 | pregrt_ff_hold | 15.1 | repair_TNS best 312125 last 312125 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc8 | otc-3492356-3497 | 3492356 | signoff | 1.2 | last meaningful line 1.1 h ago (2/2 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pv6a7ae122-2775196 | col_h10_r1__t1 | hat_gate_before_FF | 13.1 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvec003743-2775215 | col_h10_r2__t1 | 5_2_route | 13.1 | drt_violations best 21592 last 21592 rows 3 | YOUNG: evidence 6.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-2898598 | col_h9_r0_p1__t1 | 5_1_grt | 12.9 | last meaningful line 1.8 h ago (1289/2312 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-3738937 | col_h9_r0_p2__t1 | 5_1_grt | 22.4 | last meaningful line 1.3 h ago (1288/2301 lines) | YOUNG: evidence 1.8 h < 6 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-3693358 | col_h9_r0_p2__t1 | 5_2_route | 20.0 | last meaningful line 0.3 h ago (1303/1304 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11dcdcd2-2885860 | col_h9_r1__t1 | 5_1_grt | 13.0 | last meaningful line 0.0 h ago (3547/3562 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-3860431 | col_h9_r1__t1 | 5_2_route | 15.5 | drt_violations best 176451 last 176451 rows 1 | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-2812465 | col_h9_r1__t1 | 5_2_route | 16.1 | last meaningful line 0.3 h ago (1286/1287 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-2814666 | col_h9_r1__t1 | 5_2_route | 16.1 | drt_violations best 180234 last 180234 rows 1 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv9e92407b-2881582 | col_h9_r2__t1 | 5_2_route | 13.0 | drt_violations best 9597 last 9597 rows 2 | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc9 | dpkit-coll_ft__cla4a25d77-2420592 | coll_ft | 5_1_grt | 0.7 | last meaningful line 0.0 h ago (1563/1569 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi-2689524 | kv3_hgi | 4_1_cts | 0.4 | repair_Remaining best 124267 last 124267 rows 28 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v3-1968470 | kv3_pv_v3 | pregrt_ff_hold | 10.0 | repair_TNS best 146682 last 146682 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc9 | dpkit-kv3_pv_v5ne-2151999 | kv3_pv_v5ne | 5_1_grt | 13.6 | last meaningful line 0.8 h ago (284/1290 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v8e-1271073 | kv3_pv_v8e | tt_setup_repair | 2.0 | repair_TNS best 982.174 last 982.174 rows 122 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-kv3_pve-1717115 | kv3_pve | 4_1_cts | 1.5 | last meaningful line 0.0 h ago (6426/6426 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-3454223 | ot_s81sl_leaf__t74 | pregrt_ff_hold | 4.3 | repair_TNS best 531246 last 531246 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-slw_st_a_v1__clb036e152-2280782 | slw_st_a_v1 | 5_2_route | 9.8 | drt_violations best 73370 last 73370 rows 1 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-2279244 | slw_st_a_v1 | 5_2_route | 9.8 | drt_violations best 112479 last 112479 rows 1 | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel1 | diecomp-ft-hd_lep0N_w-ff-67413 | diecomp-ft-hd_lep0N_w-ff | - | 4.3 |  | NO-DATA: no log found |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv6882e5ea-3334040 | col_h9_r0_p2__t1 | 5_1_grt | 18.4 | last meaningful line 2.0 h ago (1288/2300 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pve183b536-3208216 | col_h9_r0_p2__t1 | 5_1_grt | 18.5 | last meaningful line 0.1 h ago (1288/1289 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv2744f675-3253918 | col_h9_r0_p2__t1 | 5_1_grt | 18.4 | last meaningful line 0.1 h ago (1178/1178 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-2219152 | col_h9_r0_p2__t1 | 5_1_grt | 23.1 | last meaningful line 0.0 h ago (2477/2508 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-1552975 | col_h9_r0_p2__t1 | postcts_gate_FF | 24.2 | last meaningful line 0.0 h ago (936/936 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pvec137455-3323566 | col_h9_r0_p4__t1 | 5_1_grt | 18.4 | last meaningful line 0.3 h ago (1287/2293 lines) | YOUNG: evidence 1.2 h < 6 h |  |
| intel1 | dpkit-col_h9_r0_p5__t1__pv5c8f2166-3248548 | col_h9_r0_p5__t1 | 5_1_grt | 18.4 | repair_TNS best 21912.4 last 21912.4 rows 10 | YOUNG: evidence 4.9 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p5__t1__pvc93af856-3284237 | col_h9_r0_p5__t1 | postcts_gate_FF | 18.4 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11c696bc-413828 | col_h9_r1__t1 | pregrt_ff_hold | 8.8 | repair_TNS best 247487 last 247487 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv534ef85e-2798058 | col_h9_r1__t1 | 5_2_route | 21.4 | last meaningful line 0.5 h ago (1286/1287 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv70f04488-3137415 | col_h9_r1__t1 | 5_2_route | 21.1 | last meaningful line 0.5 h ago (1286/1287 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv4937edd4-2515459 | col_h9_r2__t1 | 5_2_route | 15.7 | drt_violations best 103214 last 103214 rows 1 | YOUNG: evidence 4.8 h < 7.5 h |  |
| intel1 | dpkit-sle_fw_v2__cl69f5e854-1932528 | sle_fw_v2 | 5_2_route | 24.0 | last meaningful line 0.5 h ago (302/303 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| intel1 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-25234 | sle_hc0 | 5_1_grt | 12.0 | last meaningful line 0.0 h ago (1062/1066 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel1 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-2511657 | sle_st_a_v2 | 5_1_grt | 3.1 | last meaningful line 0.0 h ago (157/157 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-1236733 | slw_fe_v1 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (96/96 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | - | 80.2 |  | NO-DATA: no log found |  |
| intel1 | eco2-base-3790575 | eco2-base | signoff | 1.9 | last meaningful line 1.8 h ago (4/4 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel1 | so_990524_ff_90350 | so_990524_ff_90350 | signoff | 0.6 |  | NO-DATA: empty log |  |
| intel1 | so_990524_tt_90350 | so_990524_tt_90350 | signoff | 0.6 |  | NO-DATA: empty log |  |
| intel2 | dpkit-cbf_q01-1335688 | cbf_q01 | postcts_gate_FF | 5.4 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-cbn_q01__cldd6ea846-1374674 | cbn_q01 | 5_1_grt | 3.3 | last meaningful line 0.2 h ago (1984/2038 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | dpkit-col_h10_r0_p4__t1__pvc9270d09-1441481 | col_h10_r0_p4__t1 | 5_1_grt | 5.3 | last meaningful line 4.3 h ago (1287/2318 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvc1b82625-3688329 | col_h9_r0_p5__t1 | 5_2_route | 21.3 | last meaningful line 0.0 h ago (1154/1154 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-coll_core-571002 | coll_core | 5_1_grt | 5.8 | last meaningful line 0.7 h ago (277/1285 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2142807 | serdes__t1 | 5_2_route | 9.6 | last meaningful line 0.2 h ago (298/299 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-411884 | slw_fe_v1 | 4_1_cts | 3.5 | last meaningful line 0.2 h ago (9254/9254 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| intel2 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-1454262 | slw_fw_v1 | 5_1_grt | 5.3 | last meaningful line 0.4 h ago (1309/2912 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t4-3998553 | svc_hi_dsdv_svc_rs__t4 | 4_1_cts | 3.6 | last meaningful line 0.0 h ago (528/528 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t4-83317 | svc_hi_dsdv_svc_rs__t4 | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (290/290 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_l1__clcc9d0155-1174440 | slw_su_l1 | 5_2_route | 8.7 |  | KEEP: qwen_compute_qc_r002m_1201_ttclk/items/slw_su_l1__clcc9d0155/attempt_5/	QC-FIX	F |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-1913872 | col_h9_r1__t1 | 5_2_route | 5.7 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3425163 | col_h9_r1__t1 | 5_2_route | 23.6 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3389339 | col_h9_r1__t1 | 5_2_route | 9.4 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-3272929 | col_h10_r1__t1 | 5_2_route | 17.1 | drt_violations best 2859 last 2859 rows 4 | before-window best 139139, window best 2859 | PROGRESS: drt_violations improved 97.9 % in window |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvbca8d846-48442 | col_h9_r0_p5__t1 | 5_1_grt | 19.6 | repair_TNS best 20638.8 last 20638.8 rows 15 | before-window best 23026.8, window best 20638.8 | PROGRESS: repair_TNS improved 10.4 % in window |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2f96c04f-1046449 | col_h9_r1__t1 | 5_2_route | 18.8 | drt_violations best 6719 last 6719 rows 10 | before-window best 168754, window best 6719 | PROGRESS: drt_violations improved 96.0 % in window |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-3781662 | col_h9_r1__t1 | 5_2_route | 20.0 | drt_violations best 47067 last 47067 rows 3 | before-window best 188235, window best 47067 | PROGRESS: drt_violations improved 75.0 % in window |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-3421190 | col_h9_r1__t1 | 5_2_route | 17.0 | drt_violations best 43845 last 43845 rows 3 | before-window best 193428, window best 43845 | PROGRESS: drt_violations improved 77.3 % in window |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-2848801 | col_h9_r0_p5__t1 | 5_1_grt | 16.1 | repair_TNS best 0 last 0 rows 12 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | dpkit-kv3_sys_c-1929075 | kv3_sys_c | 5_2_route | 14.1 | drt_violations best 239535 last 239535 rows 1 | before-window best 239535, window best 239535 | PROGRESS: drt_violations: active iteration at 103533 < best completed total 239535 (in-ite |  |
| epyc7 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-3224980 | sle_st_a_v2 | 5_2_route | 13.3 | drt_violations best 43421 last 43421 rows 2 | before-window best 109995, window best 43421 | PROGRESS: drt_violations improved 60.5 % in window |  |
| epyc7 | drcabort-keepout-2757748 | drcabort-keepout | route | 10.8 | last meaningful line 0.2 h ago (327/327 lines) | PROGRESS: log still growing |  |
| epyc7 | kvcore-kv3_hgcol_o__319.68x1520.64_-2946074 | kvcore-kv3_hgcol_o__319.68x1520.64_ | 5_1_grt | 10.7 | repair_TNS best 5.406 last 5.406 rows 81 | before-window best 15813.7, window best 5.406 | PROGRESS: repair_TNS improved 100.0 % in window |  |
| epyc7 | kvcore-kv3_hgcol_o__319.68x1520.64_-3524467 | kvcore-kv3_hgcol_o__319.68x1520.64_ | 5_1_grt | 6.7 | repair_TNS best 9192.61 last 9192.61 rows 18 | before-window best 15775.1, window best 9192.61 | PROGRESS: repair_TNS improved 41.7 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2ec9c8a9-2792647 | col_h9_r1__t1 | 5_1_grt | 12.9 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv58f6356d-2786714 | col_h9_r1__t1 | 5_1_grt | 12.9 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5bdf9f51-2687254 | col_h9_r1__t1 | 5_1_grt | 13.0 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-606550 | col_h9_r1__t1 | 5_1_grt | 15.5 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-835162 | col_h9_r1__t1 | 5_1_grt | 15.4 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc8 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf0595d0f-2148386 | col_h9_r2__t1 | 5_2_route | 16.3 | drt_violations best 176 last 198 rows 24 | before-window best 98577, window best 176 | PROGRESS: drt_violations improved 99.8 % in window |  |
| epyc8 | dpkit-ot_s81sl_leaf__t23-3245123 | ot_s81sl_leaf__t23 | 5_1_grt | 5.5 | grt_overflow best 0 last 8031 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-30382 | col_h9_r1__t1 | 5_2_route | 29.3 | drt_violations best 327 last 841 rows 27 | before-window best 474, window best 327 | PROGRESS: drt_violations improved 31.0 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-145715 | col_h9_r1__t1 | 5_2_route | 19.7 | drt_violations best 20144 last 20144 rows 4 | before-window best 193428, window best 20144 | PROGRESS: drt_violations improved 89.6 % in window |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv1aac64f0-346266 | col_h9_r2__t1 | 5_2_route | 15.0 | drt_violations best 825 last 825 rows 10 | before-window best 104956, window best 825 | PROGRESS: drt_violations improved 99.2 % in window |  |
| epyc9 | dpkit-coll_core-3620064 | coll_core | tt_setup_repair | 4.2 | repair_TNS best 0 last 0 rows 132 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-930420 | slw_st_a_v1 | 5_2_route | 24.0 | drt_violations best 7 last 7 rows 44 | before-window best 63, window best 7 | PROGRESS: drt_violations improved 88.9 % in window |  |
| intel1 | dpkit-col_h9_r2__t1__cl774acf45__pv11b6518d-3169002 | col_h9_r2__t1 | 5_2_route | 18.5 | drt_violations best 1854 last 1854 rows 6 | before-window best 113458, window best 1854 | PROGRESS: drt_violations improved 98.4 % in window |  |
| intel1 | dpkit-kv3_pv-1907360 | kv3_pv | 5_2_route | 24.0 | drt_violations best 326620 last 326620 rows 1 | before-window best 326620, window best 326620 | PROGRESS: drt_violations: active iteration at 286803 < best completed total 326620 (in-ite |  |
| intel1 | dpkit-kv3_pv_v8e-2873944 | kv3_pv_v8e | tt_setup_repair_grt | 21.3 | repair_Violations best 46 last 60 rows 91 | before-window best 175, window best 46 | PROGRESS: repair_Violations improved 73.7 % in window |  |
| intel1 | dpkit-sle_sc_v1__cl115da35f-2082724 | sle_sc_v1 | 5_2_route | 24.0 | drt_violations best 1706 last 1706 rows 4 | before-window best 165499, window best 1706 | PROGRESS: drt_violations improved 99.0 % in window |  |
| intel1 | dpkit-slw_su_l1__cla2a78701-2725917 | slw_su_l1 | 5_2_route | 21.4 | drt_violations best 11 last 11 rows 48 | before-window best 14, window best 11 | PROGRESS: drt_violations improved 21.4 % in window |  |
| intel2 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv775e5cef-2228626 | col_h9_r0_p4__t1 | 5_2_route | 9.5 | drt_violations best 54466 last 54466 rows 3 | before-window best 274114, window best 54466 | PROGRESS: drt_violations improved 80.1 % in window |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-4179628 | col_h9_r1__t1 | 5_2_route | 9.2 | drt_violations best 14399 last 14399 rows 5 | before-window best 186573, window best 14399 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-3692074 | col_h9_r1__t1 | 5_2_route | 21.3 | drt_violations best 23486 last 23486 rows 4 | before-window best 189376, window best 23486 | PROGRESS: drt_violations improved 87.6 % in window |  |
