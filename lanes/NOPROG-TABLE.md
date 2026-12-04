# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-04 09:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 11, 'GRT-LABEL': 18, 'YOUNG': 158, 'NO-DATA': 10, 'KEEP': 5, 'EXCLUDED': 1, 'PROGRESS': 32}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-serdes__t15__cla3d02796-1080181 | serdes__t15 | 5_1_grt | 27.1 | last meaningful line 7.2 h ago (287/1337 lines) | NO-PROGRESS: no new non-iteration log line for 7.2 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-1338446 | col_h10_r0_p1__t1 | 5_1_grt | 23.1 | last meaningful line 10.8 h ago (1293/2334 lines) | NO-PROGRESS: no new non-iteration log line for 10.8 h | REPORT-ONLY: lane-own kit (S81-NNFD-R3 decides; ne |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | 5_1_grt | 23.1 | last meaningful line 9.0 h ago (1293/2332 lines) | NO-PROGRESS: no new non-iteration log line for 9.0 h | REPORT-ONLY: lane-own kit (S81-NNFD-R3 decides; ne |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 70.8 | drt_violations best 5 last 5 rows 48 | before-window best 5, window best 5 | NO-PROGRESS: drt_violations best 5 vs 5 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-COLROUTE-HOPS decid |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-1879754 | slw_hc2 | 5_1_grt | 22.9 | repair_TNS best 1.10597e+06 last 1.10597e+06 rows 1 | before-window best 1.10597e+06, window best 1.10597e+06 | NO-PROGRESS: repair_TNS best 1.10597e+06 vs 1.10597e+06 before window: < 2 % in 6 h | REPORTED (cancel next pass) |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 61.2 | last meaningful line 8.4 h ago (1518/1518 lines) | NO-PROGRESS: no new non-iteration log line for 8.4 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel2 | dpkit-serdes__t15__cla3d02796-1974965 | serdes__t15 | 5_1_grt | 64.7 | last meaningful line 34.9 h ago (288/1379 lines) | NO-PROGRESS: no new non-iteration log line for 34.9 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 64.7 | last meaningful line 53.8 h ago (281/1373 lines) | NO-PROGRESS: no new non-iteration log line for 53.8 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 64.6 | last meaningful line 53.0 h ago (282/1362 lines) | NO-PROGRESS: no new non-iteration log line for 53.0 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-3121679 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 67.7 | last meaningful line 20.9 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.9 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-3797706 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 67.6 | last meaningful line 20.9 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.9 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv110cabb8-3488188 | col_h9_r0_p3__t1 | 5_1_grt | 16.0 | grt rounds 5 overflow 5:105243 -> 10:3835 -> 15:2656 -> 20:2566 -> 25:2153 | GRT-LABEL: DESIGN-FAIL: overflow 3835 at round 10 > 1000 |  |
| epyc10 | dpkit-kv3_pv_v5ne-3479826 | kv3_pv_v5ne | 5_1_grt | 16.0 | grt rounds 2 overflow 5:63495 -> 10:43361 | GRT-LABEL: DESIGN-FAIL: overflow 43361 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hgi_v3-1838689 | kv3_hgi_v3 | 5_1_grt | 4.7 | grt rounds 2 overflow 5:50669 -> 10:23638 | GRT-LABEL: DESIGN-FAIL: overflow 23638 at round 10 > 1000 |  |
| epyc2 | dpkit-sle_su_c-1623927 | sle_su_c | 5_1_grt | 4.8 | grt rounds 2 overflow 5:13843 -> 10:4011 | GRT-LABEL: DESIGN-FAIL: overflow 4011 at round 10 > 1000 |  |
| epyc7 | dpkit-cbn_q01__cldd6ea846-2443727 | cbn_q01 | 5_1_grt | 6.7 | grt rounds 2 overflow 5:1668 -> 10:1317 | GRT-LABEL: DESIGN-FAIL: overflow 1317 at round 10 > 1000 |  |
| epyc7 | dpkit-kv3_hg-4077108 | kv3_hg | 5_1_grt | 14.6 | grt rounds 2 overflow 5:53021 -> 10:42659 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-138317 | col_h10_r0_p1__t1 | 5_1_grt | 74.5 | grt rounds 10 overflow 25:7290 -> 30:4352 -> 35:4047 -> 40:4454 -> 45:4375 -> 50:4198 | GRT-LABEL: DESIGN-FAIL: overflow 12441 at round 10 > 1000 |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv1a6ec9c2-835968 | col_h10_r1__t1 | 5_1_grt | 14.1 | grt rounds 3 overflow 5:29888 -> 10:17931 -> 15:12051 | GRT-LABEL: DESIGN-FAIL: overflow 17931 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1p3__r81da466fe-1783415 | kv3_hg_v1p3__r81da466fe | 5_1_grt | 13.8 | grt rounds 2 overflow 5:73412 -> 10:49154 | GRT-LABEL: DESIGN-FAIL: overflow 49154 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1p5-3469373 | kv3_hg_v1p5 | 5_1_grt | 14.6 | grt rounds 2 overflow 5:72008 -> 10:49432 | GRT-LABEL: DESIGN-FAIL: overflow 49432 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1p6-1820094 | kv3_hg_v1p6 | 5_1_grt | 16.5 | grt rounds 2 overflow 5:58714 -> 10:42356 | GRT-LABEL: DESIGN-FAIL: overflow 42356 at round 10 > 1000 |  |
| epyc9 | dpkit-col_h10_r0_p1__t1__cl911743eb-2265580 | col_h10_r0_p1__t1 | 5_1_grt | 8.8 | grt rounds 2 overflow 5:134769 -> 10:8576 | GRT-LABEL: DESIGN-FAIL: overflow 8576 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hg_v1p2-202633 | kv3_hg_v1p2 | 5_1_grt | 14.1 | grt rounds 2 overflow 5:87637 -> 10:50273 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-kv3_pv_v4e-353695 | kv3_pv_v4e | 5_1_grt | 14.0 | grt rounds 2 overflow 5:61471 -> 10:43444 | GRT-LABEL: DESIGN-FAIL: overflow 43444 at round 10 > 1000 |  |
| intel1 | dpkit-kv3_hgi_v8-150601 | kv3_hgi_v8 | 5_1_grt | 8.3 | grt rounds 2 overflow 5:60042 -> 10:41898 | GRT-LABEL: DESIGN-FAIL: overflow 41898 at round 10 > 1000 |  |
| intel1 | dpkit-kv3_pv_v2ne-2164437 | kv3_pv_v2ne | 5_1_grt | 20.8 | grt rounds 2 overflow 5:60202 -> 10:37389 | GRT-LABEL: DESIGN-FAIL: overflow 37389 at round 10 > 1000 |  |
| intel2 | dpkit-cbf_q00__cl870de686-1875629 | cbf_q00 | 5_1_grt | 4.0 | grt rounds 2 overflow 5:21569 -> 10:2168 | GRT-LABEL: DESIGN-FAIL: overflow 2168 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_hg_v1__r88f4bfb40-2173353 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 8.6 | grt rounds 2 overflow 5:46307 -> 10:35324 | GRT-LABEL: DESIGN-FAIL: overflow 35324 at round 10 > 1000 |  |
| epyc10 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv67036687-3039780 | col_h10_r0_p1__t1 | 5_1_grt | 13.1 | last meaningful line 0.2 h ago (1290/2294 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-3272929 | col_h10_r1__t1 | 5_2_route | 16.1 | drt_violations best 28782 last 28782 rows 2 | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pve28d14fa-3066939 | col_h10_r1__t1 | 5_2_route | 16.3 | drt_violations best 142831 last 142831 rows 1 | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv1489a898-2425023 | col_h9_r0_p3__t1 | 5_2_route | 20.1 | last meaningful line 0.1 h ago (1301/1302 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-2792101 | col_h9_r0_p4__t1 | 5_1_grt | 13.2 | last meaningful line 0.5 h ago (1289/2314 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pv3544fb31-4174932 | col_h9_r0_p4__t1 | 5_2_route | 18.7 | last meaningful line 0.2 h ago (1300/1301 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv047ea3b3-2994673 | col_h9_r1__t1 | 5_2_route | 13.1 | last meaningful line 0.0 h ago (1274/1274 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv15cef3f7-3027340 | col_h9_r1__t1 | 5_2_route | 13.1 | last meaningful line 0.0 h ago (1282/1283 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-3359163 | col_h9_r1__t1 | 5_2_route | 16.1 | last meaningful line 0.4 h ago (1296/1297 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-3781662 | col_h9_r1__t1 | 5_2_route | 19.0 | drt_violations best 62984 last 62984 rows 2 | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-3421190 | col_h9_r1__t1 | 5_2_route | 16.0 | drt_violations best 59761 last 59761 rows 2 | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc10 | dpkit-kit-1167418 | kit | postcts_gate_TT | 7.7 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kit-1169407 | kit | postcts_gate_FF | 7.7 | last meaningful line 0.0 h ago (503/503 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hgi_v3-3119853 | kv3_hgi_v3 | 5_2_route | 16.2 | last meaningful line 0.5 h ago (300/301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-3598442 | ot_s81sl_leaf__t12 | hold_after_tt_grt | 9.1 | last meaningful line 0.0 h ago (1328/1328 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-sle_fw_v1__clf58b4dfb-3832581 | sle_fw_v1 | 5_2_route | 18.9 | drt_violations best 70649 last 70649 rows 1 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-3714565 | slw_fe_v2 | 5_2_route | 19.0 | drt_violations best 104947 last 104947 rows 1 | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc10 | eco2-base-162238 | eco2-base | - | 4.7 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-1629728 | col_h9_r0_p2__t1 | 5_2_route | 25.7 | drt_violations best 484697 last 484697 rows 1 | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv11b73b67-3482533 | col_h9_r0_p2__t1 | 5_2_route | 22.9 | drt_violations best 22137 last 22137 rows 2 | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv13474472-2868299 | col_h9_r0_p3__t1 | 5_2_route | 18.9 | last meaningful line 0.4 h ago (1307/1308 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvd2159f4a-2966795 | col_h9_r0_p3__t1 | 5_2_route | 18.8 | last meaningful line 0.2 h ago (1310/1311 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3037837 | col_h9_r1__t1 | postcts_gate_TT | 13.1 | last meaningful line 0.2 h ago (41755/41755 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-2187411 | col_h9_r1__t1 | 5_2_route | 16.9 | drt_violations best 14238 last 14238 rows 4 | YOUNG: evidence 6.2 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadbd1880-3013251 | col_h9_r1__t1 | hat_gate_before_FF | 13.1 | last meaningful line 0.3 h ago (38/38 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t46-3482064 | ot_s81sl_leaf__t46 | 3_3_place_gp | 2.6 | overflow best 0.3007 last 0.5971 rows 466 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc13 | dpkit-serdes__t1__clb45db5be-870394 | serdes__t1 | 5_2_route | 8.4 | last meaningful line 0.1 h ago (304/305 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | dpkit-sle_fw_v1__cl9d029624-3506299 | sle_fw_v1 | 6_report | 22.9 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-1742232 | slw_st_a_v1 | 5_2_route | 10.4 | drt_violations best 11819 last 11819 rows 7 | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_l1__cla2a78701-1522223 | slw_su_l1 | hat_gate_after_FF | 4.4 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_l1__clcc9d0155-1523688 | slw_su_l1 | hat_gate_after_FF | 4.4 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-1019601-2359 | 1019601 | extract | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-1104884-15346 | 1104884 | signoff | 0.3 | last meaningful line 0.3 h ago (2/2 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-238844-8001 | 238844 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc2 | dpkit-cbf_q11-2274623 | cbf_q11 | 5_2_route | 4.5 | drt_violations best 41424 last 41424 rows 1 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc2 | dpkit-cbn_q01__cld9ff4c40-3216231 | cbn_q01 | hat_gate_after_TT | 4.2 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-cbn_q11__cl49ae4555-2277607 | cbn_q11 | postcts_gate_TT | 4.5 | last meaningful line 0.0 h ago (446/446 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-cbx_q10__cl89936551-2233620 | cbx_q10 | postcts_gate_TT | 3.0 | last meaningful line -0.0 h ago (32295/32295 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-3714414 | col_h9_r1__t1 | 5_2_route | 14.8 | last meaningful line 0.1 h ago (1286/1287 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b-3720358 | col_h9_r1__t1 | 5_2_route | 14.8 | last meaningful line 0.2 h ago (1286/1287 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv7466df46-3916992 | col_h9_r1__t1 | 5_1_grt | 8.1 | last meaningful line 0.0 h ago (1172/1172 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-glue-1608288 | glue | 5_1_grt | 4.8 | last meaningful line 0.1 h ago (1301/1881 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc2 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-1847464 | sle_hc0 | tt_setup_repair | 4.7 | repair_TNS best 5.822 last 5.822 rows 331 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-sle_st_a_v1__cl67389ecd-1228801 | sle_st_a_v1 | 5_2_route | 4.9 | last meaningful line 0.1 h ago (285/286 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc2 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-3454620 | sle_st_a_v1 | 5_2_route | 4.1 | drt_violations best 674 last 674 rows 5 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc2 | dpkit-sle_stm_v1__cl27746664-2547930 | sle_stm_v1 | 5_2_route | 4.4 | drt_violations best 67672 last 67672 rows 1 | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2277653 | slw_fe_v1 | 4_1_cts | 4.5 | last meaningful line 0.1 h ago (9239/9239 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc2 | dpkit-slw_st_a_v1__clb036e152-2679040 | slw_st_a_v1 | 5_1_grt | 2.8 | last meaningful line 0.1 h ago (2139/2156 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc2 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-881330 | slw_st_a_v1 | postcts_gate_TT | 3.5 | last meaningful line 0.0 h ago (42145/42145 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | otc-125577-23884 | 125577 | pg_run | 2.3 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t13_8 | tiles_tiles_r23_T_t13_8 | drt | 0.0 | last meaningful line 0.0 h ago (218/218 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t20_22 | tiles_tiles_r23_T_t20_22 | drt | 0.2 | last meaningful line 0.0 h ago (227/227 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t2_14 | tiles_tiles_r23_T_t2_14 | drt | 0.3 | last meaningful line 0.0 h ago (292/292 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t2_7 | tiles_tiles_r23_T_t2_7 | drt | 0.2 | last meaningful line 0.0 h ago (280/280 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t7_2 | tiles_tiles_r23_T_t7_2 | drt | 1.7 | last meaningful line 0.1 h ago (686/686 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t9_14 | tiles_tiles_r23_T_t9_14 | drt | 0.0 | last meaningful line 0.0 h ago (213/213 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t9_24 | tiles_tiles_r23_T_t9_24 | drt | 0.1 | last meaningful line 0.0 h ago (219/219 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t9_5 | tiles_tiles_r23_T_t9_5 | drt | 0.3 | last meaningful line 0.0 h ago (290/290 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q01-2702418 | cbf_q01 | postcts_gate_FF | 6.4 | last meaningful line 0.1 h ago (882/882 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-cbn_q00__cld7bf7197-2237969 | cbn_q00 | postcts_gate_FF | 6.9 | last meaningful line 0.1 h ago (1139/1139 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-cbx_q10__cl94a12200_h-869684 | cbx_q10 | 5_2_route | 8.2 | drt_violations best 32614 last 32614 rows 1 | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc7 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-4168697 | col_h10_r0_p1__t1 | 5_1_grt | 11.6 | last meaningful line 0.0 h ago (1291/1293 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-4175519 | col_h9_r0_p1__t1 | 5_1_grt | 11.6 | last meaningful line 1.2 h ago (1287/2305 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv70731479-4077115 | col_h9_r0_p4__t1 | 5_1_grt | 14.6 | last meaningful line 0.6 h ago (1178/1178 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pv8995e794-4141892 | col_h9_r0_p5__t1 | 5_1_grt | 14.6 | repair_TNS best 51375.3 last 51375.3 rows 3 | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-2848801 | col_h9_r0_p5__t1 | 5_1_grt | 15.1 | last meaningful line 4.3 h ago (1287/2337 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pvf731e6ec-4166529 | col_h9_r0_p5__t1 | 5_1_grt | 14.5 | last meaningful line 1.5 h ago (1290/2336 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9c5966b7-4010963 | col_h9_r1__t1 | 5_2_route | 14.7 | last meaningful line 0.1 h ago (1290/1291 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-3472290 | col_h9_r1__t1 | 5_2_route | 14.9 | last meaningful line 0.3 h ago (1281/1281 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-4116055 | col_h9_r1__t1 | 5_2_route | 14.6 | last meaningful line 0.5 h ago (1299/1300 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv7b8853b5-2026615 | col_h9_r2__t1 | 5_2_route | 13.0 | last meaningful line 0.8 h ago (1292/1293 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv7c30fd4e-2028762 | col_h9_r2__t1 | 5_2_route | 13.0 | drt_violations best 108925 last 108925 rows 1 | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv9cc104a8-2028120 | col_h9_r2__t1 | 5_2_route | 13.0 | drt_violations best 61651 last 61651 rows 1 | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvaa9a1324-2009315 | col_h9_r2__t1 | 5_2_route | 13.0 | last meaningful line 0.3 h ago (1290/1291 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvb11188eb-701913 | col_h9_r2__t1 | 5_2_route | 14.0 | last meaningful line 1.0 h ago (1292/1293 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvb3f647ea-2032774 | col_h9_r2__t1 | 5_2_route | 13.0 | drt_violations best 114035 last 114035 rows 1 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvd60e699f-2031075 | col_h9_r2__t1 | 5_2_route | 13.0 | drt_violations best 59026 last 59026 rows 1 | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v7e-1579911 | kv3_pv_v7e | tt_setup_repair | 10.5 | repair_TNS best 61.638 last 61.638 rows 637 | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v8-4095288 | kv3_pv_v8 | 5_2_route | 14.6 | last meaningful line 0.0 h ago (148/148 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t3-493619 | serdes__t3 | 5_2_route | 14.2 | last meaningful line 0.1 h ago (161/161 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-1206084 | sle_ctl | 4_1_cts | 4.8 | last meaningful line 0.0 h ago (16046/16046 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc7 | drdfull_u1_kv_c0d7_drt | drdfull_u1_kv_c0d7_drt | - | 61.1 |  | NO-DATA: no log found |  |
| epyc7 | kvcore-kv3_hgcol_o__319.68x1520.64_-3524467 | kvcore-kv3_hgcol_o__319.68x1520.64_ | 5_1_grt | 5.7 | repair_TNS best 16738.2 last 16738.2 rows 99 | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pva3a8bfd1-1697586 | col_h10_r1__t1 | 5_1_grt | 13.8 | last meaningful line 0.1 h ago (3581/3613 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-571319 | col_h10_r1__t1 | 5_1_grt | 14.2 | repair_Remaining best 28772 last 28772 rows 240 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-606450 | col_h10_r1__t1 | 5_1_grt | 14.2 | repair_Remaining best 51772 last 51772 rows 217 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-4173369 | col_h9_r0_p4__t1 | pregrt_ff_hold | 3.8 | repair_TNS best 123184 last 123184 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-1039337 | col_h9_r0_p5__t1 | 5_1_grt | 14.1 | last meaningful line 2.5 h ago (1287/2321 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvee6f8140-2713401 | col_h9_r0_p5__t1 | 5_1_grt | 14.8 | last meaningful line 2.2 h ago (1285/2319 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p6__t1__pv0012ba28-927736 | col_h9_r0_p6__t1 | 5_2_route | 14.1 | last meaningful line 0.3 h ago (1291/1292 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2ec9c8a9-2792647 | col_h9_r1__t1 | 5_1_grt | 11.7 | last meaningful line 0.0 h ago (1163/1163 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5bdf9f51-2687254 | col_h9_r1__t1 | 5_1_grt | 11.7 | last meaningful line 0.0 h ago (3405/3406 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-2167318 | col_h9_r1__t1 | 5_2_route | 15.0 | last meaningful line -0.0 h ago (133/133 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-573780 | col_h9_r1__t1 | 5_1_grt | 14.2 | last meaningful line 0.0 h ago (3558/3558 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-606550 | col_h9_r1__t1 | 5_1_grt | 14.2 | last meaningful line 0.1 h ago (3612/3637 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-835162 | col_h9_r1__t1 | 5_1_grt | 14.1 | last meaningful line 0.0 h ago (3612/3627 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pvee46d7b8-812799 | col_h9_r1__t1 | 5_2_route | 14.1 | last meaningful line 0.0 h ago (1282/1283 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf0595d0f-2148386 | col_h9_r2__t1 | 5_2_route | 15.0 | drt_violations best 22061 last 22061 rows 2 | YOUNG: evidence 6.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf1445dce-1035477 | col_h9_r2__t1 | 5_2_route | 14.1 | drt_violations best 113843 last 113843 rows 1 | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvfef7c177-1022444 | col_h9_r2__t1 | 5_2_route | 14.1 | drt_violations best 9170 last 9170 rows 2 | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv2833ee2b-1010651 | col_h9_r2__t1 | 5_2_route | 14.1 | drt_violations best 103214 last 103214 rows 1 | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pva119e808-1662603 | col_h9_r2__t1 | 5_2_route | 13.9 | drt_violations best 104956 last 104956 rows 1 | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvb7e88dd2-598208 | col_h9_r2__t1 | 5_2_route | 14.2 | drt_violations best 9597 last 9597 rows 2 | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvb7e88dd2-756694 | col_h9_r2__t1 | 5_2_route | 14.2 | drt_violations best 104956 last 104956 rows 1 | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pve0bffaf8-770920 | col_h9_r2__t1 | 5_2_route | 14.2 | drt_violations best 110646 last 110646 rows 1 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvf9c773d5-1030541 | col_h9_r2__t1 | 5_2_route | 14.1 | drt_violations best 62762 last 62762 rows 1 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p3__r8c662a835-34542 | kv3_hg_v1p3__r8c662a835 | pregrt_ff_hold | 3.8 | repair_TNS best 387550 last 387550 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-kv3_hg_v1p4-4169238 | kv3_hg_v1p4 | pregrt_ff_hold | 3.8 | repair_Violations best 8310 last 8310 rows 26 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc8 | dpkit-kv3_pv_v1e-2665055 | kv3_pv_v1e | 5_1_grt | 11.7 | last meaningful line 0.1 h ago (165/165 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v2-1793570 | kv3_pv_v2 | pregrt_ff_hold | 13.8 | repair_TNS best 116184 last 116184 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc8 | dpkit-ot_s81sl_leaf__t23-3245123 | ot_s81sl_leaf__t23 | pregrt_ff_hold | 4.2 | repair_TNS best 206.841 last 206.841 rows 3053 | YOUNG: evidence 1.3 h < 2.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t23-3373917 | ot_s81sl_leaf__t23 | pregrt_ff_hold | 4.1 | repair_TNS best 10360.5 last 10360.5 rows 2638 | YOUNG: evidence 1.2 h < 2.5 h |  |
| epyc8 | so_1267907_ff_5362 | so_1267907_ff_5362 | signoff | 1.1 |  | NO-DATA: empty log |  |
| epyc8 | so_1267907_tt_5362 | so_1267907_tt_5362 | signoff | 1.1 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-col_h10_r0_p4__t1__pv5b623e07-2892957 | col_h10_r0_p4__t1 | 5_1_grt | 11.9 | last meaningful line 5.0 h ago (1287/2319 lines) | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pv6a7ae122-2775196 | col_h10_r1__t1 | 5_1_grt | 12.1 | last meaningful line 0.7 h ago (2325/3505 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvec003743-2775215 | col_h10_r2__t1 | 5_2_route | 12.1 | drt_violations best 115412 last 115412 rows 1 | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-2898598 | col_h9_r0_p1__t1 | 5_1_grt | 11.9 | last meaningful line 0.8 h ago (1289/2301 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-3738937 | col_h9_r0_p2__t1 | 5_1_grt | 21.4 | last meaningful line 0.3 h ago (1288/2292 lines) | YOUNG: evidence 0.8 h < 6 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-3693358 | col_h9_r0_p2__t1 | 5_2_route | 19.0 | last meaningful line 0.3 h ago (1295/1296 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-1948518 | col_h9_r0_p4__t1 | 5_1_grt | 9.0 | last meaningful line 0.0 h ago (1168/1168 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11dcdcd2-2885860 | col_h9_r1__t1 | hat_gate_before_TT | 12.0 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-3860431 | col_h9_r1__t1 | 5_2_route | 14.5 | drt_violations best 176451 last 176451 rows 1 | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-2812465 | col_h9_r1__t1 | 5_2_route | 15.1 | last meaningful line 0.0 h ago (1152/1152 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-2814666 | col_h9_r1__t1 | 5_2_route | 15.1 | drt_violations best 180234 last 180234 rows 1 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv1aac64f0-346266 | col_h9_r2__t1 | 5_2_route | 14.0 | drt_violations best 23404 last 23404 rows 2 | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv9e92407b-2881582 | col_h9_r2__t1 | 5_2_route | 12.0 | drt_violations best 59026 last 59026 rows 1 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc9 | dpkit-coll_core-3620064 | coll_core | 4_1_cts | 3.2 | last meaningful line 0.3 h ago (12067/12067 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi-1502265 | kv3_hgi | 3_3_place_gp | 0.7 | overflow best 0.2086 last 0.2785 rows 44 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v3-1968470 | kv3_pv_v3 | pregrt_ff_hold | 9.0 | repair_TNS best 146682 last 146682 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc9 | dpkit-kv3_pv_v5ne-2151999 | kv3_pv_v5ne | 5_1_grt | 12.6 | last meaningful line 0.3 h ago (169/169 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v8e-1271073 | kv3_pv_v8e | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (6445/6445 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pve-1717115 | kv3_pve | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (5630/5630 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-3454223 | ot_s81sl_leaf__t74 | 4_1_cts | 3.3 | last meaningful line 0.1 h ago (7189/7189 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t1__clb45db5be-2117914 | serdes__t1 | postcts_gate_FF | 8.9 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v1__clb036e152-2280782 | slw_st_a_v1 | 5_2_route | 8.8 | last meaningful line 0.1 h ago (274/275 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-2279244 | slw_st_a_v1 | 5_2_route | 8.8 | last meaningful line 0.3 h ago (277/278 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel1 | diecomp-ft-hd_lep0N_w-ff-67413 | diecomp-ft-hd_lep0N_w-ff | - | 3.5 |  | NO-DATA: no log found |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv6882e5ea-3334040 | col_h9_r0_p2__t1 | 5_1_grt | 17.6 | last meaningful line 1.3 h ago (1288/2296 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pve183b536-3208216 | col_h9_r0_p2__t1 | 5_1_grt | 17.7 | last meaningful line 0.1 h ago (1171/1171 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv2744f675-3253918 | col_h9_r0_p2__t1 | 5_1_grt | 17.7 | repair_Remaining best 131194 last 131194 rows 155 | YOUNG: evidence 3.9 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-2219152 | col_h9_r0_p2__t1 | 5_1_grt | 22.3 | last meaningful line 1.3 h ago (1288/2300 lines) | YOUNG: evidence 2.2 h < 6 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-1552975 | col_h9_r0_p2__t1 | postcts_gate_TT | 23.4 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pvec137455-3323566 | col_h9_r0_p4__t1 | 5_1_grt | 17.6 | last meaningful line 0.1 h ago (1171/1171 lines) | YOUNG: evidence 0.5 h < 6 h |  |
| intel1 | dpkit-col_h9_r0_p5__t1__pv5c8f2166-3248548 | col_h9_r0_p5__t1 | 5_1_grt | 17.7 | repair_TNS best 24905.7 last 24905.7 rows 7 | YOUNG: evidence 4.2 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11c696bc-413828 | col_h9_r1__t1 | pregrt_ff_hold | 8.1 | repair_TNS best 247487 last 247487 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv534ef85e-2798058 | col_h9_r1__t1 | 5_2_route | 20.6 | last meaningful line 0.2 h ago (1282/1283 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv70f04488-3137415 | col_h9_r1__t1 | 5_2_route | 20.4 | last meaningful line 0.3 h ago (1282/1283 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv4937edd4-2515459 | col_h9_r2__t1 | 5_2_route | 15.0 | drt_violations best 103214 last 103214 rows 1 | YOUNG: evidence 4.1 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v3e-1626211 | kv3_pv_v3e | 5_1_grt | 23.4 | last meaningful line 3.5 h ago (311/1321 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v8e-2873944 | kv3_pv_v8e | tt_setup_repair_grt | 20.6 | repair_Violations best 46 last 60 rows 91 | YOUNG: evidence 5.9 h < 7.5 h |  |
| intel1 | dpkit-sle_fw_v2__cl69f5e854-1932528 | sle_fw_v2 | 5_2_route | 23.3 | last meaningful line 0.5 h ago (298/299 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel1 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-25234 | sle_hc0 | 5_1_grt | 11.3 | last meaningful line 0.5 h ago (156/156 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-3910765 | sle_hc2 | abstract_exact | 22.1 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | dpkit-sle_su_l1__cl5ea486db-251280 | sle_su_l1 | 3_3_place_gp | 0.5 | overflow best 0.4191 last 0.4191 rows 21 | YOUNG: stage 0.3 h < 1 h |  |
| intel1 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3004147 | slw_fe_v1 | 3_5_place_dp | 1.9 | last meaningful line 0.2 h ago (136/136 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | - | 79.5 |  | NO-DATA: no log found |  |
| intel1 | eco2-base-3790575 | eco2-base | signoff | 1.1 | last meaningful line 1.0 h ago (4/4 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | dpkit-cbn_q01__cldd6ea846-1374674 | cbn_q01 | 5_1_grt | 2.3 | last meaningful line 0.0 h ago (161/161 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-col_h10_r0_p4__t1__pvc9270d09-1441481 | col_h10_r0_p4__t1 | 5_1_grt | 4.3 | last meaningful line 3.3 h ago (1287/2313 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvc1b82625-3688329 | col_h9_r0_p5__t1 | 5_1_grt | 20.3 | last meaningful line 0.1 h ago (3675/3694 lines) | YOUNG: evidence 5.4 h < 6 h |  |
| intel2 | dpkit-coll_core-571002 | coll_core | 5_1_grt | 4.8 | last meaningful line 0.1 h ago (167/167 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v1n-954695 | kv3_pv_v1n | 3_5_place_dp | 4.6 | last meaningful line 0.1 h ago (169/169 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2142807 | serdes__t1 | 5_2_route | 8.6 | last meaningful line 0.0 h ago (293/293 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-411884 | slw_fe_v1 | 4_1_cts | 2.5 | last meaningful line 0.2 h ago (9136/9136 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| intel2 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-1454262 | slw_fw_v1 | 5_1_grt | 4.3 | last meaningful line 0.0 h ago (152/152 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t4-3998553 | svc_hi_dsdv_svc_rs__t4 | 4_1_cts | 2.6 | last meaningful line 0.0 h ago (425/425 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t4-83317 | svc_hi_dsdv_svc_rs__t4 | postplace_setup | 0.1 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_l1__clcc9d0155-1174440 | slw_su_l1 | 5_2_route | 7.7 |  | KEEP: qwen_compute_qc_r002m_1201_ttclk/items/slw_su_l1__clcc9d0155/attempt_5/	QC-FIX	F |  |
| epyc13 | dpkit-hd_lep0N_w-519219 | hd_lep0N_w | 5_1_grt | 22.2 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc13 | dpkit-sle_st_a_v2__pv4242de79-2245130 | sle_st_a_v2 | 5_2_route | 21.2 |  | KEEP: qwen_compute_qc_r002m_1201_ttclk/items/sle_st_a_v2__pv4242de79/attempt_3/	QC-FIX |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-1913872 | col_h9_r1__t1 | 5_2_route | 4.7 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3425163 | col_h9_r1__t1 | 5_2_route | 22.3 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3389339 | col_h9_r1__t1 | 5_2_route | 8.4 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvbca8d846-48442 | col_h9_r0_p5__t1 | 5_1_grt | 18.6 | repair_TNS best 26071.3 last 26071.3 rows 13 | before-window best 28628.4, window best 26071.3 | PROGRESS: repair_TNS improved 8.9 % in window |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2f96c04f-1046449 | col_h9_r1__t1 | 5_2_route | 17.8 | drt_violations best 8020 last 8020 rows 8 | before-window best 168754, window best 8020 | PROGRESS: drt_violations improved 95.2 % in window |  |
| epyc13 | dpkit-cbx_q10__cl94a12200_h-4128682 | cbx_q10 | 5_1_grt | 1.8 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc13 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-1106187 | col_h10_r0_p1__t1 | pregrt_ff_hold | 10.9 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv622a6f97-2161455 | col_h9_r0_p2__t1 | tt_setup_repair_grt | 17.0 | repair_Violations best 0 last 0 rows 45 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-serdes__t1__clb45db5be-2204033 | serdes__t1 | 5_2_route | 16.9 | drt_violations best 71743 last 71743 rows 2 | before-window best 245148, window best 71743 | PROGRESS: drt_violations improved 70.7 % in window |  |
| epyc13 | dpkit-serdes__t3-1274369 | serdes__t3 | 5_2_route | 28.1 | drt_violations best 110 last 110 rows 31 | before-window best 177, window best 110 | PROGRESS: drt_violations improved 37.9 % in window |  |
| epyc13 | dpkit-sle_st_a_v1__cl989804f6__cl18eece69-1528166 | sle_st_a_v1 | 5_1_grt | 4.4 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc13 | dpkit-slw_st_a_v1__clb036e152-898509 | slw_st_a_v1 | 5_2_route | 11.1 | drt_violations best 0 last 0 rows 31 | PROGRESS: drt_violations reached 0 |  |
| epyc7 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvf60ac9dc-252134 | col_h10_r0_p1__t1 | pregrt_ff_hold | 11.4 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | dpkit-kv3_sys_c-1929075 | kv3_sys_c | 5_2_route | 13.1 | drt_violations best 239535 last 239535 rows 1 | before-window best 239535, window best 239535 | PROGRESS: drt_violations: active iteration at 117616 < best completed total 239535 (in-ite |  |
| epyc7 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-3224980 | sle_st_a_v2 | 5_2_route | 12.3 | drt_violations best 109995 last 109995 rows 1 | before-window best 109995, window best 109995 | PROGRESS: drt_violations: active iteration at 57526 < best completed total 109995 (in-iter |  |
| epyc7 | drcabort-keepout-2757748 | drcabort-keepout | route | 9.8 | last meaningful line 0.6 h ago (323/323 lines) | PROGRESS: log still growing |  |
| epyc7 | drcabort-router-3074851 | drcabort-router | route | 9.6 | last meaningful line 0.0 h ago (810/810 lines) | PROGRESS: log still growing |  |
| epyc7 | kvcore-kv3_hgcol_o__319.68x1520.64_-2946074 | kvcore-kv3_hgcol_o__319.68x1520.64_ | 5_1_grt | 9.7 | repair_TNS best 1496.98 last 1496.98 rows 49 | before-window best 15813.7, window best 1496.98 | PROGRESS: repair_TNS improved 90.5 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv58f6356d-2786714 | col_h9_r1__t1 | pregrt_ff_hold | 11.7 | repair_Violations best 0 last 0 rows 20 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-823716 | col_h9_r2__t1 | 4_2_tapbal_grt | 1.3 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-3995169 | col_h10_r1__t1 | 5_2_route | 18.8 | drt_violations best 4145 last 4145 rows 8 | before-window best 157395, window best 4145 | PROGRESS: drt_violations improved 97.4 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-30382 | col_h9_r1__t1 | 5_2_route | 28.3 | drt_violations best 327 last 841 rows 27 | before-window best 714, window best 327 | PROGRESS: drt_violations improved 54.2 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-145715 | col_h9_r1__t1 | 5_2_route | 18.7 | drt_violations best 43845 last 43845 rows 3 | before-window best 193428, window best 43845 | PROGRESS: drt_violations improved 77.3 % in window |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-930420 | slw_st_a_v1 | 5_2_route | 23.0 | drt_violations best 8 last 8 rows 43 | before-window best 63, window best 8 | PROGRESS: drt_violations improved 87.3 % in window |  |
| intel1 | dpkit-col_h9_r0_p5__t1__pvc93af856-3284237 | col_h9_r0_p5__t1 | 5_1_grt | 17.7 | repair_TNS best 0 last 0 rows 5 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel1 | dpkit-col_h9_r2__t1__cl774acf45__pv11b6518d-3169002 | col_h9_r2__t1 | 5_2_route | 17.7 | drt_violations best 16522 last 16522 rows 3 | before-window best 113458, window best 16522 | PROGRESS: drt_violations improved 85.4 % in window |  |
| intel1 | dpkit-kv3_pv-1907360 | kv3_pv | 5_2_route | 23.3 | drt_violations best 326620 last 326620 rows 1 | before-window best 326620, window best 326620 | PROGRESS: drt_violations: active iteration at 317187 < best completed total 326620 (in-ite |  |
| intel1 | dpkit-sle_sc_v1__cl115da35f-2082724 | sle_sc_v1 | 5_2_route | 23.2 | drt_violations best 23664 last 23664 rows 3 | before-window best 165499, window best 23664 | PROGRESS: drt_violations improved 85.7 % in window |  |
| intel1 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-2511657 | sle_st_a_v2 | 5_1_grt | 2.3 | repair_TNS best 0 last 0 rows 11 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel1 | dpkit-slw_su_l1__cla2a78701-2725917 | slw_su_l1 | 5_2_route | 20.7 | drt_violations best 11 last 11 rows 48 | before-window best 36, window best 11 | PROGRESS: drt_violations improved 69.4 % in window |  |
| intel2 | dpkit-cbf_q01-1335688 | cbf_q01 | 5_1_grt | 4.4 | repair_TNS best 0 last 0 rows 20 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel2 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv775e5cef-2228626 | col_h9_r0_p4__t1 | 5_2_route | 8.5 | drt_violations best 79921 last 79921 rows 2 | before-window best 274114, window best 79921 | PROGRESS: drt_violations improved 70.8 % in window |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-4179628 | col_h9_r1__t1 | 5_2_route | 8.2 | drt_violations best 17849 last 17849 rows 4 | before-window best 186573, window best 17849 | PROGRESS: drt_violations improved 90.4 % in window |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-3692074 | col_h9_r1__t1 | 5_2_route | 20.3 | drt_violations best 46483 last 46483 rows 3 | before-window best 189376, window best 46483 | PROGRESS: drt_violations improved 75.5 % in window |  |
| intel2 | dpkit-serdes__t12-1999825 | serdes__t12 | 5_2_route | 64.7 | drt_violations best 4307 last 6731 rows 24 | before-window best 4307, window best 6731 | PROGRESS: drt_violations: falling inside the active iteration (6731 -> 6530) |  |
